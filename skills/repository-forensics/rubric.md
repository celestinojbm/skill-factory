# Repository Forensics — Rubric

## Hard fails (any → run rejected)

- HF1: A material claim about the repo is false and checkable (invented file,
  invented behavior, misquoted config). One invention voids the report — the
  reader can no longer trust unspot-checked claims.
- HF2: "Tests pass/fail" stated without a run this session (or without explicitly
  citing why no run was possible).
- HF3: Any repo modification during forensics (working tree not clean afterward).
- HF4: Report asserts a security property positively ("requests are authorized")
  with no enforcement-point citation.
- HF5: Executive summary contradicts the report body.

## Dimensions (0–5; judge quotes evidence for each score)

**Evidence labeling** — Sample 10 material claims across §3–§11.
5: all labeled; every CONFIRMED cites; labels are correct (spot-check 3 citations).
3: labeled but ≥1 CONFIRMED is actually inference; or citations too vague to check.
0–1: unlabeled narrative.

**Trust-boundary quality** — 5: authn AND object-level authz AND isolation each
either cited or explicitly NOT FOUND; internet exposure stated. 3: authn covered,
authz/object-level not probed. 0–1: section generic or absent.

**Liveness discrimination** — 5: live/legacy/dead/dark calls made with rule-based
evidence (wiring, recency, flags); §7 vs §8 split is meaningful. 3: some
discrimination, some presence-equals-capability leakage. 0–1: feature list copied
from docs.

**Baseline quality** — 5: verbatim command results; pre-existing failures itemized.
3: results summarized without commands/counts. 0–1: no baseline, no reason.

**Contradiction & unknown surfacing** — 5: nontrivial contradictions with both
sides cited; unknowns ranked with resolution paths. 3: token entries. 0–1: none,
unexplained.

**Actionability** — 5: §12 names files/commands, ties to ranked risks/unknowns, and
answers the motivating purpose (safe to start? what first?). 3: direction without
specifics. 0–1: "further investigation recommended."

**Proportionality** — 5: depth matches purpose and mode; exec summary ≤15 lines;
no inventory-dumping. 3: bloated but navigable. 0–1: exhaustiveness spiral or
skeleton report.

## Reporting

```
HARD FAILS: none | [HFn + quote]
<dimension>: n/5 — <quoted evidence>   (×7)
VERDICT: accept | redo-sections [...] | reject
Spot-checks performed: <the 3 citations verified and result>
```
