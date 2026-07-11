# Context Policy

Managing what you know across long tasks, session boundaries, and handoffs between
agents. Load when: a task will outlast your context, you are resuming prior work,
or you are handing work to another agent or model.

## 1. The problem this solves

Agents lose state in predictable ways: context truncation drops the middle of the
session; a resumed session inherits conclusions without the evidence behind them;
a handoff receiver treats the sender's assumptions as facts. Every rule here exists
to make state survivable and evidence re-checkable.

## 2. Durable state beats context

Anything you will need later goes in a file or commit, not in conversation memory:

- Working notes → a scratch file (`NOTES.md` in scratch space, not committed to the
  repo unless the project does this).
- Verified facts about the repo → cite file:line so they can be re-confirmed cheaply.
- Progress → commits at green states with behavior-describing messages.
- Decisions + reasons → one line each in your notes at the moment of deciding.
  Reconstructing "why did I do X" from a diff is expensive and error-prone.

Rule of thumb: if losing your context right now would cost more than 15 minutes of
rework, you are overdue to externalize state.

## 3. Resuming work (yours or others')

Never trust inherited conclusions at their original confidence level.

1. Read the handoff/notes/PR description. Extract its claims.
2. Downgrade: every inherited CONFIRMED becomes ASSUMED until you re-verify or can
   cite its recorded evidence. Cheap re-verification first (does the file still say
   that? do tests still pass?).
3. Re-establish the baseline yourself (kernel rule 2) — the world may have moved.
4. Diff the working tree against the last described state; unexplained differences
   are investigation items, not noise.

## 4. Handoff package (required at end of any nontrivial task)

```
## HANDOFF

**Task** — what was asked (verbatim or tight paraphrase).
**Outcome** — done / partially done / blocked, in one line.
**Changes** — files touched + behavior change per file (not restating diffs).
**Verification** — commands run, results, and the ladder rung reached
(verification-policy §2). What was NOT verified.
**Completion criteria** — each, met/unmet, evidence.
**Decisions** — nonobvious choices + one-line reasons.
**Found but not fixed** — pre-existing issues noticed, with locations.
**Open items** — what remains, in recommended order, with enough context
that the next agent doesn't re-derive it.
**Landmines** — anything that will look wrong but is right, or look safe
but is dangerous.
```

Scale it: Class T handoff is 3 lines. Class C is the full form.
Test: could a different model complete the remaining work using only this package
and the repo? If it would need your conversation history, the package is incomplete.

## 5. Context reconstruction in an unfamiliar repo

Do not read files at random until context fills. Reconstruct in this order, stopping
when you can act:

1. Project profile (if `project-profiles/` has one) — invariants and boundaries.
2. Top-level structure + manifest files (package.json/pyproject/go.mod/etc.) —
   what runs, what it depends on.
3. The entry points relevant to YOUR task, then outward along call paths.
4. Tests adjacent to the code you'll touch — they encode intended behavior more
   reliably than docs.
5. Recent history of the touched files (`git log --follow -5 -- <file>`) — intent
   and churn.

Full-repo understanding is `skills/repository-forensics/SKILL.md`; use it when the
task is repo-wide or your local model of the code has already failed you once.

## 6. Context budget discipline

- Prefer targeted reads (specific symbols, line ranges) over whole large files.
- Summarize each investigated area in your notes in ≤3 lines with citations, so you
  never re-read to re-learn.
- When context is degraded (you notice re-asking yourself settled questions):
  write the handoff package NOW, then continue from it as if resuming.
