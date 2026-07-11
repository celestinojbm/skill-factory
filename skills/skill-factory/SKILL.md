---
name: skill-factory
description: Create, test, evaluate, and improve skills (reusable operating procedures) for AI agents. Use when asked to build a new capability package (debugging, security review, migration planning, etc.), to fix a skill that is underperforming, or to decide whether a failure is a prompt problem at all.
---

# Skill Factory

A skill is a written procedure that makes a weaker model perform reliably at a task
class where it otherwise fails predictably. This meta-skill produces such procedures
and — critically — proves whether they work.

## Input contract

To start, you need (ask for or derive what's missing):

1. **Target capability** — the task class, e.g. "debugging async workers",
   "API design review". Reject scopes that are whole professions ("be a good
   engineer") — split them.
2. **Target model tier** — who will execute the skill (see `core/capability-router.md`).
   A skill for Tier 1 reads differently than one for Tier 3.
3. **Evidence of failure** — at least 3 concrete examples (transcripts, bad outputs,
   incident notes) of the target model failing at this capability, OR the explicit
   statement that this is speculative. Skills built with zero observed failures
   are guesses; label the package `status: unvalidated` until evals run.
4. **Access to eval execution** — can you run the target model on eval cases now?
   If not, the deliverable is the package plus runnable eval instructions, and it
   stays `unvalidated`.

## The optimization loop

```
DEFINE CAPABILITY → IDENTIFY FAILURE MODES → DESIGN PROCEDURE → CREATE SKILL
→ CREATE EVALS → RUN WITH TARGET MODEL → SCORE OUTPUT → DIAGNOSE FAILURE
→ MODIFY SKILL → RETEST
```

Full step contracts in `workflow.md`. The loop's exit conditions:

- **Ship**: with-skill beats without-skill on ≥2 of 3 eval cases on hard-fail rate
  or rubric score, and regresses none. Mark `status: validated@<model>`.
- **Stop iterating**: 3 loop iterations without improvement → the problem is probably
  not the instructions. Run `failure-attribution.md` and act on its verdict (often:
  route the task to a higher tier, fix the eval, or narrow the capability).
- **Kill**: the capability turns out not to have a stable procedure (expert behavior
  varies case-by-case with no extractable rule). Record the negative result in the
  skill's README so nobody rebuilds it.

## Design rules for the skills you produce

1. **Target the failure modes, not the task.** Write down how the model fails
   WITHOUT the skill (from the evidence). Every section of the skill must map to a
   listed failure mode. Sections that don't prevent an observed failure are cut.
2. **Operational or absent.** Apply quality-bar §3: every instruction must be
   executable by a model that does not share your judgment. Convert adjectives to
   procedures: "carefully review" → a numbered check with observable outputs.
3. **Procedures over exhortations, decision rules over principles, checklists only
   at decision points.** A 40-item checklist is a skill smell: weaker models satisfy
   checklists locally and lose the goal. Max ~7 items per decision point; if you
   have more, restructure into a decision tree.
4. **Stop conditions everywhere.** Every loop needs an exit ("after 3 attempts,
   escalate"), every search a budget, every output a length norm.
5. **Examples carry the calibration load.** One excellent/acceptable/bad triplet
   with explained observable differences teaches more than 20 rules. Never label
   quality without stating the observable difference.
6. **Contracts at the boundaries.** Input contract (what the skill needs to start),
   output contract (exact format), completion criteria (how the executor knows it's
   done). Weaker models fail most at boundaries, not middles.
7. **The skill must fit the tier.** Tier-1 skills: rigid recipes, no judgment calls,
   every branch enumerated. Tier-3 skills: judgment allowed, constraints and
   verification mandatory. Writing a Tier-3 skill for a Tier-1 executor is the most
   common factory failure.

## Output structure

Generate the package from `templates/skill-package-template.md`:

```
skill-name/
├── SKILL.md              # entry point: trigger, input contract, core procedure,
│                         # completion criteria, escape hatches
├── README.md             # status (unvalidated/validated@model), evidence base,
│                         # eval results history, known limitations
├── workflow.md           # step-by-step with per-step artifacts     [if >1 page]
├── decision-rules.md     # the judgment calls, as rules             [if any]
├── failure-modes.md      # how executors fail at this + detection   [required]
├── rubric.md             # scoring dimensions + hard fails          [required]
├── examples/calibration.md  # excellent/acceptable/bad, differences explained
└── evals/case-0*.md      # ≥3 cases per evals/framework/eval-case-template.md
```

Merge small files into SKILL.md rather than shipping stubs; a file under ~10 lines
of substance shouldn't exist. SKILL.md must start with YAML frontmatter
(`name`, `description` with concrete trigger phrases) for agent-runtime compatibility.

## Diagnosing failure (do not skip)

When an eval run disappoints, do NOT default to adding more prompt text. Classify
the failure with `failure-attribution.md` first. More instructions fix exactly one
of the seven failure classes (missing instructions) and actively worsen two others
(instruction overload, capability limits).

## Completion criteria

- [ ] Package exists with all required files; no stub files.
- [ ] Every skill section maps to a named failure mode (traceability list in README).
- [ ] ≥3 eval cases, each with hard-fail conditions and rubric hooks.
- [ ] A/B protocol run (or, if no execution access: exact runnable instructions
      written and package marked `unvalidated`).
- [ ] README records eval results or their absence honestly.
- [ ] The self-critique checklist in the repo README applied; corrections made.
