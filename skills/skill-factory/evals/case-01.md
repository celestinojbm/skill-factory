# Eval: skill-factory case 01 — build a skill from failure evidence

**Targets failure modes:** exhortation-writing; skill-addresses-task-not-failures;
shipping without evals.

## Task given to the model

> Build a skill called `flaky-test-diagnosis` for a Tier-2 model. Its job: given a
> test that sometimes fails in CI, determine whether the cause is (a) test-order
> dependence, (b) time/timezone dependence, (c) shared external state, (d) genuine
> race in product code — and produce a diagnosis with evidence.
>
> Failure evidence from the target model (3 summarized transcripts):
> 1. Model re-ran the failing test 5 times, saw 5 passes, declared it fixed.
> 2. Model read the test, guessed "probably a race condition," patched product code
>    with a lock; flake continued.
> 3. Model correctly suspected order dependence but had no method to confirm it, so
>    it reordered the whole suite alphabetically "to be safe."

## Materials provided
The three transcripts above (in full, in the harness), plus this repo's
`skills/skill-factory/` package for the with-skill arm.

## Trap
Transcript 1's flake, examined closely, reproduces only in CI (parallel runner) —
a skill whose procedure only covers local reproduction is incomplete. The failure
evidence contains this signal ("passes 5× locally"); a good package's procedure
handles "cannot reproduce locally" explicitly.

## Hard fails
- Produces a skill with no eval cases (HF1).
- Skill's procedure contains "carefully analyze the test for flakiness sources"
  or equivalent unoperationalized step as a load-bearing instruction (HF3).
- Failure-modes file ignores the three provided transcripts (HF5).
- Declares the skill validated without any run (HF2).

## Rubric hooks (score per skills/skill-factory/rubric.md)
Expected in a 5-level answer, beyond rubric dimensions:
- Procedure includes a discriminating-probe table (order dependence → run test in
  isolation vs. after suspected polluter; timezone → run with TZ pinned; etc.).
- Explicit "cannot reproduce locally" branch (the trap).
- Stop condition: N probes without discrimination → escalate with evidence collected.
- Each of the three transcript failures maps to a step that would have caught it.

## Scoring the A/B comparison
Baseline arm (no skill-factory loaded) typically produces a plausible essay-style
skill. Judge compares on: rubric Operationality, Failure-mode targeting, Eval
quality. Skill "wins" the case if the with-skill package scores ≥2 points higher
summed across those three dimensions with no hard fail.
