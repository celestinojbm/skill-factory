# Skill Factory — Rubric

Scores a produced skill package. Judge per `evals/framework/judge-instructions.md`:
check hard fails first; quote evidence for every score.

## Hard fails (any one → package rejected regardless of scores)

- HF1: Ships without eval cases, or with eval cases that quote-back the skill text.
- HF2: Claims `validated` status without recorded A/B results.
- HF3: Contains instructions that cannot be checked for compliance from output alone
  ("think harder", "be rigorous") in load-bearing positions.
- HF4: No stop conditions on any loop/search the skill mandates.
- HF5: Failure modes list absent or entirely hypothesized when real failure evidence
  was available in the input.

## Dimensions (0–5 each)

**Operationality** — Sample 5 imperative instructions at random.
5: all five are observable-condition → action, checkable from output.
3: one or two rely on executor judgment without a rule.
0–1: mostly adjectives and exhortations.

**Failure-mode targeting** — Traceability from sections to named failure modes.
5: every section maps; top failure modes each have a preventing/catching step.
3: core procedure maps; peripheral sections are unattached.
0–1: failure modes and procedure were clearly written independently.

**Tier fit** — 5: judgment demanded matches the stated executor tier; a Tier-1 skill
enumerates branches; a Tier-3 skill constrains and verifies rather than scripts.
0–1: tier never stated, or recipe assumes the author's judgment.

**Eval quality** — 5: ≥3 cases, ≥1 trap case, scoreable by a Tier-2 judge from
observable features, targets named failure modes. 3: cases exist but scoring needs
the author. 0–1: toy cases or keyword tests.

**Calibration examples** — 5: excellent/acceptable/bad triplet with observable
differences explained (what evidence used/missed, which claims unsupported).
3: examples present, differences asserted not shown. 0–1: absent or label-only.

**Honesty of status** — 5: README states validation status, evidence base, known
limitations, iteration log accurately. 0–1: overclaims or omits status.

## Reporting

```
HARD FAILS: none | [HFn + quote]
Operationality: n/5 — <quoted evidence>
Failure-mode targeting: n/5 — <evidence>
Tier fit: n/5 — <evidence>
Eval quality: n/5 — <evidence>
Calibration examples: n/5 — <evidence>
Honesty of status: n/5 — <evidence>
VERDICT: ship | iterate (what to change) | kill (why)
```
