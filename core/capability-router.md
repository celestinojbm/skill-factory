# Capability Router

Deciding which model tier handles a task. Goal: the least expensive tier that can
reliably complete the task, with escalation when evidence shows it cannot.
Vendor-neutral: map tiers to whatever models are available when deploying.

## 1. Tiers

| Tier | Class of model | Example mapping (2026) |
|---|---|---|
| 1 | Inexpensive / fast | Haiku-class |
| 2 | Standard capable | Sonnet-class |
| 3 | Strong | Opus-class |
| 4 | Frontier / scarce | current frontier-tier model, or Tier 3 + human architect |

## 2. Routing by task signals

Route on observable task properties, not topic labels. Evaluate top to bottom;
first match wins. When two rows match, take the higher tier.

| Signal (any of) | Tier |
|---|---|
| Mechanical transform with verifiable output: formatting, renames with tool support, doc cleanup, generating tests from an explicit spec, applying a written recipe | 1 |
| Single-subsystem implementation with existing test coverage; localized debugging with a reproduction in hand; routine integration following an in-repo example | 2 |
| Repository-forensics on an unfamiliar codebase; multi-subsystem change; debugging WITHOUT a reproduction; anything matching Class C risk domains (auth, migration, concurrency, isolation); adversarial review of Tier-2 work; API/schema design | 3 |
| Architecture decisions that constrain future work; escalations that already failed at Tier 3; security design review; irreversible high-blast-radius operations; designing skills/evals themselves | 4 |

Modifiers:
- **No baseline available** (tests broken, env unknown): +1 tier.
- **Written recipe exists** (a skill in this repo covers the exact task shape,
  with completion criteria): −1 tier is usually safe. This is the economic point
  of the whole system: skills convert Tier-3 tasks into Tier-2 tasks.
- **Blast radius contained** (feature-flagged, scratch branch, sandbox): −1 tier
  for the attempt, keep review at the original tier.

## 3. Escalate during execution

Route upward mid-task when escalation-policy §1 triggers fire. The lower tier MUST
produce the escalation package; the higher tier answers the decision, not the whole
task, unless the package shows the task itself was mis-tiered.

## 4. De-escalate

After a higher tier resolves the hard part (decision made, root cause found,
interface designed), push execution back down with the decision recorded in writing.
Signals a task is now lower-tier: a written plan with named files exists; completion
criteria are explicit; the risky decision is made; a reproduction exists.

## 5. Review pairing

Never let the same tier be sole reviewer of its own high-risk work:

- Tier-1 output: spot-check by Tier 2 (sampled, not exhaustive — Tier-1 tasks are
  chosen to be mechanically verifiable, so verification is cheap).
- Tier-2 Class S: self-review per execution-policy suffices.
- Tier-2/3 Class C: adversarial review by a tier ≥ the author's.
- Tier-4 decisions: reviewed by a human or a second independent Tier-3/4 pass —
  frontier output is not exempt from review; it is where wrong answers cost most.

## 6. Routing failures to watch

- **Sticky escalation** — everything drifts to Tier 3 because it "feels safer."
  Counter: require a named routing signal from §2 for any Tier-3+ assignment.
- **Prestige inversion** — spending Tier-4 on volume work (boilerplate, formatting)
  because it's available. Tier 4 is for decisions and designs that get reused.
- **Silent downgrade** — cost pressure routing Class C risk domains to Tier 1–2
  without the recipe modifier. The risk-domain list overrides cost.
- **Retry-as-router** — re-running the same tier hoping for variance instead of
  escalating with a package. Two identical-tier failures = route up or change input.
