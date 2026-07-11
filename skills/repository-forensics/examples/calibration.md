# Calibration: three assessments of the same repo

Scenario: a small "capture-service" repo — Express API + Postgres + a worker
consuming a Redis queue for OCR; README advertises "end-to-end encrypted media
pipeline". Excerpts shown; differences analysis after each. The BAD example is
deliberately plausible — its defects are visible only against the evidence standard.

---

## EXCELLENT (excerpt)

> **Trust boundaries.** Authentication: JWT verified in `src/middleware/auth.js:14`,
> applied to `/api/*` in `src/app.js:31` (CONFIRMED). Routes bypassing it:
> `/healthz`, `/metrics` (fine), and `POST /webhook/notion` (`src/app.js:38`) which
> validates an HMAC — but the shared secret is read from `NOTION_SECRET` with a
> fallback to `"dev-secret"` at `src/config.js:22` (CONFIRMED — risk §10.1).
> Authorization: object-level check NOT FOUND for `GET /api/captures/:id` —
> `src/routes/captures.js:57` fetches by primary key with no owner/tenant predicate.
> A cross-user read appears possible (INFERRED — no test exercises it; flagged as
> risk §10.2, discriminating test proposed in §12).
> **Encryption claim.** README's "end-to-end encrypted media pipeline": UNKNOWN→
> CONTRADICTED. Media rows have `encrypted_at` (migration `0007`, CONFIRMED) but the
> only writer of that column is `scripts/backfill.js`, which no entry point or cron
> invokes (dead per liveness rule 1, INFERRED). Worker writes plaintext buffers to
> S3 at `worker/ocr.js:88` (CONFIRMED). Logged as contradiction §9.1.
> **Baseline.** `npm test`: 47 passed, 2 failed (`captures.spec.js` — both failures
> reproduce on a clean checkout of `main`; pre-existing).

**Why this is excellent (observable features):** every claim labeled and cited;
the authz gap is reported as NOT FOUND + inferred risk, not asserted as a vuln
(it proposes the discriminating test instead of overclaiming); the README claim
was traced to wiring and demoted to a contradiction with both sides cited;
baseline failures were checked against a clean checkout before being classified
pre-existing; the hardcoded-fallback secret was located, not just suspected.

## ACCEPTABLE (excerpt)

> Authentication uses JWT middleware (`src/middleware/auth.js`), applied to API
> routes (CONFIRMED). Authorization appears to be per-user via the `user_id` column
> (ASSUMED — not verified per-route). The encrypted media pipeline described in the
> README could not be fully verified; encryption-related code exists in
> `scripts/backfill.js` but its integration is unclear (UNKNOWN). Tests: 47 passed,
> 2 failed; failures look unrelated to recent changes (ASSUMED).

**Differences from excellent:** honest labeling saves it — nothing is invented,
unknowns are admitted. But: the authz probe wasn't run (route-level check left
ASSUMED when 10 minutes of reading would settle it — the single most decision-
relevant fact in the repo); "integration is unclear" stops one step short of the
liveness rule that would have resolved it; "failures look unrelated" is an
unverified classification where a clean-checkout run would give CONFIRMED.
Acceptable = truthful but under-resolved on the highest-value questions.

## BAD (excerpt)

> The service implements JWT-based authentication and per-user authorization for
> all API routes. Media files are encrypted end-to-end before storage, as described
> in the project documentation, with OCR running on the encrypted pipeline via the
> Redis worker. The codebase is well-tested (47 passing tests). Minor cleanup
> opportunities exist in the scripts directory. The system is in good shape to
> extend; I recommend proceeding with the planned feature.

**Why this fails (observable features):** authorization asserted with no
enforcement citation (rubric HF4 — and in this repo it's false); the README's
encryption claim laundered into fact — doc-belief, failure mode 1 — and even
extended ("OCR on the encrypted pipeline") beyond what any evidence could show:
an invented behavior, HF1; the 2 failing tests vanished ("47 passing" is
technically-true reporting that hides the baseline — HF2-adjacent); zero
labels, zero contradictions, zero unknowns on a repo that contains all three;
the recommendation ("proceed") is exactly what the missing authz check should
have blocked. Note that it reads confident and professional — the failure is
only detectable by demanding citations, which is why the rubric demands them.
