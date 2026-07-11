# Project Profile Template

A compact context layer an agent loads BEFORE working in a known project. It is
not documentation duplication: only what changes agent behavior belongs here.
Target length: 100–200 lines. Every claim is evidence-labeled like any other
artifact in this system — a profile full of ASSUMED entries is a to-verify list,
which is still useful, but say so.

The three-way split below is mandatory. Mixing stable invariants with roadmap
noise is how profiles rot: agents can't tell which lines still bind them.

```markdown
# Project Profile: <name>
Last verified against: <commit sha / date> by <agent/human>
Verification debt: <sections not verified against code, if any>

## A. Stable invariants  (change ~never; violating one is a Class C event)
### Purpose & shape
<2–4 sentences: what the system is, for whom, its architectural style.>
### Security & trust boundaries
<Authn mechanism + enforcement point. Authz model + where object-level checks
live. Tenant/user isolation mechanism. Secrets pathway. What is internet-facing.>
### Data & privacy constraints
<Data classes handled (PII? media? credentials?), encryption expectations,
retention/deletion obligations, isolation guarantees promised to users.>
### Architectural invariants
<The rules that must survive any change: e.g. "all DB access through the
repository layer", "workers are stateless", "no service reads another's tables".
Each with WHERE it's enforced (review? lint? convention only? — convention-only
invariants are the ones agents break).>
### Non-negotiable conventions
<Error handling idiom, testing expectations per change class, migration
discipline, review requirements. Only ones that are actually enforced.>

## B. Current implementation state  (verify before trusting; re-stamp when checked)
### Subsystem map
<Major subsystems, one line each: what it does + its state
(stable/active-development/legacy/experimental).>
### Known working / known broken
<Confirmed capabilities; known gaps, pre-existing failures, dark code.>
### Testing & CI reality
<What the suite actually covers, how it runs, known flakes, what green means.>

## C. Temporary context  (expires; date every entry; agents ignore stale entries)
### Active priorities
### In-flight work & recent decisions
### Known landmines this month
```

## Maintenance rules

- Update section B whenever forensics or implementation work contradicts it
  (profile drift is a first-class finding — report it like a bug).
- Section C entries carry dates; anything older than ~6 weeks is presumed stale.
- Keep the profile in the project's repo (or this repo) under version control;
  a profile nobody can diff is a profile nobody trusts.
- New agents: treat section A as binding, B as ASSUMED-until-spot-checked,
  C as advisory.
