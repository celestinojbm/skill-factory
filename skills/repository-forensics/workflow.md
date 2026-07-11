# Repository Forensics — Workflow Details

Per-phase techniques and decision rules. Phases from SKILL.md; this file is the
"how" for the non-obvious ones.

## 1. Boundaries & inventory

- Manifests first: package.json / pyproject.toml / go.mod / Cargo.toml / *.csproj,
  plus lockfiles (deps actually pinned), Dockerfiles, compose files, IaC dirs,
  CI configs (`.github/workflows`, etc.). These are the densest facts-per-line files
  in any repo.
- Monorepo check: multiple manifests → map package graph before anything else.
- Note what is NOT here: no migrations dir but a DB client → schema managed
  elsewhere (record as boundary + unknown). No CI config → unknown deploy story.

## 2. Entry points

Search patterns by ecosystem (adapt): `main(`, `if __name__`, route decorators/
registrations (`@app.`, `router.`, `Handle(`, `addEventListener('fetch'`), CLI
frameworks, `cron`, queue consumer registrations, migration runners, exported
handlers (serverless configs). Cross-check with process definitions: Dockerfile
CMD, Procfile, compose `command:`, CI deploy steps, package.json scripts.
An entry point in code but absent from any process definition → possibly dead (§8).

## 3. Runtime architecture

For each component: what starts it (from §2), what it imports for I/O (HTTP
clients, DB drivers, queue clients), what config it reads. Build the edge list
from client-instantiation sites, not from documentation diagrams. Config keys are
excellent edge evidence: `REDIS_URL` read in worker.py is a cited edge.

## 4. Data flows

Pick the 2–4 data types the repo exists to handle (from its purpose). For each,
walk: ingress point → validation (or its absence — finding) → storage write →
readers → egress. Use schema files/migrations as the map of what the system
considers durable truth. Where a flow can't be traced end to end, the gap is an
UNKNOWN, stated at the exact hop where tracing failed.

## 5. Trust boundaries

Locate, with file:line, the enforcement point for each:
- **Authentication** — where a request's identity is established (middleware,
  token verification). List routes/paths that bypass it (health checks are fine;
  data routes are findings).
- **Authorization** — where "may THIS identity do THIS to THIS resource" is
  checked. Authn without authz is the classic gap: verify object-level checks
  exist (does `GET /items/:id` check the item belongs to the caller's
  tenant/user?). If you can't find the check, say NOT FOUND — do not assume the
  ORM does it.
- **Tenant/user isolation** — find queries on shared tables; check for the
  scoping column in WHERE clauses / default scopes.
- **Secrets** — how they enter (env, vault, file); grep for hardcoded ones
  (report location, never quote the value).
- **Internet exposure** — which components are reachable from outside (ingress
  configs, port mappings), which are internal-only.

## 6. Baseline health

Run the repo's own commands (from CI config / package scripts / Makefile — in that
order of authority, since CI is what actually gates). Record: command, exit code,
counts, and the verbatim tail of failures. Time-box installs; a baseline you can't
establish in reasonable time is recorded UNKNOWN with the blocker named.

## 7. History & intent

- `git log --oneline -30` and per-area `git log -10 -- <dir>` for the areas that
  matter to the purpose.
- Unmerged branches ahead of default; stashes; TODO/FIXME/XXX/HACK grep (sample,
  don't exhaustively catalog — report density and hotspots).
- Half-finished signals: feature-flagged code with the flag never enabled anywhere;
  new table with no readers; API route with no client; interface with one dangling
  implementation.

## 8. Liveness discrimination rules

For a suspicious module/path, apply in order; first decisive rule wins:

1. **Wired?** Reachable from any §2 entry point (imports/routes/registrations)?
   No → dead or library-for-future-use. Check tests: tested-but-unwired =
   experimental/upcoming; untested-and-unwired = dead (INFERRED).
2. **Duplicated?** Another module with overlapping purpose? Compare recency of
   changes and which one entry points import. The imported, recently-touched one is
   live; label the other legacy (INFERRED) and check for a deprecation note.
3. **Flag-gated?** Find the flag's default and where it's set in configs/envs.
   Flag never true anywhere findable → dark code (state it).
4. **Compat-kept?** Referenced only by migrations, serializers of old formats, or
   version-gated branches → legacy-for-compatibility; removing it is a Class C
   change, note that.

Never delete or "clean up" anything during forensics. Forensics is read-only.

## 9. Contradictions sweep — what to reconcile

Doc vs. code (README says X, code does Y); config vs. code (env var read but never
set anywhere / set but never read); tests vs. code (tests assert behavior the code
no longer has — skipped/xfail tests are intent fossils); commit messages vs. diff
("fix auth" commits that touch nothing auth-related); schema vs. models.

## 10. Choosing the recommended next action

Rank candidate actions by: (value delivered or unknown resolved) ÷ (blast radius).
Prefer actions that are reversible and that convert top-ranked UNKNOWNs into
knowledge (e.g., "get the test suite running" beats "start implementing feature X
on an UNKNOWN baseline"). If the purpose was a specific pending task, the
recommendation must say whether it is safe to start and what to verify first.
