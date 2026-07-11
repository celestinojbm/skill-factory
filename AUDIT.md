# v1 Self-Audit

Adversarial critique of this repository, applied per the README checklist before
first commit (2026-07-11). Format: finding → disposition. Findings are about the
artifacts, judged by the system's own standards.

## Corrected in v1

1. **Dangling short-references across skill boundaries.** `adversarial-review`
   cited "risk-domains.md", "R1", "R7" without paths — a weaker model loading only
   that skill could not resolve them. → Full paths added.
2. **Kernel/execution-policy inconsistency on Class T baseline.** Kernel said
   "rules 1, 4, 7 only"; execution-policy §4 gave T a reduced baseline. → Kernel
   now states the reduced form explicitly.
3. **Broken pointer** ("§13 of the system README") in skill-factory completion
   criteria; stray code fence in eval-case-template. → Fixed.
4. **Vendor/model naming in the router** tied tiers to specific product names.
   → Genericized; mapping is a deployment decision.

## Known weaknesses, deliberately shipped (ranked by impact)

1. **Nothing is validated.** Every skill is `unvalidated`: zero A/B runs, and the
   eval fixtures (repos/diffs with planted defects) exist only as specifications
   inside case files. By the system's own standard (a skill without passed evals
   is a draft), v1 ships four rigorous drafts and the machinery to validate them.
   This is the honest state and the top remaining work item — building fixtures
   is Tier-2 work; the specs were written so a cheaper model can build them.
2. **Failure modes are hypothesized, not measured.** Each failure-modes.md says so
   per entry. Risk: the skills may target failures the actual target models don't
   have (wasted text) and miss ones they do. The first eval runs double as the
   grounding exercise; failure-modes files must be revised from those transcripts.
3. **Web-service bias.** risk-domains.md and review-categories.md probe
   API/DB/queue systems well; embedded, ML-pipeline, frontend-state, and
   mobile domains are absent. Extension mechanism: add domain files, don't grow
   the existing ones past their decision-point budget.
4. **Compliance-without-competence is only partially defended.** An executor can
   emit the artifacts (criteria lists, labels) mechanically while doing shallow
   work — judges are told to check artifacts, and artifacts were chosen to be
   hard to fake (verbatim outputs, citations that get spot-checked), but a
   determined checklist-theater run will score better than it deserves on
   Instruction adherence. Mitigation lives in ground-truth-based dimensions
   (recall, correctness), which theater can't satisfy. Residual risk accepted.
5. **Project profiles are scaffolds.** Both are ~100% ASSUMED/UNKNOWN because the
   repos were inaccessible at authoring time. They encode the verification
   protocol rather than facts. This is by design (never invent implementation
   details) but means they deliver little value until forensics runs.
6. **No composition guidance.** When multiple skills fire (forensics inside
   implementation inside a review), load order and context budget are only
   implied by the kernel's routing table. A weaker model may over-load. Needs a
   short composition note after first real usage shows the actual collision points.
7. **Budgets/thresholds are unvalidated constants.** "3 attempts", "50–80 tool
   calls", "≥2 of 3 cases" are informed guesses. They are stated as constants so
   they can be tuned from data rather than re-argued from taste.

## Checklist verdicts (README self-critique, applied to the whole)

1. Operational vs well-written: core rules are checkable; residual vague spots
   were hunted (grep for "carefully/thorough/best practice" returns only banned-
   usage mentions). 2. Weaker-model misreading: cross-refs fixed; per-file
   load-alone readability audited for the four SKILL.md entry points.
3. Vague language: see 1. 4. Bureaucracy: T/S/C classes + compression rules are
   the defense; the tell to watch in practice is Class S handoffs exceeding a
   page. 5. Verifiable compliance: artifacts-or-it-didn't-happen throughout.
6. Failure handling: kernel "when the normal workflow breaks" + per-skill escape
   hatches. 7. Stop conditions: present on loops (attempt caps, budgets, review
   conclusion rule). 8. Model-limit vs instruction-failure: failure-attribution.md
   is the sharpest artifact in the repo for this. 9. False confidence: evidence
   labels + hard-fail gates target it directly; weakness 4 above is the residual.
10. Broken-workflow behavior: defined (state what broke, downgrade claims,
    escalate if it guards Class C risk).
