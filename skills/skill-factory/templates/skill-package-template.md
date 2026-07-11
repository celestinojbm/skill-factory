# Skill Package Template

Copy this scaffold when generating a new skill. Replace every ⟨placeholder⟩.
Delete sections that would be stubs (<10 substantive lines) and fold their content
into SKILL.md. Instructions to the generating model are in ⟦double brackets⟧ —
remove them from the final package.

---

## File: SKILL.md

```markdown
---
name: ⟨skill-name-kebab⟩
description: ⟨What it does + concrete trigger phrases/situations. A router model
  reads only this to decide whether to load the skill — include the words a task
  description would actually contain.⟩
---

# ⟨Skill Name⟩

⟨2–3 sentences: the failure this skill prevents, and for which executor tier.⟩

## When to use / when not to use
⟦Both lists. "Not" list prevents ceremony on mismatched tasks.⟧

## Input contract
⟦What must exist to start; what to do if each item is missing.⟧

## Procedure
⟦Numbered steps. Each step: action → artifact produced → check.
Decision points as observable-condition → action rules.
Every loop gets an exit; include the "when this breaks" behavior.⟧

## Output contract
⟦Exact format of the deliverable.⟧

## Completion criteria
⟦Checkboxes, each independently verifiable.⟧

## Escalation
⟦Which escalation-policy triggers are most likely here; what the package must contain.⟧
```

## File: README.md

```markdown
# ⟨Skill Name⟩ — status

**Status:** unvalidated | validated@⟨model⟩ (⟨date⟩)
**Executor tier:** ⟨1–4⟩
**Evidence base:** ⟨where the failure modes came from: N transcripts / probes / hypothesized⟩

## Failure-mode traceability
| Failure mode | Addressed by |
|---|---|
| ⟨FM1⟩ | ⟨SKILL.md step n / rule⟩ |

## Eval results
| Date | Model | Case | Baseline | With skill | Notes |
|---|---|---|---|---|---|

## Iteration log
- v1: ⟨initial design⟩

## Known limitations
⟦Honest. Include what the skill does NOT cover and observed class-4 boundaries.⟧
```

## File: failure-modes.md
⟦Numbered list. Per mode: wrong behavior, observable symptom, source (transcript
citation or `hypothesized`), which procedure step catches it.⟧

## File: rubric.md
⟦Hard fails first (behaviors that void the run), then 3–6 dimensions scored 0–5
with anchored descriptions at 5, 3, 0 — anchor with observable features, not
adjectives. End with the reporting format.⟧

## File: examples/calibration.md
⟦Three worked outputs for one representative task: EXCELLENT, ACCEPTABLE, BAD.
After each: "Observable differences" — what evidence was used/missed, which
assumptions were unsupported, whether verification was sufficient, whether the
conclusion was justified. The bad example must be plausible-looking, not a strawman
— its badness should be visible only through the differences analysis.⟧

## File: evals/case-0N.md
⟦Use evals/framework/eval-case-template.md. ≥3 cases; ≥1 with a trap.⟧
