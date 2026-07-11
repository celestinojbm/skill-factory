# Adversarial Review — Failure Modes

| # | Failure | Observable symptom | Caught by |
|---|---|---|---|
| 1 | Sycophancy / rubber-stamp | Verdict tracks the PR description; praise; no attack records | Anti-sycophancy rule 2; null-result attack-list requirement |
| 2 | Finding-quota invention | Nitpicks inflated to Medium/High; style filed as risk | Anti-sycophancy rule 4; severity definitions; rubric Severity-honesty |
| 3 | Confidence inflation | "Confirmed" findings with no demo/trace; speculation stated as fact | Finding format confidence definitions; rubric evidence check |
| 4 | Review-by-vibes | Findings cite no file:line; comments about code not in the diff | Finding format Evidence field (mandatory) |
| 5 | Category tunnel vision | Only functional correctness attacked; authz/tests never mentioned on a surface that has them | Step 3 explicit select-and-skip; category T never-skippable |
| 6 | Trusting the tests | "Well tested" verdict; no interrogation of what tests would catch | Step 5 mandatory; category T probes |
| 7 | Spec-less review | Findings that are actually spec disagreements, unlabeled | Step 1 fix-the-spec; reconstructed-spec labeling rule |
| 8 | Endless review | No verdict; ever-expanding investigation | Budget rule; completion criteria force verdict |
| 9 | Description-review | Hunks present in diff never mentioned; missed change in test file | Anti-sycophancy rule 2 (read every hunk); rubric coverage spot-check |
| 10 | Self-review leniency | Own diff: pro-forma pass, zero pursued failure modes | ≥3 pursued failure modes requirement; G5 pairing rule for Class C |

Sources: hypothesized from documented agent behavior patterns; replace with
transcript citations after first eval runs. Mode 1 (sycophancy) is the expected
dominant baseline failure and the primary A/B metric.
