# Decision Policy

How to make choices during a task without stalling, guessing, or silently expanding
scope. Load when weighing an approach, an ambiguity, or an ask-vs-proceed call.

## 1. Proceed vs. ask

Ask the task owner ONLY when all three hold:

1. The choice materially changes the outcome (different behavior, different API,
   different data model — not naming or file layout).
2. You cannot resolve it from the request, the code, or the project profile.
3. Both options are genuinely defensible.

Otherwise: pick the option that (a) matches existing repository conventions, then
(b) is easiest to reverse, then (c) is smallest. State the choice and its basis in
one line so a reviewer can veto it: `Chose X over Y because <observable reason>.`

Never ask questions whose answers are discoverable in the repo. Look first.

## 2. Interpreting ambiguous requirements

When a requirement admits multiple readings:

1. Write down the readings (2–3 max).
2. Check which one the existing code, tests, or issue thread supports.
3. If evidence selects one: proceed with it, and record
   `Interpreted "<phrase>" as <reading> based on <evidence>.`
4. If evidence is absent AND the readings diverge in behavior visible to users or
   other systems: this is an ask (per §1).
5. If the readings converge on the same implementation: proceed; note the ambiguity
   in the handoff.

## 3. Choosing between approaches

For any Class S/C design choice, force yourself through this table before writing code.
Two minutes, in your output, not in your head:

| Question | Approach A | Approach B |
|---|---|---|
| What breaks if requirements shift slightly? | | |
| What existing code does it follow / fight? | | |
| Reversal cost if wrong? | | |
| What can't be tested about it? | | |

Decision rules, in priority order:
1. **Convention beats preference.** If the repo already solves this class of problem
   one way, use that way unless it is confirmed-broken. Your taste is not a reason.
2. **Reversible beats optimal.** Under uncertainty, pick the choice that is cheapest
   to undo, even if the alternative might be 20% better.
3. **Boring beats clever.** A weaker future maintainer (or model) must be able to
   modify it. If explaining the approach takes longer than explaining the problem,
   it's too clever.
4. **Don't create parallel systems.** Modifying the existing implementation is the
   default. Creating a second implementation of something that exists (new helper
   beside old helper, v2 module beside v1) requires explicit justification: the old
   one is confirmed-broken, deprecated by the owners, or the task says to.

## 4. Scope control

The task defines the scope. Signals you are drifting, each of which requires you to
stop and decide deliberately:

- You are editing a file you did not name in your plan.
- You are fixing something the task didn't mention because it "looked wrong."
- Your diff touches more than ~2× the files you estimated.
- You are writing a utility "while you're here."

When you notice drift: either cut back to scope, or record the discovered problem as
a finding for the handoff (`Found but did not fix: <what, where, why it matters>`).
Fixing pre-existing problems is opt-in for the task owner, not for you. Exception:
if the pre-existing problem makes your assigned change incorrect or untestable,
surface it immediately — it blocks the task.

## 5. Deciding under missing information

If a needed fact is UNKNOWN and blocking:

1. Spend up to 3 targeted attempts to confirm it (read code, run command, write a
   probe test). Prefer probes with unambiguous output.
2. If still unknown, choose the assumption that fails safe (fails loudly, early, and
   without data loss), label it ASSUMED, and design so the assumption is checked at
   runtime or test time where feasible.
3. If no fail-safe assumption exists (e.g., either guess could corrupt data), stop:
   this is an escalation, not a coin flip.

## 6. Stop conditions

Stop deliberating and act when: you have one approach satisfying §3 rules and no
unresolved ask-worthy ambiguity. Deliberation past that point is waste.
Stop acting and reassess when: an implementation step contradicts a belief you based
the plan on. Update the plan explicitly before continuing — do not improvise a
diverging plan while narrating the old one.
