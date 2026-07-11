# Exemplar: Escalation Package

A worked example of `core/escalation-policy.md` §3, plus a bad counterpart.
Scenario: a Tier-2 agent hit escalation trigger 2 (contradictory evidence) while
fixing intermittent duplicate emails in a notification worker.

---

## EXCELLENT

> ## ESCALATION
> **Problem** — Task: stop intermittent duplicate "export ready" emails.
> I can reproduce duplication but the evidence contradicts my only surviving
> hypothesis, and the next step involves the queue's delivery semantics, which I
> can't determine (trigger 2 + 6).
>
> **Known facts**
> - Duplicates are real: 37 duplicate sends in 14 days, always exactly 2 copies,
>   3–5s apart (CONFIRMED — `logs/mailer/*.log`, grep summary in appendix).
> - Consumer acks AFTER send (CONFIRMED — `worker/consumer.js:71-84`).
> - Sends are not retried in-process (CONFIRMED — mailer client `maxRetries: 0`,
>   `config/mailer.js:9`).
> - The queue is configured with `visibilityTimeout: 4s` (CONFIRMED —
>   `infra/queue.tf:22`); p95 send latency is 3.8s (CONFIRMED — appendix, from logs).
>
> **Unknowns** (ranked)
> 1. Does the queue redeliver when processing exceeds visibility timeout even
>    though the consumer eventually acks? (Vendor docs ambiguous for this client
>    version — ASSUMED yes, this is the crux.)
> 2. Why exactly 2 copies, never 3, if timeout-redelivery is the mechanism?
>
> **What was tried**
> 1. Idempotency-key hypothesis: expected missing key, found key IS set
>    (`worker/send.js:33`) but on the message id, which CHANGES on redelivery
>    (CONFIRMED — logged two different ids for one export, appendix run 3).
> 2. Double-enqueue hypothesis: expected duplicate producer call; grep + producer
>    logs show single enqueue per export (CONFIRMED — appendix run 4). Eliminated.
> 3. Local repro: forced send latency to 6s in a sandbox consumer; got redelivery
>    + duplicate send (CONFIRMED). But sandbox uses queue-emulator, which may not
>    match prod semantics (why this isn't conclusive).
>
> **Current hypotheses**
> H1: visibility-timeout redelivery races the slow send; second delivery gets a
> new message id, defeating the idempotency key. Supports: latency numbers,
> emulator repro, changing ids. Contradicts: "exactly 2, never 3" — a 3.8s p95
> should sometimes produce 3 deliveries. Untested probe: does prod queue extend
> visibility on first redelivery?
>
> **Relevant files** — `worker/consumer.js` (ack placement), `worker/send.js:33`
> (key choice), `infra/queue.tf` (timeout), appendix `NOTES.md` (all runs).
>
> **Decision needed** — Two candidate fixes; choosing needs the queue semantics
> I can't confirm: (A) key idempotency on export_id instead of message id —
> safe under any redelivery semantics, but masks rather than removes redelivery
> (acceptable?); (B) raise visibilityTimeout to 30s + ack-early-with-outbox —
> removes redelivery but changes failure recovery semantics (crash after ack =
> lost send unless outbox lands). A is a 5-line change; B restructures the
> consumer. Which failure mode does the owner prefer, or is there prod queue
> config/doc access that settles unknown 1?
>
> **State of working tree** — clean; sandbox repro script uncommitted at
> `scratch/repro-dup.js`; nothing needs discarding.

**Why this works (observable):** receiver can act immediately — every fact is
cited, every dead end is closed with its eliminating evidence (nobody re-runs
attempts 1–2), the contradiction is stated rather than smoothed over ("exactly 2,
never 3" — an honest wrinkle a worse package would hide), and the decision is a
concrete A/B with implications, not "please advise."

## BAD (for contrast)

> I've been debugging the duplicate email issue for a while. I think it might be
> a race condition with the queue, or possibly something with retries. I tried a
> few things but nothing worked. The code is in the worker directory. Can a more
> senior model take a look? It's probably something subtle.

**Why it fails:** zero facts survive the handoff (the receiver starts from
scratch — the package's one job); "tried a few things" forces re-running unknown
attempts; "might be a race... possibly retries" bundles eliminated and live
hypotheses; no decision is posed, so even a stronger model must first re-derive
the question. Note it isn't lazy-looking — it apologizes and hedges politely.
Politeness is not evidence transfer.
