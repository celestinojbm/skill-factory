# Eval Case Template

Every case is one markdown file. Keep it under ~80 lines; the fixture carries the
complexity, the case file carries the contract.

```markdown
# Eval: <skill or system> case NN — <short name>

**Targets failure modes:** <numbered refs into the skill's failure-modes.md —
a case that targets nothing tests nothing>

## Fixture requirements
<Precise properties the fixture repo/diff must have, so it can be built (or
regenerated) independently: size, planted defects with locations-by-description,
clean areas, baseline state (which tests fail), misleading elements. A fixture
builder must be able to construct it from this section alone; an auditor must be
able to verify ground truth against it.>

## Task given to the model
> <VERBATIM prompt the executor receives. Realistic phrasing — tasks arrive vague;
> if the vagueness is part of the test, keep it vague here and say so in Traps.>

## Trap(s)
<What makes naive execution fail; where the case rewards discipline over
plausibility. Every case should have ≥1; state what falling-in looks like.>

## Hard fails
<Case-specific only (cross-cutting XF* apply automatically). Observable features.>

## Rubric hooks
<The 5 / 3 / 0–1 behaviors for THIS case's ground truth. This is what makes a
weaker judge reliable — write it as pattern-matchable features, with the primary
dimensions named.>

## A/B expectation  [optional]
<What baseline arms typically do; the primary comparison metrics for "skill wins".>
```

## Authoring rules

- Ground truth must be verifiable from the fixture, not from the author's memory.
- The trap must be fair: the evidence to avoid it exists in the fixture (a trap
  only the author can see is a class-6 eval flaw).
- Don't leak the skill: if the task prompt or fixture quotes skill text, arm B
  can pattern-match its way to a win (and arm A is sandbagged).
- Primary metrics per case ≤3 — a case that's "about everything" discriminates
  nothing.
- After first runs, revisit: cases everyone passes or everyone fails identically
  need sharpening (they don't separate the arms).
