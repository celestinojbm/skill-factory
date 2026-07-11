# Autonomous Implementation — Decision Rules

The recurring judgment calls, as rules with observable conditions. General decision
method is `core/decision-policy.md`; these are its implementation-specific
instantiations.

## R1. Modify existing vs. create parallel

Default: **modify the existing implementation.** Creating a parallel system
(`utils2.js`, `NewPaymentService`, a second serializer) requires one of:
(a) the old one is confirmed-broken AND fixing in place is riskier than migrating
callers; (b) the task explicitly commissions a replacement; (c) an incremental
migration where old and new coexist BY PLAN with a written retirement step.
If you create a parallel path without a caller-migration + retirement plan, you
have created permanent duplication — the plan is part of the deliverable.
Tell: you're writing a function whose name is an existing function's name plus a
qualifier (`...New`, `...V2`, `...Fixed`). Stop and justify or merge.

## R2. Compatibility

Before changing any signature, wire format, schema, status code, event shape, or
config key, enumerate its consumers:
- All in-repo (grep — cite count) → change them in the same increment; no compat
  shim needed unless deploys are staggered (check: are components deployed
  independently? UNKNOWN → assume yes for services, no for monoliths).
- Any consumer outside the repo (other services, stored data, public API, exported
  types)? → breaking change. Options in order: additive change (new field/endpoint,
  old kept), versioned change, coordinated break (needs task-owner sign-off).
- Persisted data is a consumer of the OLD format forever: any reader change must
  handle rows/objects written before your change, or migrate them (see risk-domains).

## R3. Speculative abstraction

Write the concrete version until the third occurrence, then extract — extraction is
cheap later; wrong abstractions are expensive forever. Banned without present need:
config options nothing sets, interfaces with one implementation, hooks nothing
consumes, "extensible" registries with one entry, generic types with one
instantiation. Exception: a boundary the task explicitly says will vary (e.g.
"support multiple storage backends" is IN the requirements — then the interface is
the task, not speculation).

## R4. Respecting conventions you dislike

The repo's convention wins over your preference even when yours is objectively
better (kernel rule 4, quality-bar §1.2). You may note the better way in the
handoff's "Found but not fixed." You may deviate only when the convention is
confirmed-broken (causes bugs, not style pain) — and then flag the deviation
explicitly in the handoff, don't smuggle it.

## R5. Error handling in new code

Match the file's idiom (G4) for mechanism; for policy, defaults when the repo has
none discernible: fail fast and loud at entry points (validate, reject with
specific error); no silent catch-and-continue; no fallback values that mask
failures of required operations; error messages carry the failing value/id, not
just "failed". Wrapping every call in try/catch "to be safe" is the same failure as
no handling — both hide which operations are EXPECTED to fail.

## R6. Adding dependencies

A new third-party dependency for something the repo already has a pattern for
(HTTP client, date lib, validation) is a convention violation (R4). A genuinely new
need: prefer stdlib > existing transitive dep > new dep. New dep requires: license
check, maintenance signal (recent release), and a one-line justification in the
handoff. For Class C repos (security-sensitive), a new dependency is a task-owner
decision, not yours.

## R7. When tests contradict the task

If an existing test asserts the OLD behavior your task changes: the test is part of
the old contract — update it in the same increment, and say so in the handoff
(reviewers must see contract changes). If an existing test fails NEITHER before nor
after but blocks your approach (e.g. asserts an implementation detail), changing it
is allowed with justification. If you find yourself weakening an assertion to make
your change pass (removing a check, widening a tolerance, deleting a case), stop:
that is usually the test catching a real bug in your change. Weakening requires
written justification tied to the task's intended behavior change.

## R8. Stopping a runaway task

If mid-task the touched-file count exceeds ~2× plan, or a "small fix" has cascaded
through 3+ subsystems: stop. This is evidence the plan's model of the system was
wrong. Re-plan from current knowledge (often: revert to last green checkpoint and
take the newly-obvious smaller path) rather than pushing through. Sunk diff is not
a reason to continue.
