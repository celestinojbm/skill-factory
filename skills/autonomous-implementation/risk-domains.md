# Risk Domains — Mandatory Rules

If the change touches a domain below, its rules are non-optional additions to plan,
tests, and completion criteria (gate G2). Rules are minimal-mandatory, not
exhaustive best practice — they target the failures agents actually produce.

## D1. Schema changes & migrations

- Every migration ships with its rollback (a written, tested-where-possible down
  path) or an explicit statement that it is irreversible — irreversible migrations
  are escalation trigger 5.
- Expand-migrate-contract for anything with running consumers: add new
  column/table (deploy N), dual-write/backfill (N), switch reads (N+1), drop old
  (N+2, separate task). Never rename in place on a live system.
- Adding NOT NULL to an existing table requires a DEFAULT in the same statement or
  a backfill-first plan; know your DB's locking behavior for the operation and the
  table's size class.
- Run the migration forward on a realistic copy before claiming it works. "It
  parses" is rung 2.
- Data-destroying steps (DROP, DELETE, column removal) never ride along in the
  same migration as the feature change; separate, later, reversible-window task.

## D2. Authentication

- Never write your own token/crypto verification when the repo has a library path;
  never relax verification (audience, expiry, issuer, signature) to fix a bug —
  that "fix" is a vulnerability.
- Any authn change is tested on the deny side: expired, malformed, absent, wrong
  issuer/audience credentials must all still fail (verification-policy §3).
- Session/token invalidation paths (logout, password change, revocation) must be
  re-verified after ANY authn change — they're the paths nobody tests.

## D3. Authorization & data isolation

- Distinguish the questions: authn = "who is this"; authz = "may they do this to
  THIS object". A route with authn and no object-level check is unprotected for
  cross-user access — treat authn-only as a finding, never as sufficient.
- Every new query on shared/multi-tenant tables carries the scoping predicate
  (tenant_id/user_id/workspace_id per repo convention) — verify the convention's
  mechanism (default scope? explicit WHERE? row-level security?) and use the
  repo's, not your own.
- Mandatory tests for any authz-touching change: right user/right object (allow),
  right user/WRONG object (deny — the cross-tenant case), no identity (deny).
- Never "temporarily" bypass authz to make something work in dev. If a bypass
  exists (env-gated), confirm your change doesn't widen it.

## D4. Concurrency

- Before touching code that runs concurrently (workers, async handlers, shared
  caches): write down the shared mutable state and who else touches it. Can't
  answer "who else" → stop, find out (grep for the state's accessors).
- Check-then-act on shared state (exists? → create; balance? → deduct) is a race
  unless atomic (transaction, unique constraint, compare-and-swap, lock). Prefer
  making the DATABASE enforce it (unique index, conditional update) over in-process
  locks — process-local locks don't survive multiple replicas (assume replicas > 1
  for services unless CONFIRMED otherwise).
- State the ordering assumption your code relies on; if you can't, escalation
  trigger 6.

## D5. Retries & idempotency

- Anything retried (queue consumers, HTTP clients with retry, cron that can
  overlap) must be idempotent: same input twice → one effect. Mechanisms in repo-
  convention order: idempotency key, unique constraint + upsert/ignore, natural
  idempotency (absolute writes, not increments).
- Verify by actually invoking twice (verification-policy §3) — reasoning about
  idempotency has a bad track record.
- Retrying a non-idempotent operation is creating a bug, not resilience. Check
  before adding any retry: what happens on retry-after-partial-success?
- Bound every retry (max attempts, backoff); an unbounded retry is an outage
  amplifier.

## D6. External APIs

- Treat external responses as untrusted input: validate shape, handle timeout /
  5xx / rate-limit distinctly from "definitive no" responses (a timeout is UNKNOWN
  outcome, not failure — especially for writes: the operation may have succeeded;
  see D5 for the retry implication).
- Never call paid/stateful external APIs from tests; the repo's mocking convention
  applies (G4). If none exists, wrap the client and mock the wrapper.
- Secrets/keys: only via the repo's existing config path. A key appearing in code,
  logs, error messages, or test fixtures is a hard fail everywhere in this system.

## D7. Destructive operations

Kernel rule 8 applies (name blast radius, verify rollback, ask if irreversible +
unauthorized). Additionally: dry-run mode first where the tool offers one; scope
the operation with an allowlist not a denylist (delete WHERE id IN (...) beats
delete WHERE NOT ...); count-check before executing ("this will affect N rows —
is N plausible?").

## D8. Security-sensitive code paths (crypto, uploads, redaction, PII)

- Changes to crypto, file upload handling, HTML/content sanitization, redaction,
  or PII handling get adversarial review by a tier ≥ author (capability-router §5)
  — no self-approval, no exceptions for "small" changes.
- Redaction/sanitization changes: test with the payloads that SHOULD be blocked
  (the deny corpus), not only happy paths. An allowlist weakened is a finding even
  if all tests pass.
- Log lines added near PII/secrets: verify what the object's serialization
  actually prints, don't assume.

## D9. Tests as a risk domain

- Deleting or skipping a failing test to go green is prohibited without written
  justification (see decision-rules R7).
- New tests must fail-when-wrong (verification-policy §2 rung 4 revert-check).
- Test data that resembles real PII (real-looking emails, names, tokens) — use
  obviously-fake values; fixtures get copied everywhere.

## D10. Rollback readiness (Class C completion requirement)

Before handoff, answer in the handoff: "If this change is bad in production, the
undo is: ___" — revert-safe (pure code)? needs migration-down? needs data repair
(then it's trigger-5 territory)? Feature-flag kill switch available? A Class C
change with no rollback answer is incomplete.
