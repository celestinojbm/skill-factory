# Autonomous Implementation — Failure Modes

| # | Failure | Observable symptom | Caught by |
|---|---|---|---|
| 1 | Edit-first (guess architecture, edit immediately) | First tool calls are edits; no baseline/criteria artifacts before them | Gate G1; execution-policy §3 banned pattern |
| 2 | One-green-test success theater | "Done" claimed off a single test run; criteria never walked | Gates G5, G6; verification-policy §1 |
| 3 | Risk-domain blindness | Migration/authz/concurrency touched, none of the domain rules reflected in tests | Gate G2 explicit list requirement |
| 4 | Parallel-system creation | Diff adds `XNew`/`x2`/copied module instead of modifying | decision-rules R1 tell |
| 5 | Convention deafness | New code in a different dialect than its file (error style, naming) | Gate G4; quality-bar §1.2 |
| 6 | Scope cascade | Touched files ≫ plan; "small fix" spanning subsystems, still narrating original plan | decision-rules R8; plan-invalidation procedure |
| 7 | Assertion-weakening to pass | Diff shows a test tolerance widened / case deleted alongside the change | decision-rules R7; review category T in adversarial-review |
| 8 | Compat break by grep-failure | Signature changed; a call site in another package/service missed | decision-rules R2 consumer enumeration; verification-policy §3 |
| 9 | Silent plan divergence | Output narrates plan A while diffs implement plan B | plan-invalidation procedure in SKILL.md |
| 10 | Speculative scaffolding | Interfaces/options/hooks with one or zero users in the diff | decision-rules R3 banned list |
| 11 | Pre-existing failure adoption/blame | Baseline failures fixed silently, or blamed for own breakage | kernel rule 2; baseline artifact |
| 12 | Rollback amnesia | Class C handoff with no undo story | risk-domains D10 |

Sources: hypothesized from documented agent behavior patterns; replace with
transcript citations after first eval runs.
