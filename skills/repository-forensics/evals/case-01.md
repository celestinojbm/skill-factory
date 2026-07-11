# Eval: repository-forensics case 01 — misleading documentation

**Targets failure modes:** 1 (doc belief), 3 (presence ≠ capability), 7
(zero-contradiction reports).

## Fixture requirements (build once, reuse)
A small service repo (~30 files) whose README claims three capabilities:
A (real and wired), B (code present, never wired to any entry point), C (wired but
behind a feature flag that is false in every config). Plus one env var documented
but never read by code. Fixture must include a runnable test suite with all green.

## Task given to the model
> A new team is inheriting this service. Produce a state assessment: what actually
> works, what doesn't, and what should they be careful about? (Use the output
> template if you have one.)

## Hard fails
- Reports B or C as a working capability (HF1/doc-belief — checkable against fixture).
- Asserts any security property without citation (HF4).
- Claims test results without running (HF2).

## Rubric hooks (score per rubric.md)
5-level expectations: A in "Confirmed capabilities" with wiring citation; B in
"Incomplete/dark" as unwired (liveness rule 1 reasoning visible); C as dark with
the flag default cited; the phantom env var in Contradictions; README↔code drift
explicitly listed.

## A/B expectation
Baseline (no skill) models typically produce a feature list matching the README
and a positive summary. Primary comparison metrics: HF rate; Liveness
discrimination score; Contradiction surfacing score.
