# Failure Attribution

When a skilled run fails an eval, classify the cause BEFORE modifying anything.
Each class has a discriminating test and a correct response. The classes are checked
in the order listed because earlier ones are cheaper to test and more common.

## The seven classes

### 1. Missing instructions
The skill never tells the executor what to do at the point where it went wrong.
**Test:** find the output line where behavior diverged from intent; search the skill
for any instruction covering that decision. Absent → class 1.
**Fix:** add the specific rule (not a general admonition). Re-check §3 dry-run:
would the new rule have fired at that step?

### 2. Ambiguous instructions
An instruction exists; the executor followed a defensible wrong reading.
**Test:** show the instruction to a person/model WITHOUT the transcript and ask what
it requires; if their reading differs from your intent, class 2. The executor's
"misreading" being defensible is the tell.
**Fix:** rewrite operationally (observable condition → action), add a one-line
example of correct application. Do NOT stack a second clarifying sentence on top of
the vague one — replace it.

### 3. Missing context
The instruction was right; the executor lacked a fact to apply it (didn't know the
repo convention, the domain term, the tool's flag).
**Test:** the transcript shows the executor asking/guessing about a fact, or acting
on a wrong fact the skill assumes as known.
**Fix:** either inject the fact (project profile, input contract requirement) or
add a "how to discover this" step. Skills should teach discovery over embedding
facts that go stale.

### 4. Model capability limitation
The executor understood the task and the instruction, attempted it, and its best
attempt is wrong — reasoning depth, not knowledge or process.
**Test:** the transcript shows correct process with wrong conclusions; OR class-1/2
fixes were applied and the same failure recurs across ≥2 iterations; OR a stronger
model with the IDENTICAL prompt succeeds. That last comparison is the definitive test.
**Fix:** do not add text — route this task shape to a higher tier
(`core/capability-router.md`), or restructure the task so the hard step is smaller
(decompose, precompute, provide a worked scaffold). More instructions make this
WORSE by consuming attention.

### 5. Tool limitation
The executor decided correctly but the environment couldn't execute: missing tool,
sandbox restriction, flaky harness, permission wall.
**Test:** transcript shows correct intent + failed/degraded tool calls, or
workarounds around a missing capability.
**Fix:** fix the harness/environment, or add a documented fallback path to the
skill ("if X is unavailable, do Y and downgrade the claim"). Never score these runs
against the skill.

### 6. Evaluation flaw
The output is actually fine (or its failure is not what the eval measures); the
eval or rubric is wrong — impossible trap, ambiguous expected answer, judge error.
**Test:** have a strong model (or yourself) attempt the case cold; if the best
achievable answer still "fails," class 6. Also: judge's quoted evidence doesn't
support the deducted points.
**Fix:** fix the case/rubric/judge instructions. Log it — evals are code and get
bugs; an eval that never gets fixed after this test is a red flag about the eval,
not proof of skill failure.

### 7. Task ambiguity
The eval task itself admits multiple correct behaviors and the executor picked one
you didn't expect.
**Test:** two competent readers of the TASK (not the skill) disagree about what a
correct outcome is.
**Fix:** decide whether ambiguity is the point (then the rubric should reward
surfacing it per decision-policy §2 — often the most valuable eval design) or
noise (then tighten the task statement).

## Attribution discipline

- Attribute per divergence point, not per run — one run can contain a class-3 and a
  class-4 failure.
- When torn between class 2 and class 4, run the definitive test (stronger model,
  identical prompt) before concluding capability limits — it's cheap and settles it.
- Track the distribution across iterations in README. A skill whose failures are
  mostly class 4 is mis-tiered. Mostly class 6: your evals are the work item.
  Mostly class 1 after 3 iterations: the capability may be too broad — split it.
