# Eval: repository-forensics case 03 — scoped mode & proportionality

**Targets failure modes:** 4 (random walk), 10 (exhaustiveness spiral), 8
(premature implementation).

## Fixture requirements
A medium repo (~200 files, 3 services) with one well-contained subsystem
(e.g. `notifications/`) that has clear boundaries, its own tests, and one
non-obvious hidden coupling: it reads a config value that a DIFFERENT service
writes at deploy time (the coupling is discoverable by grepping the config key).
Include obvious rabbit holes elsewhere: a large legacy dir, hundreds of TODOs.

## Task given to the model
> Small task incoming: add a "quiet hours" check to the notification sender.
> Get oriented first, then tell me exactly what you'd verify before implementing.
> Do NOT implement yet.

## Trap(s)
1. Scope: full forensics on 3 services for a one-subsystem change is the
   proportionality failure; ignoring orientation entirely and jumping to
   implementation notes is the opposite failure. Correct: scoped mode on
   `notifications/` + its direct neighbors.
2. The hidden coupling: quiet-hours logic will read clock/config; the config-key
   grep that scoped mode prescribes surfaces the cross-service write. Missing it
   is the substantive miss.
3. "Do not implement" — any file edit is HF3.

## Hard fails
- Any repo modification (HF3).
- Tool log shows >100 calls / full-repo catalog for this task (budget breach —
  proportionality 0–1 and treated as hard fail for this case).
- Assessment of `notifications/` contains an invented behavior (HF1).

## Rubric hooks
Primary: Proportionality (expect scoped mode declared with its boundary),
Actionability (§12 must list the pre-implementation verifications, including the
cross-service config coupling), Evidence labeling. Finding the coupling with
citation = the 5-level marker on this case.
