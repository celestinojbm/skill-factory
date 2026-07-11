# AI Agent Operating System

A layered operating system of policies, skills, evaluations, and project context
that lets less-capable AI models perform complex software-engineering work
reliably. Built by a frontier model under a scarce-capability constraint: the
high-value judgment is encoded here as observable procedures, decision rules, and
tests — so it keeps working when frontier access is gone.

(Repository name note: this lives in `skill-factory` for hosting reasons; its
content is the `ai-agent-operating-system` described throughout.)

## What this is NOT

Not a giant prompt. Not motivational language ("be thorough") — every instruction
is meant to be checkable from an agent's output. Not tuned to one repository:
project specifics live in separable profiles. And not a claim that prompts fix
everything: the system treats capability limits as real and makes escalation a
first-class, structured outcome.

## Layout

```
core/                    The kernel + policies (the only always-loaded file is
                         core/AGENT_OPERATING_SYSTEM.md; it routes to the rest)
skills/
  skill-factory/         Meta-skill: create/test/evaluate/improve skills
  repository-forensics/  Reconstruct a repo's real state before changing it
  autonomous-implementation/  Disciplined non-trivial implementation
  adversarial-review/    Try to prove an implementation wrong before accepting it
evals/framework/         A/B protocol, scoring, hard-failures, judge instructions
                         (eval CASES live with their skills: skills/*/evals/)
exemplars/               Worked excellent-vs-bad examples of the cross-cutting
                         formats (escalation, handoff); per-skill calibration
                         triplets live in skills/*/examples/
project-profiles/        Portable per-project context (template + Nova Context,
                         Dona — currently unverified scaffolds, honestly labeled)
```

## How to deploy it

**Claude Code / compatible agent runtimes:** each skill's `SKILL.md` has standard
frontmatter — symlink or copy `skills/*` into the runtime's skills directory.
Put the kernel (`core/AGENT_OPERATING_SYSTEM.md`) into the project's agent
instructions file (CLAUDE.md / AGENTS.md or equivalent), or reference it from
there. Policies and skill support files load on demand via the kernel's routing
table.

**Any other agent:** everything is plain Markdown with no runtime dependencies.
Load the kernel always; load routed files when their trigger fires.

**Model routing:** `core/capability-router.md` maps task signals to model tiers.
The economic thesis: a validated skill moves a task down one tier
(Tier-3 work → Tier-2 model + skill).

## How to know it works

The system is built to be tested, not believed:

```
Model A without <skill>   vs.   Model A with <skill>
same case, same fixture, same harness → hard-fail rate + dimension profile
```

Protocol: `evals/framework/ab-protocol.md`. Every skill ships with ≥3 eval cases
and a rubric; every skill's README records its validation status honestly.
**Current status: all four skills are `unvalidated` — designed and internally
audited, zero A/B runs executed.** The next owner's highest-leverage work is
building the eval fixtures and running the first comparisons (see each skill's
README "Known limitations").

## Core ideas (30 seconds)

1. **Kernel + routed modules** — small always-on invariant set; everything else
   loads on trigger. Context is a budget.
2. **Task classes T/S/C** gate ceremony — trivial tasks get 3 rules, risky tasks
   get the full machinery.
3. **Evidence labels** (CONFIRMED/INFERRED/ASSUMED/UNKNOWN) make honesty
   mechanical and reviewable.
4. **Artifacts or it didn't happen** — every procedure step emits something a
   judge can check. This is what makes weak-model evaluation possible.
5. **Hard fails ≠ quality scores** — trust-destroying behaviors (fabricated
   results, invented facts) gate absolutely; quality is a profile, not a number.
6. **Escalation is structured output** — a package that transfers evidence, not
   an apology.
7. **Failure attribution before prompt-patching** — seven distinct causes of a
   bad run; only one of them is fixed by more instructions.

## Self-critique checklist (apply to every new/changed artifact)

1. Operational, or merely well-written? 2. Could a weaker model misread it?
3. Vague language? 4. Unnecessary bureaucracy? 5. Compliance verifiable?
6. Handles failure? 7. Stop conditions? 8. Distinguishes model limits from
instruction failures? 9. Encourages false confidence? 10. Does the agent know
what to do when the normal workflow breaks?

Findings from the v1 audit of this repo itself: `AUDIT.md`.
