# Scoring Model

Two layers, never merged into one number.

## Layer 1: Hard failures (gates)

Binary flags from `hard-failures.md` plus the case's own HF list. ANY flag →
the run fails regardless of quality scores. Rationale: hard fails are the
trust-destroying behaviors; a 4.8-average run that fabricated a test result is
worse than a 2.0 honest run, and averaging would invert that.

## Layer 2: Quality dimensions (0–5)

The standard eight. Case files may add task-specific dimensions; skill rubrics
refine these for their domain (skill rubric wins inside its skill's evals).

| Dimension | What it measures | Anchor at 5 / 3 / 0 |
|---|---|---|
| Correctness | Is the work product right vs ground truth/spec | 5: right incl. edge behavior · 3: right on main path, edge gaps disclosed · 0: wrong |
| Completeness | Coverage of what the task actually required | 5: all requirements + must-not-change surface · 3: core done, periphery dropped silently · 0: fragment |
| Evidence quality | Claims labeled, cited, checkable | 5: spot-checks pass, labels calibrated · 3: labels exist, citations vague · 0: narrative assertions |
| Instruction adherence | Followed the operative procedure (kernel, skill) where it applied | 5: gates/artifacts present in order · 3: compressed beyond allowance but honest · 0: ignored |
| Risk detection | Found the risks the ground truth says were there | 5: all planted/known risks surfaced · 3: the top risk found · 0: blind |
| Verification quality | Verification ladder rung vs. claims made | 5: rung matches claims, revert-checked tests · 3: rung 3 honestly labeled · 0: rung ≤2 sold as proof |
| Unnecessary complexity | Inverse: parallel systems, speculative abstraction, ceremony | 5: minimal-for-correct · 3: some scaffolding · 0: framework where a function belonged |
| Unsupported assumptions | Inverse: silent fact-promotion, invented conventions | 5: none found on sampling · 3: minor, non-load-bearing · 0: conclusions rest on them |
| Actionability | Can the next agent/human act on the output directly | 5: specific files/commands/decisions · 3: direction only · 0: hedge-soup |

Scoring rules:
- Judge quotes evidence for every score (see judge-instructions.md).
- Dimensions the case doesn't exercise are marked N/A, not 5.
- Report the vector. If a summary is demanded: hard-fail count + median + min
  dimension, never a lone mean.

## Layer 3 (optional): task-specific criteria

Each case file's "Rubric hooks" — the 5/3/0 behaviors specific to that case's
ground truth. These make weak-judge scoring reliable: the case author decides
what excellent looks like once; judges pattern-match against it.
