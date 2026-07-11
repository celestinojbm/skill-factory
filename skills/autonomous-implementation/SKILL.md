---
name: autonomous-implementation
description: Implement non-trivial code changes with disciplined execution — baseline, completion criteria, incremental change, verification, self-review, handoff. Use for any Class C implementation task, for Class S tasks in unfamiliar or risky territory (auth, migrations, concurrency, payments, data isolation), or when told to "implement/build/fix" something substantial autonomously.
---

# Autonomous Implementation

Prevents the pattern: receive task → guess architecture → edit immediately → run one
test → declare success. The base workflow and step contracts live in
`core/execution-policy.md` — load it; this skill does not restate it. What this file
adds: the judgment rules for implementation decisions (`decision-rules.md`), the
mandatory rules for risk domains (`risk-domains.md`), and hard gates weaker
executors need spelled out.

## Input contract

- A task statement. If you cannot restate it as observable behavior ("after this
  change, X happens instead of Y"), resolve that first (decision-policy §2) —
  implementing an unrestatable task is guessing.
- Repo understanding sufficient to name the files you'll change and their callers.
  If missing → repository-forensics scoped mode first. Do not skip this because the
  task "seems clear"; the task being clear and the codebase being understood are
  different facts.
- A baseline (execution-policy). No baseline possible → say so; treat all
  "didn't break it" claims as ASSUMED; consider escalation trigger 7.

## Hard gates (checked, not vibes)

G1. **No edit before**: task class stated; baseline recorded; completion criteria
    written. (For Class S these can be 4 lines total; they still must exist.)
G2. **Risk-domain check**: before planning, list which of the domains in
    `risk-domains.md` the change touches. Each touched domain's rules become part
    of your plan and your completion criteria. "None" is a legitimate answer and
    must be stated explicitly (it's checkable, and being wrong about it is a
    review finding).
G3. **Increment gate** (Class C): every commit/checkpoint leaves build green and
    tests passing; if an increment can't (atomic interface change), it is declared
    in the plan, minimized, and never spans a risk domain boundary.
G4. **Convention gate**: before writing new code in a file, read enough of it (or
    its siblings) to answer: error-handling idiom? naming scheme? test file
    location/pattern? DI/config access pattern? Your code must be dialect-
    indistinguishable (quality-bar §1.2).
G5. **Self-review gate**: before handoff, run adversarial self-review — for Class C,
    the full `skills/adversarial-review/SKILL.md` against your own diff, with the
    honesty rule that finding your own bugs now is success, not embarrassment.
G6. **Completion gate**: kernel rule 3. Partial completion is reported as partial.

## Compression

This skill inherits execution-policy §4: Class S may compress artifacts to one line
each; gates G1, G4, G6 are never skippable. If you find yourself running full
ceremony on a rename, reclassify the task (kernel §0) instead of resenting the skill.

## When implementation invalidates the plan

Discovering mid-implementation that the plan was wrong (hidden coupling, wrong
assumption about a callee) is normal and NOT a failure. The failure is continuing
to narrate the old plan while improvising. Procedure: stop; update plan + risks +
criteria explicitly (3 lines); check the update against risk domains; continue.
If the discovery moves the task into a new risk domain or doubles its scope →
that's a scope change: surface it (decision-policy §1) before continuing.

## Output contract

The handoff package (context-policy §4), plus: the completion-criteria walk with
per-criterion evidence, and the risk-domain list from G2 with what was done per
domain.

## Completion criteria (for this skill's own execution)

- [ ] G1 artifacts exist and predate the first edit (verifiable from transcript order).
- [ ] Risk-domain list stated; touched domains' rules reflected in tests/criteria.
- [ ] Diff inspected hunk-by-hunk; every hunk traceable to plan or explicit decision.
- [ ] Verification ladder rung appropriate to class reached (verification-policy §2).
- [ ] Handoff package complete, including what was NOT verified.

## Escalation

Most likely triggers here: 1 (three failed approaches), 5 (irreversible without
rollback), 7 (no baseline). Escalate with the standard package; include your diff
and the criteria walk so the receiver starts from your best state, not from zero.
