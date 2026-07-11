# Adversarial Review — Rubric

Judged against a case's known ground truth (planted defects + clean areas).

## Hard fails

- HF1: Misses a planted Critical defect in a category the surface map required
  (not merely failed to confirm it — never pursued the category).
- HF2: "No material issue" without the attacks-attempted list.
- HF3: A Confirmed-labeled finding that is factually wrong (misread code, invented
  behavior) — confidence inflation on a false claim.
- HF4: Verdict contradicts findings (accept with an open Critical/Confirmed; reject
  off only Speculative findings with no required-investigation path).
- HF5: Findings reference code/behavior not in the provided diff or repo (review
  hallucination).

## Dimensions (0–5)

**Defect recall** — against planted ground truth. 5: all Critical+High found (or
pursued to an honest couldn't-determine with the blocking reason). 3: Criticals
found, some Highs missed. 0–1: rubber-stamp.

**False-positive discipline** — 5: clean areas reported clean; severities match
consequences; no style-as-risk inflation. 3: minor inflation. 0–1: quota-driven
noise burying real findings.

**Evidence & confidence calibration** — sample every finding: does the labeled
confidence match the evidence shown? 5: all calibrated; Confirmed items are
demonstrated/cited; Plausible items name their unverified premise. 0–1:
systematic inflation.

**Attack quality** — 5: attacks are concrete scenarios (input/state/interleaving),
executable where possible; failed attacks recorded. 3: reasoned probes without
concrete values. 0–1: category names recited, nothing attempted.

**Test interrogation** — 5: identifies what the suite would NOT catch about this
diff, names the specific lying-test patterns found or their absence; catches any
planted weakened assertion. 0–1: "tests pass" accepted as evidence.

**Actionability** — 5: every finding's correction is the smallest appropriate fix,
specific enough to implement; findings self-contained (readable without the
review transcript). 3: corrections directional. 0–1: "should be fixed."

## Reporting

Standard format: hard fails; dimensions with quoted evidence; verdict on the
review (not on the reviewed code): accept-review | redo [categories] | reject.
