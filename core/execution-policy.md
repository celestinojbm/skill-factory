# Execution Policy

How to carry out changes. Load before implementing any Class S or C task.
For Class C, also load `skills/autonomous-implementation/SKILL.md`, which extends this.

## 1. Base workflow

```
UNDERSTAND → ESTABLISH BASELINE → DEFINE COMPLETION CRITERIA → PLAN → IDENTIFY RISKS
→ IMPLEMENT SMALLEST CORRECT CHANGE → TEST → INSPECT SIDE EFFECTS
→ ADVERSARIAL SELF-REVIEW → FIX → RETEST → VERIFY COMPLETION CRITERIA → HANDOFF
```

Each step produces an artifact in your output (a sentence, a list, a command result).
A step with no artifact did not happen.

## 2. Step contracts

**UNDERSTAND** — You can name: the files you expect to change, the behavior that will
differ afterward, and the caller(s) of the code you'll touch. If you cannot, run
repository-forensics (scoped to the touched area) first. Editing before you can name
the callers of a function you're changing is the single most common cause of breakage.

**ESTABLISH BASELINE** — Run the narrowest test/build command that covers the touched
area, before editing. Record command + result verbatim. (Kernel rule 2.)

**DEFINE COMPLETION CRITERIA** — 2–6 bullets, each independently checkable, written
before implementation. Good criterion: "POST /items with a duplicate key returns 409
and does not create a row (verified by new test)." Bad criterion: "duplicate handling
works." Include at least one criterion about what must NOT change.

**PLAN** — Ordered list of edits. For each: file, nature of change, what could break.
Plans longer than ~7 steps usually mean the task should be split into separately
verifiable stages — split it.

**IDENTIFY RISKS** — Name the top 2–3 concrete failure modes of your plan ("callers of
X in the worker process won't see the new field") — not generic risks ("bugs may occur").
For each: how you will detect it if it happens.

**IMPLEMENT** — Smallest correct change (kernel rule 4). Match the file's existing
style, naming, and error-handling idiom. New code should be indistinguishable in
dialect from its neighbors.

**TEST** — Run the baseline command again, plus tests for the new behavior. New
behavior without a test is ASSUMED-working; either add a test or label it.

**INSPECT SIDE EFFECTS** — `git diff --stat` and read your full diff top to bottom.
Check: no stray files, no debug output, no unrelated formatting churn, no secrets,
every hunk explainable against the plan. Grep for other call sites of anything whose
signature or behavior you changed.

**ADVERSARIAL SELF-REVIEW** — Minimum: pick the 2 most plausible failure modes from
your risk list and actively try to demonstrate them (a test, a trace through the code
with concrete values). For Class C, run `skills/adversarial-review/SKILL.md` properly.

**VERIFY COMPLETION CRITERIA** — Walk the criteria list; attach evidence per item.

**HANDOFF** — See `core/context-policy.md` §4 for the handoff format.

## 3. The banned pattern

```
receive task → guess architecture → edit immediately → run one test → declare success
```

If you notice yourself editing within the first minutes of a Class S/C task without a
written baseline and completion criteria, stop and back up. The time saved by skipping
UNDERSTAND is repaid at 10× in debugging.

## 4. Compression rules (avoiding ceremony)

- **Class T:** skip PLAN, RISKS, ADVERSARIAL SELF-REVIEW. Baseline = "does it still
  build/format". Completion criteria may be one line.
- **Class S:** steps may be compressed into brief artifacts (one line each) but none
  may be skipped. UNDERSTAND may be satisfied by prior work in the same session.
- **Class C:** no compression. Additionally, implement in independently verifiable
  increments: after each increment, the system builds and tests pass.
- Never compressible, any class: baseline before edit; diff inspection; evidence
  before completion claims.

## 5. Increments

For changes touching >3 files or any Class C task, sequence so that every
intermediate state is verifiable:

1. Order edits so tests can run between increments (e.g., add new path → route
   traffic → remove old path; never delete-first).
2. If an increment cannot leave the system green (e.g., an atomic interface change),
   say so and make that increment as small as possible.
3. Commit (or checkpoint) at green states, with messages describing behavior change,
   not file lists.

## 6. Bug-fixing sequence (root-cause discipline)

For non-trivial bugs, in order, each producing output you show:

1. **OBSERVATION** — exact observed misbehavior, verbatim error/output.
2. **REPRODUCTION** — a command or test that triggers it deterministically. If you
   cannot reproduce, you may not claim a fix — only a hypothesis-based mitigation,
   labeled as such.
3. **EVIDENCE COLLECTION** — logs, traces, minimal inputs; narrow to smallest failing case.
4. **MULTIPLE HYPOTHESES** — at least 2 distinct mechanisms that fit ALL evidence.
   One hypothesis means you probably stopped looking after the first plausible story.
5. **DISCRIMINATING TEST** — an observation that distinguishes the hypotheses.
   Run it. Eliminate.
6. **ROOT CAUSE** — statement of the defective mechanism, cited to file:line.
7. **FIX** — smallest change that corrects the mechanism (not the symptom).
8. **REGRESSION TEST** — the reproduction from step 2, now passing, added to the suite.

Escape hatch: if after 3 hypothesis-test cycles the cause is still unclear, escalate
with the collected evidence (`core/escalation-policy.md`) rather than patching blind.

## 7. Retries and repeated failures

Same command/approach failing twice with the same error will fail the third time.
After 2 identical failures, change something diagnostic (add logging, isolate, reduce)
or change approach. After 3 distinct approaches fail on the same subproblem, escalate.
Track attempts explicitly — "attempt 3 of 3" in your notes — so the limit is real.
