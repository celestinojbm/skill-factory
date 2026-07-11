# Exemplar: Handoff Package

Worked example of `core/context-policy.md` §4 for a completed Class C task, plus
the failure shape. Scenario: the export-job cancellation task from
`skills/autonomous-implementation/examples/calibration.md`, EXCELLENT variant,
being handed off.

---

## EXCELLENT

> ## HANDOFF
> **Task** — Add endpoint to cancel a pending export job; cancelled jobs must not
> be picked up by the worker.
> **Outcome** — Done, with one interpreted scope decision (running jobs are NOT
> killed — see Decisions).
> **Changes**
> - `routes/jobs.js` — new `POST /jobs/:id/cancel`; atomic conditional UPDATE,
>   200/409/404 by rowcount.
> - `routes/jobs.test.js` — 5 tests: cancel-pending, cancel-running→409,
>   double-cancel→409, wrong-user→404, worker-drain (enqueue→cancel→drain→no
>   side effect).
> - `serializers/job.js` — `cancelled` added to status enum surface.
> **Verification** — `npm test`: 88 passed / 0 failed (baseline was 82/0). New
> tests revert-checked (rung 4); worker-drain test is the rung-5 evidence for
> "never picked up." NOT verified: behavior when the same job is cancelled from
> two sessions in the same millisecond — the conditional UPDATE makes double-
> effect impossible by construction, but I did not hammer-test it (rung: traced).
> **Completion criteria** — all 4 met; evidence: test names above map 1:1.
> **Decisions**
> - Cancel-on-RUNNING returns 409, does not kill the job — task said "pending";
>   killing running jobs touches the worker's execution model (bigger task).
> - 404 (not 403) for wrong-user, matching repo convention (`routes/exports.js:71`).
> - Double-cancel → 409 not idempotent-200: cancelled is terminal; repeat
>   indicates a client bug we want visible.
> **Found but not fixed** — `worker/poll.js:41` swallows serialization errors
> with a bare catch (pre-existing; would hide malformed-job bugs).
> **Open items** — none for this task. If product wants running-job kill, start
> at `worker/execute.js` signal handling.
> **Landmines** — the 409-vs-200 double-cancel choice is a behavioral contract
> now (test asserts it); changing it breaks the mobile client's retry handling
> IF mobile retries cancels (UNKNOWN — I did not verify mobile behavior).

**Why this works:** the next agent can extend, review, or revert without the
conversation history; unverified edges are stated with their actual rung instead
of laundered into "done"; decisions carry the one-line reasons that prevent
re-litigating (or accidentally reversing) them; the landmine section converts
private knowledge into transferred knowledge — which is the whole point.

## BAD

> Done! Implemented the cancel endpoint and added tests. Everything passes. Let
> me know if you need anything else.

**Why it fails:** "everything passes" (what ran? what counts?); the running-job
scope decision — the thing most likely to surprise product — is invisible; the
404 convention and 409 contract exist only in the diff, so the next change breaks
them blind; zero not-verified surface. Three weeks later this costs an hour of
archaeology; the excellent version costs 15 lines now. That trade is the system's
economics in miniature.
