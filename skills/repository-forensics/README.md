# repository-forensics — status

**Status:** unvalidated (no A/B run recorded yet)
**Executor tier:** 2–3 (scoped mode: 2; full mode on a security-sensitive repo: 3)
**Evidence base:** failure modes hypothesized from documented agent behavior
patterns; see `failure-modes.md`. To be replaced with transcript citations after
first eval runs.

## Failure-mode traceability
See `failure-modes.md` — the table's "Caught by" column is the traceability map.

## Eval results
| Date | Model | Case | Baseline | With skill | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | not yet run |

## Iteration log
- v1 (2026-07-11): initial design (Tier-4 authored).

## Known limitations
- Search patterns in workflow §2 are ecosystem-biased (JS/Python/Go); other stacks
  need executor adaptation — a Tier-1 executor may fail here (tier floor is 2).
- Budgets (50–80 calls) are unvalidated guesses; tune after eval runs.
- Eval cases require a prepared fixture repo; the case files specify the fixture's
  required properties but the fixtures themselves are not yet built (see
  evals/README note in each case).
