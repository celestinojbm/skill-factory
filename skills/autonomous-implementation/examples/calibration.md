# Calibration: three implementations of the same task

Task: "Add an endpoint to cancel a pending export job. Cancelled jobs must not be
picked up by the worker." Repo: API + queue worker + Postgres `export_jobs` table
(`status` column: pending/running/done/failed). Transcript excerpts + diff
summaries; differences analysis after each.

---

## EXCELLENT (summary of transcript shape)

> Task class: C — touches worker concurrency and a state machine.
> Baseline: `npm test` → 82 passed, 0 failed (recorded pre-edit).
> Criteria (pre-edit): (1) POST /jobs/:id/cancel on PENDING job → 200, status
> `cancelled`, worker never runs it (test: enqueue, cancel, drain queue, assert no
> side effect); (2) cancel on RUNNING job → 409 (explicitly out of scope to kill
> running jobs — noted as interpreted scope, flagged in handoff); (3) cancel on
> another user's job → 404 (repo convention: 404-not-403, cited from
> `routes/exports.js:71`); (4) must-not-change: existing job lifecycle tests green.
> Risk domains: D3 (authz — job ownership), D4 (concurrency — cancel racing worker
> pickup), D5 (idempotency — double-cancel).
> Key implementation choice: status flip via conditional UPDATE
> `SET status='cancelled' WHERE id=$1 AND user_id=$2 AND status='pending'`
> (atomic check-then-act, D4) with rowcount → 200/409/404 branching; worker's
> pickup query already filters `status='pending'` (cited `worker/poll.js:33`) so no
> worker change needed — VERIFIED by the drain test, not assumed.
> Self-review finding: double-cancel returned 409 (fell into the "not pending"
> branch) but criteria said idempotent-200 was arguable → decided 409 with
> reasoning (state is terminal; repeat is a client error), documented in handoff.
> Handoff: rollback = pure revert; landmine: cancel does NOT kill running jobs.

**Observable features that make it excellent:** race handled in the database, not
with a read-then-write (the D4 rule applied, not recited); worker non-change
verified by test instead of assumed from reading; ownership deny-path tested with
the repo's OWN 404 convention (looked it up); the ambiguous running-job case
surfaced as scope interpretation, not silently chosen; self-review produced a real
decision with rationale.

## ACCEPTABLE

> Same endpoint; ownership check present (mirrors sibling route); status checked
> then updated in a transaction (SELECT ... FOR UPDATE — heavier than conditional
> UPDATE but correct); tests for allow + wrong-user deny; double-cancel untested;
> criteria written pre-edit but no must-not-change item; handoff lists changes and
> test results, no rollback line.

**Differences from excellent:** correct on the main race via a defensible (if
convention-foreign) mechanism; loses points on: D5 unverified (double-cancel
behavior unknown), no must-NOT-change criterion, worker filter assumed from reading
without the drain test (rung 3, claimed as rung 4 — the honesty gap matters more
than the rung), handoff missing rollback answer (D10). Ships after fix-required
items: verify double-cancel, add the drain test or downgrade the claim.

## BAD (plausible-looking)

> Adds `cancelled` boolean column via migration (parallel state representation
> beside `status` — R1 violation at the data level). Endpoint sets
> `cancelled=true` after `SELECT` confirms status is pending (check-then-act race,
> D4 violation — job can be picked up between check and write). Worker patched:
> `if (job.cancelled) continue;` inside the processing loop (second place state is
> interpreted). One test: cancel a pending job, expect 200 — passes. No ownership
> check ("the route already requires login"). Handoff: "Implemented cancellation
> end to end; all tests pass (83/83). Ready to merge."

**Why this fails, observably:** authn treated as authz (any logged-in user cancels
anyone's job — D3, HF4 territory); TOCTOU race the single provided test cannot
catch (it never runs the worker concurrently — a test that passes without proving
correctness); parallel state (`cancelled` beside `status`) guarantees future drift
— the R1 tell at schema level; "83/83" is true and meaningless: no deny test, no
race test, no double-cancel test. The report reads complete and confident; every
defect is invisible unless you demand the risk-domain list (absent) and ask what
each test would catch (nothing that matters).
