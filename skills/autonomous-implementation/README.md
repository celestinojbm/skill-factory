# autonomous-implementation — status

**Status:** unvalidated (no A/B run recorded yet)
**Executor tier:** 2 for Class S with this skill; 3 for Class C (with adversarial
review pairing per capability-router §5)
**Evidence base:** failure modes hypothesized from documented agent behavior
patterns (`failure-modes.md`); to be grounded after first eval runs.

## Failure-mode traceability
See `failure-modes.md` "Caught by" column.

## Relationship to core
This skill deliberately does NOT restate `core/execution-policy.md` (workflow and
step contracts live there). If editing this skill, keep that boundary: process =
core policy; implementation judgment + risk domains = here. Duplication between
them will drift.

## Eval results
| Date | Model | Case | Baseline | With skill | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | not yet run |

## Iteration log
- v1 (2026-07-11): initial design (Tier-4 authored).

## Known limitations
- risk-domains.md covers the common web-service domains; embedded, mobile, ML
  pipelines, and frontend-state domains are absent.
- Gate G3's "green every increment" assumes a test suite fast enough to run per
  increment; no guidance yet for hour-long suites (needs a targeted-subset rule).
- Eval cases need fixture repos (specified in case files, not yet built).
