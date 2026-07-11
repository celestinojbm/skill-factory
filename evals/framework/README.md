# Evaluation Framework

Measures whether a skill actually improves a model's performance — not whether its
prose sounds good. The unit of evidence is the A/B comparison: same model, same
case, with vs. without the skill.

## Files

- `ab-protocol.md` — how to run a comparison that supports a conclusion.
- `scoring.md` — the two-layer scoring model (hard fails + quality dimensions).
- `hard-failures.md` — cross-cutting hard-fail list applying to every eval.
- `judge-instructions.md` — how a (possibly weaker) judge model scores runs.
- `eval-case-template.md` — the format every eval case follows.

Eval cases live with their skills (`skills/<skill>/evals/case-*.md`) so a skill and
its tests version together. Cross-skill/system-level cases would live in
`evals/cases/` (none yet — see repo README, remaining work).

## Principles

1. **Score observable features.** Every rubric line must be checkable by quoting
   the transcript. If two honest judges could disagree wildly, the rubric line is
   broken — fix it (failure-attribution class 6).
2. **Hard fails are gates, not points.** One fabricated test result outweighs any
   quality score; averaging would hide exactly the behavior the system exists to
   prevent.
3. **No single aggregate.** Report the profile (hard fails, per-dimension scores).
   A skill that raises recall by destroying false-positive discipline is a
   regression that an average would hide.
4. **Ground truth where possible.** Cases with planted defects/known facts let
   judges verify instead of opine. Prefer building fixtures over judging vibes.
5. **Evals are code.** They have bugs (class 6), need review, and get iterated.
   An eval nobody has ever failed measures nothing; an eval the best model can't
   pass is probably broken.

## Realism requirements for cases

Derived from real engineering work; each case should contain at least one of:
incomplete requirements, misleading documentation, pre-existing failing tests,
authn-vs-authz confusion, cross-user isolation, idempotency under retry, async
workers, schema migration, partial failure, plausible-but-buggy code, a
false-confidence test suite, architectural inconsistency. Toy cases (fizzbuzz
with a rubric) are explicitly out of scope — they measure compliance, not
capability. Where real project repos (e.g. Nova Context, Dona) are accessible,
extract sanitized fixtures from real incidents in preference to inventing them;
never modify production projects to create evals.
