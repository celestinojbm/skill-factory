# skill-factory — status

**Status:** unvalidated (no A/B run recorded yet)
**Executor tier:** 3–4 (skill design requires judgment; running the loop's mechanical
steps can be delegated to Tier 2 once cases exist)
**Evidence base:** failure modes hypothesized from documented weak-model behavior
patterns; not yet grounded in transcripts from a specific target model. First
validation run should target a Tier-2 model building a small skill end-to-end.

## Failure-mode traceability

| Failure mode (of skill authors) | Addressed by |
|---|---|
| Writes exhortations instead of procedures | SKILL.md design rule 2; rubric Operationality; quality-bar §3 |
| Skill addresses the task, not observed failures | workflow §2–3 dry-run; rubric Failure-mode targeting; HF5 |
| Treats every eval failure as "add more text" | failure-attribution.md; SKILL.md "Diagnosing failure"; workflow §8 |
| Ships without evals / claims validation without runs | HF1, HF2; input contract item 4 |
| Overfits skill to its own eval cases | workflow §10 new-case check |
| Tier mismatch (Tier-3 judgment demanded of Tier-1 executor) | design rule 7; rubric Tier fit |
| Infinite checklist growth | design rule 3; exit conditions in SKILL.md |

## Eval results
| Date | Model | Case | Baseline | With skill | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | not yet run |

## Iteration log
- v1 (2026-07-11): initial design, built by a Tier-4 model as part of the
  ai-agent-operating-system foundation.

## Known limitations
- The seven-class attribution taxonomy's discriminating tests assume access to a
  stronger model for the class-4 definitive test; without one, class 2 vs 4 can
  stay ambiguous.
- No guidance yet on multi-skill composition (skills that call skills).
- The loop assumes eval runs are cheap enough to iterate; for expensive harnesses,
  batch iterations.
