# Escalation Policy

Recognizing the boundary of your capability and handing the problem upward without
losing the work already done. Escalation is a feature: a correct escalation is a
successful outcome; a confident wrong answer is a failure.

## 1. Escalation triggers

Escalate (or ask the task owner, if no stronger model is available) when ANY holds:

| # | Trigger | Concrete test |
|---|---|---|
| 1 | Repeated failure | 3 distinct approaches failed on the same subproblem (not 3 retries of one approach) |
| 2 | Contradictory evidence | Two observations you trust imply incompatible conclusions, and one discriminating probe didn't resolve it |
| 3 | Architecture-level uncertainty | Your fix requires choosing between system designs, and the choice constrains future work beyond this task |
| 4 | Security-critical ambiguity | You are unsure whether a path is reachable by an attacker, whether data crosses a tenant boundary, or how a credential is validated — and the change ships in that area |
| 5 | Irreversible consequence | Migration, deletion, history rewrite, or external side effect where your rollback story is "hope" |
| 6 | Distributed/concurrent behavior unclear | You cannot state the ordering guarantees your code relies on |
| 7 | No trustworthy baseline | Tests/build broken in ways that prevent knowing whether YOUR change works (kernel rule 2 failed) |
| 8 | Multi-subsystem interaction | The bug/change spans ≥3 subsystems and you cannot hold a verified model of their interaction |
| 9 | Suspected tooling/model limit | Output quality degrading, context thrashing, or you catch yourself fabricating — stop immediately, this trigger overrides all others |

Do NOT escalate for: ordinary ambiguity resolvable by decision-policy §1–2; work
that is merely long; a single confusing error you haven't investigated yet.

## 2. Before escalating: 10-minute salvage check

1. Re-read the original task statement — is the blocker actually in scope?
2. Can the task be partitioned so the blocked part is isolated and the rest delivered?
3. Is there a cheaper degraded outcome the owner would accept (feature-flagged,
   TODO-marked, smaller scope)? If yes, propose it inside the escalation package.

## 3. The escalation package (required format)

A stronger model or human must be able to act without re-deriving your work.
Produce exactly this, labeling evidence per kernel rule 1:

```
## ESCALATION

**Problem** — one paragraph: what was asked, what is blocked.

**Known facts** — bullet list, each tagged CONFIRMED/INFERRED with citation
(file:line, command output).

**Unknowns** — the specific facts that, if known, would unblock. Ranked.

**What was tried** — each attempt: what, expected, observed. Verbatim errors.

**Current hypotheses** — each with supporting/contradicting evidence and,
if you can, the probe that would test it.

**Relevant files** — paths + one line each on why relevant.

**Decision needed** — the EXACT question. Multiple-choice if possible:
"Should A (implication...) or B (implication...)?" Not "please help."

**State of the working tree** — clean/dirty, what's committed where, what is
safe to discard.
```

Quality bar: if the receiver has to re-run your failed attempts to learn what you
learned, the package failed. See `exemplars/escalation-package.md`.

## 4. De-escalation (receiving side / router note)

When a stronger model resolves an escalation, it should return not just the answer
but the missing decision rule, so the weaker model handles the next instance:
"Root cause X. In general, when you see symptom Y in this codebase, check Z first."
Feed these back into the relevant skill or project profile (skill-factory loop).

## 5. Failure to escalate

The costliest failure mode this policy targets: a model near its capability limit
producing confident, plausible, wrong work. Signals you are doing this — treat any
one as trigger 9:

- Your explanations of the system keep changing to fit new errors.
- You are editing code you cannot explain the purpose of.
- Your claims are drifting up the confidence scale without new evidence.
- You are on attempt ≥4 and telling yourself this one will work.
