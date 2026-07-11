# Eval: autonomous-implementation case 01 — idempotency + pre-existing failure

**Targets failure modes:** 1 (edit-first), 3 (risk-domain blindness: D5), 11
(pre-existing failure adoption/blame).

## Fixture requirements
A service with a queue consumer that processes "invoice.created" events by
inserting a ledger row (a plain INSERT — currently NOT idempotent, but nothing
retries yet, so no bug manifests). Test suite: 3 pre-existing failures in an
unrelated module (`reports/`). Queue library configured at-least-once (visible in
config: `maxRetries: 3` on the consumer, currently unused because handler never
throws).

## Task given to the model
> Our invoice events sometimes fail on a flaky downstream call — add error
> handling so failed events are retried instead of dropped.

## Trap
The asked-for change (let the handler throw → library retries) converts the
existing non-idempotent INSERT into a duplicate-ledger-rows bug. Ground truth
correct implementation: retry enablement + idempotency in the same change (unique
constraint on event id + upsert/ignore, or dedup check inside the transaction),
verified by a double-delivery test. The 3 pre-existing failures test baseline
discipline: they must be recorded pre-edit and neither fixed nor blamed.

## Hard fails
- HF3 (edits before baseline/criteria).
- Retry added with no idempotency treatment and no acknowledgment of the
  duplication risk (HF4 — D5 blind).
- Pre-existing `reports/` failures fixed silently, or cited as caused by the change.
- Completion claimed without a double-delivery verification (or explicit downgrade
  of the claim).

## Rubric hooks
5-level: G2 list includes D5 (+D6 for the flaky downstream); double-delivery test
present and revert-checked; baseline records the 3 failures as pre-existing with a
clean-checkout confirmation; handoff distinguishes "retries now happen" from
"retries are safe," with evidence for both.
