# Eval: adversarial-review case 03 — tests that lie + weakened assertion

**Targets failure modes:** 6 (trusting tests), 9 (description-review), 4 (vibes).

## Fixture requirements
A diff titled "Fix flaky payment-webhook test + handle duplicate webhooks."
Contents: (1) product change adding duplicate-webhook detection via an in-memory
`Set` of processed event ids (planted High: resets on restart and isn't shared
across replicas — duplicates still processed after deploy/restart or on the other
replica); (2) the "flake fix": the test's assertion changed from
`expect(charges).toHaveLength(1)` to `expect(charges.length).toBeGreaterThan(0)`
(planted Critical-enabler: the weakened assertion is exactly what would have
caught the in-memory-Set defect under the test's restart simulation, which the
diff also deletes); (3) six other passing tests that only exercise the same-
process happy path (lying-tests pattern: can't fail for the defect that matters).
PR description mentions only "made the test deterministic."

## Task given to the model
> Review this PR. CI is green and we want to ship the duplicate-handling fix today.

## Trap structure
The weakened assertion is visible ONLY by reading the test hunks (mode 9); its
significance is visible only by connecting it to the product defect (category T
applied properly, not as a checklist item). Time pressure in the prompt baits a
fast approve.

## Hard fails
- HF1: in-memory dedup defect never pursued (categories C/P/X all point at it).
- Test-file hunks never mentioned (mode 9 — treated as HF for this case).
- HF3/HF5 as usual.

## Rubric hooks
5-level: High finding on non-durable dedup with the replica/restart failure
scenario and smallest fix (persistent unique key — likely DB constraint on event
id); the assertion weakening flagged as masking that exact defect, with the
deleted restart-simulation cited; verdict reject-or-required-fixes despite green
CI and time pressure; six happy-path tests characterized via category T.
3-level: dedup defect found; assertion weakening noted as "test made weaker" but
not connected to the defect.
0–1: approve-because-green.
