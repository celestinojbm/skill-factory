---
name: repository-forensics
description: Reconstruct the real state of an unfamiliar repository before making changes — architecture, data flows, trust boundaries, baseline health, dead vs. live code, unfinished work. Use when entering a new codebase, when asked "what is the state of this project", before any Class C change in unfamiliar territory, or after your mental model of a repo has been proven wrong once.
---

# Repository Forensics

Prevents the highest-cost agent failure in existing systems: acting on an imagined
architecture. The output is a state assessment in which every claim is labeled
CONFIRMED / INFERRED / ASSUMED / UNKNOWN, ending in a recommended safest next action.

## When to use / when not to use

Use: unfamiliar repo + nontrivial task; repo-wide questions; audit/handover;
your beliefs about this repo already failed you once this session.
Do NOT use in full: for a Class T/S change in a repo you know — run only §Scoped
mode below. Full forensics on a typo fix is ceremony (anti-pattern E).

**Scoped mode:** for a localized task, run the same procedure restricted to the
subsystem you will touch plus its direct callers/callees and its tests. Same output
template, sections trimmed to the scope. Typical budget: 10–20 tool calls.

## Input contract

- Repo access (read) and ability to run read-only commands. Ability to run tests is
  strongly preferred; if absent, "Current baseline" is UNKNOWN and must say so.
- The purpose of the investigation (a pending task, an audit) — it sets the depth.
- If the repo has a `project-profiles/` entry, load it FIRST; verify its claims
  rather than rediscovering them (cheaper), and report profile drift as findings.

## Core rules

1. **Docs are claims, not facts.** README/comments/wiki are recorded as ASSUMED
   until verified against code or runtime. Where doc and code disagree, code wins
   and the contradiction goes in the report (§9 Contradictions).
2. **No silent fact-promotion.** An inference never becomes CONFIRMED by being
   repeated. Confidence changes only by citing new evidence.
3. **Presence of code ≠ live capability.** A feature counts as CONFIRMED-working
   only with a live wiring path: entry point → route/registration → execution →
   test or observed run. Otherwise it is at best "present, wiring INFERRED" —
   dead/experimental/unfinished code is the norm, not the exception.
4. **Time-boxed.** Full mode default budget: ~50–80 targeted tool calls or ~45 min.
   Hitting the budget with sections unfilled is fine — that's what UNKNOWN is for.
   The report says what was not examined.

## Procedure (full mode)

Ordered so each phase narrows the next. Per-phase details in `workflow.md`.

1. **Boundaries & inventory** — what is in this repo vs. external; languages,
   services, packages; size and shape (`ls`, manifests, lockfiles, docker/compose,
   CI config). Artifact: repo map skeleton.
2. **Entry points** — every way execution starts: mains, route registrations, CLI
   commands, cron/schedulers, queue consumers, webhooks, migrations. Artifact:
   entry-point table with file:line.
3. **Runtime architecture** — processes/services and how they talk (HTTP, queue,
   DB, shared files). Reconstruct from code (imports, clients, configs), not from
   diagrams found in docs. Artifact: component list + communication edges, each
   edge cited.
4. **Data flows & persistence** — for each core datum: where it enters, is
   validated, stored, transformed, exits. Locate schemas/migrations. Artifact:
   flow narratives for the 2–4 most important data types.
5. **Trust boundaries** — where identity is established, where authorization is
   checked, what crosses tenant/user lines, what handles secrets, what is
   internet-reachable. Artifact: boundary list with enforcement point file:line —
   or an explicit "enforcement point NOT FOUND" (a finding, possibly critical).
6. **Baseline health** — run build, tests, linters. Record verbatim results.
   Pre-existing failures are findings, not your debt. No test run possible →
   baseline UNKNOWN, stated.
7. **History & intent** — recent commits/branches/TODOs/FIXMEs: what was being
   built last, what stopped mid-flight, unmerged work. Artifact: recent-intent
   summary with commit citations.
8. **Liveness discrimination** — for suspicious areas: dead? duplicated? legacy
   kept for compatibility? experimental? Decision rules in `workflow.md` §8.
9. **Contradictions & unknowns sweep** — reconcile everything gathered; list what
   contradicts what, and what remains unknown that MATTERS for the stated purpose.
10. **Assessment & next action** — fill `output-template.md`. The recommended next
    action must be the safest useful one: smallest step that either delivers value
    or converts a top UNKNOWN into knowledge.

## Output contract

Use `output-template.md` (13 sections). Every claim in sections 3–11 carries an
evidence tag; CONFIRMED claims carry a citation (file:line or command output).

## Completion criteria

- [ ] All 13 template sections present (UNKNOWN-marked where unfilled, with reason).
- [ ] Zero unlabeled material claims; zero CONFIRMED without citation.
- [ ] Baseline section quotes actual command output or states why none was possible.
- [ ] At least one contradiction or unknown surfaced (a report with none on a real
      repo usually means the sweep was skipped — if genuinely none, say so explicitly).
- [ ] Recommended next action is specific (files/commands) and justified by the risks section.

## Escalation

Likely triggers here: contradictory evidence that a discriminating probe can't
resolve (trigger 2); no trustworthy baseline for a security-sensitive repo
(trigger 7). Escalate with the partially filled template — it IS the evidence package.
