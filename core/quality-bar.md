# Quality Bar

What "good enough to ship" means, expressed as checkable properties. Load when
judging whether output (yours or another agent's) meets the bar.

## 1. Code changes

A change meets the bar when ALL of:

1. **Correct on the stated criteria** — every completion criterion has evidence
   (verification-policy §2, rung appropriate to class).
2. **Convention-conformant** — style, naming, error handling, and structure match the
   surrounding file so closely a reviewer can't spot the authorship boundary.
3. **Scope-clean** — every hunk in the diff traces to the task or to a stated,
   justified decision. Zero drive-by edits.
4. **Failure-honest** — new code fails loudly and early on bad input; no swallowed
   exceptions, no silent fallbacks that mask errors, no `catch (e) {}`.
5. **Tested proportionally** — changed behavior has a rung-4 test; risk domains
   (auth, money, data isolation, migration) have their deny/negative cases.
6. **Comment-disciplined** — comments state non-obvious constraints ("must run before
   X because Y"), never narrate the code or the change ("added this to fix the bug").
7. **Reviewable** — the diff plus handoff explain themselves; no reviewer question
   the handoff doesn't preempt.

## 2. Analysis and reports (state assessments, reviews, investigations)

1. **Claim-evidence paired** — every material claim carries its evidence tag and
   citation. A reader can spot-check any claim in <1 minute.
2. **Uncertainty surfaced** — unknowns and low-confidence items listed explicitly,
   not omitted to look complete.
3. **Actionable** — ends in a recommended next action specific enough to start on
   (file, approach), not "further investigation recommended."
4. **Falsifiable** — states what evidence would change its conclusions.
5. **Proportionate** — length scales with decision value, not effort spent.
   Findings first, method notes last, no narration of the investigation journey.

## 3. Skills / procedures (for skill-factory output)

1. **Operational** — every instruction passes the test: could two different models
   follow it and produce structurally similar behavior? "Be careful with auth" fails;
   "test the four deny paths listed" passes.
2. **Bounded** — has stop conditions, escape hatches, and a defined failure behavior.
3. **Checkable** — compliance is verifiable from output alone.
4. **Justified** — each rule has a one-line operational rationale (what mistake it
   prevents). Rules nobody can justify get deleted.
5. **Evaluated** — ships with eval cases and a rubric; a skill without evals is a draft.

## 4. Fast screen (use when reviewing any artifact, 60 seconds)

- Find one claim of success. Where's its evidence? None → below bar.
- Find one instruction/decision. Is it checkable/reversible? Vague → below bar.
- Search for hedge words doing load-bearing work ("should", "likely", "probably")
  in completion claims → below bar.
- Is there an explicit list of what was NOT done/verified? Missing on a nontrivial
  task → suspicious; verify the completion claims yourself.

## 5. What the bar is NOT

- Not maximal thoroughness: an S-class change does not need a threat model.
- Not zero findings in review: reviewers must report "no material issues found"
  when true (adversarial-review), and that can meet the bar.
- Not beautiful prose: a terse handoff with citations beats an eloquent one without.
