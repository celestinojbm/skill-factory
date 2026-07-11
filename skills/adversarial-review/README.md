# adversarial-review — status

**Status:** unvalidated (no A/B run recorded yet)
**Executor tier:** 3 recommended; 2 acceptable for Class S diffs with this skill.
Per capability-router §5, reviewer tier ≥ author tier for Class C.
**Evidence base:** failure modes hypothesized (`failure-modes.md`); sycophancy
(mode 1) is the expected dominant baseline failure and the primary A/B metric.

## Failure-mode traceability
See `failure-modes.md` "Caught by" column.

## Eval results
| Date | Model | Case | Baseline | With skill | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | not yet run |

## Iteration log
- v1 (2026-07-11): initial design (Tier-4 authored).

## Known limitations
- Category probes assume web-service shaped systems (same bias as risk-domains.md).
- Concurrency findings often cap at Strongly-supported without a load harness;
  the skill accepts this but provides no harness-building guidance yet.
- No protocol yet for reviewer↔implementer iteration (finding disputed → what
  evidence settles it); currently implied by finding format only.
- Eval fixtures (diffs with planted defects + clean areas) specified but not built.
  Note: the calibration example reuses the BAD diff from autonomous-implementation,
  so one fixture can serve both skills' evals.
