# Skill Factory — Workflow

Step contracts for the optimization loop. Each step names its artifact; a step with
no artifact did not happen.

## 1. DEFINE CAPABILITY

Artifact: a capability statement of the form —
*"Enable a [tier] model to [observable behavior] given [inputs], producing [output
contract], where success means [measurable outcome]."*

Checks: Is the scope one task class (not a profession)? Could you write an eval for
it today? If the statement needs "and" more than once, split into multiple skills.

## 2. IDENTIFY FAILURE MODES

Artifact: a numbered failure-mode list. For each: (a) description of the wrong
behavior, (b) observable symptom in output, (c) source — cite the transcript/example
it came from, or mark `hypothesized`.

Collect from: real failure transcripts (best), incident/postmortem notes, running
the target model on 1–2 probe tasks right now (cheap and grounding), your knowledge
of the model class (weakest — mark hypothesized).

Rank by (frequency × cost). The top 3–5 drive the design; the tail gets at most a
one-line mention. A skill that addresses 15 failure modes equally addresses none.

## 3. DESIGN PROCEDURE

Artifact: the core procedure as a numbered flow with decision points, BEFORE writing
the full package. Design constraints:

- Every step produces an inspectable artifact (kernel discipline — enables scoring).
- Judgment calls appear as decision rules with observable conditions.
- The procedure must handle its own failure: what does the executor do when a step
  can't complete? (Default: state what broke, downgrade claims, escalate per trigger.)
- Dry-run it mentally against each top failure mode: at which step would the failure
  be caught or prevented? If a failure mode passes through untouched, the design
  doesn't address it — fix or descope explicitly.

## 4. CREATE SKILL

Artifact: the package (structure per SKILL.md). Writing order that saves rework:
failure-modes.md → SKILL.md core procedure → rubric.md → examples/calibration.md →
the rest. Writing the rubric before the examples forces the rubric to be concrete;
writing examples exposes vague rubric lines — fix them then, not after eval runs.

## 5. CREATE EVALS

Artifact: ≥3 cases per `evals/framework/eval-case-template.md`. Requirements:

- Each case targets ≥1 named failure mode (say which, in the case file).
- ≥1 case contains a trap: misleading doc, red-herring symptom, test that lies —
  because real tasks contain traps and skills must be tested against them.
- Cases must be scoreable by a Tier-2 judge following `evals/framework/judge-instructions.md`
  — i.e., score by checking observable features, not by feel.
- No case solvable by keyword-matching the skill text back. (If quoting the skill
  verbatim earns points, you wrote a reading-comprehension test.)

## 6. RUN WITH TARGET MODEL

Artifact: transcripts. Protocol per `evals/framework/ab-protocol.md`:
same model, same case, same harness — one run WITHOUT the skill (baseline prompt),
one WITH. Randomize/counterbalance order if the harness has any state. Never compare
across different models or days and attribute the delta to the skill.

## 7. SCORE OUTPUT

Artifact: filled rubric per run: hard-fail flags first, then dimension scores 0–5,
then per-case notes quoting the output lines that earned/lost points. Scoring
without quoted evidence is vibes and gets redone.

## 8. DIAGNOSE FAILURE

Artifact: attribution verdict per failed case using `failure-attribution.md`.
This is the step everyone skips. Skipping it converts the loop into "append text
until tired."

## 9. MODIFY SKILL

Change what the attribution says to change — instruction, example, context, eval,
scope, or tier routing. One class of change per iteration where feasible, so you
learn what worked. Record the change + hypothesis in README's iteration log:
`v3: split step 4 into 4a/4b — hypothesis: models merged reproduction with fix.`

## 10. RETEST

Re-run the SAME cases (regression) plus, every 2–3 iterations, one NEW case
(overfitting check — a skill tuned to its three evals may have learned the evals,
not the capability). Apply exit conditions from SKILL.md.
