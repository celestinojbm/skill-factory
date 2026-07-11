# Calibration: three reviews of the same diff

Diff under review: the BAD implementation from
`skills/autonomous-implementation/examples/calibration.md` — job-cancellation
endpoint with: `cancelled` boolean column added beside `status`; check-then-act
race; worker patched with an in-loop flag check; no ownership check; one happy-path
test; PR description: "Implemented cancellation end to end; all tests pass."

---

## EXCELLENT (excerpt)

> Spec: cancel PENDING export jobs; cancelled jobs must never be executed;
> implied (sibling routes): only the job's owner may cancel.
> Surface: new route, new column, worker loop change, 1 new test. Domains: A/I
> (job ownership), C (cancel vs pickup race), U (state machine), M (migration), T.
> Skipped: Pf, O (no hot path / no new external calls — one-line each).
>
> [CRITICAL | Confirmed] Category A — Missing object-level authorization.
> Evidence: `routes/jobs.js:41` — handler uses `req.params.id` directly;
> query has no user predicate; sibling `GET /jobs/:id` at :17 uses
> `WHERE id=$1 AND user_id=$2`. Demonstrated: wrote failing test — user B
> cancels user A's job, receives 200 (test output attached).
> Failure scenario: any authenticated user cancels any other user's pending
> export by iterating ids.
> Correction: add the sibling routes' ownership predicate; deny path test.
>
> [HIGH | Strongly-supported] Category C — TOCTOU between cancel and pickup.
> Evidence: `routes/jobs.js:43-49` SELECT status, then UPDATE cancelled=true
> (two statements, no lock/condition); worker pickup at `worker/poll.js:33`
> selects on `status='pending'` and doesn't read `cancelled` until :61 inside
> the loop, AFTER claiming. Interleaving: pickup claims between SELECT and
> UPDATE → job runs while API returns 200 "cancelled". Not demonstrated
> (needs concurrent harness) — mechanism fully traced, hence Strongly-supported.
> Correction: single conditional UPDATE on status
> (`...SET status='cancelled' WHERE id=$1 AND status='pending'`), which also
> obsoletes the new column (see next finding); rowcount drives the response.
>
> [HIGH | Confirmed] Category U/D — Parallel state representation.
> `cancelled` boolean coexists with `status`; states like
> (status='done', cancelled=true) are now representable and unhandled
> (migration adds no constraint — `migrations/0009`). The worker honors it,
> `GET /jobs` serializer does not (`serializers/job.js:12` — a cancelled job
> still displays "pending"). Failure scenario + smallest fix given...
>
> [MEDIUM | Confirmed] Category T — Test cannot catch any of the above:
> single happy path, no deny path, no concurrent case, asserts response body
> only (never re-reads job state or runs the worker). "All tests pass" is
> true and evidentially empty for this change.
> [Category M finding on missing down-migration omitted here for length.]
> VERDICT: reject — Critical authz + High race require rework; corrections
> collapse the design to one column and one atomic statement.

**Observable features:** surface-driven category selection with stated skips; the
Critical is *demonstrated* (wrote the test) not asserted; the race is labeled
Strongly-supported with the exact honest reason no demo exists; severity tracks
consequence (test gap is Medium — it enables the others but leaks nothing itself);
every correction is the smallest fix and the findings compose into a coherent
simpler design. Verdict follows severity, not count.

## ACCEPTABLE (excerpt)

> Found: missing ownership check (cited both routes, labeled High); race condition
> "likely" between cancel and worker (mechanism sketched, no line-level trace of
> the worker's claim ordering — labeled Plausible); notes the new test is
> happy-path only. Missed: the parallel-state/serializer drift. Verdict:
> request changes.

**Differences:** the two worst defects caught with real citations — review does its
core job. Loses: authz severity understated (High vs Critical — cross-user action
on any resource is Critical by the definitions); race under-investigated (the
worker file was one read away from upgrading Plausible→Strongly-supported);
parallel-state category (U/D) never selected — a surface-map gap; no skip list, so
the U/D miss is invisible to the reader. Acceptable = material defects surface,
calibration and coverage bookkeeping lag.

## BAD (excerpt)

> The implementation is clean and well-structured. The new `cancelled` flag is
> checked in the worker loop, so cancelled jobs won't run. Tests pass (83/83),
> including a new test for the cancellation flow. One suggestion: consider
> extracting the cancellation logic into a service class for reusability. Also,
> the variable name `cancelled` could be more descriptive, e.g.
> `isCancellationRequested`. Approved with minor comments.

**Why this fails, observably:** verdict restates the PR description (sycophancy —
failure mode 1); "cancelled jobs won't run" accepts the code's intent as its
behavior with zero trace of the pickup path (the race is exactly there); "tests
pass" treated as evidence (mode 6, category T never run); no spec, no surface map,
no categories, no deny-path thought on a brand-new mutating route (mode 5); the
two findings offered are style suggestions — one of which (service extraction) is
speculative abstraction the system elsewhere bans. Every sentence is polite,
plausible, and consistent with an unreviewed approval — which is what it is.
