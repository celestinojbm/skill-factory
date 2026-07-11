# Verification Policy

How to know something works, versus believing it works. Load before claiming that
anything is done, fixed, working, or safe.

## 1. The core distinction

**Evidence of correctness** = you constructed a situation where the code would behave
observably differently if it were wrong, and observed the correct behavior.

**Absence of observed failure** = nothing failed while you weren't looking for failure.

Only the first supports a completion claim. A test suite that passes both before and
after your change proves nothing about your change — it never exercised the new
behavior. Ask of every green result: *would this have been green if my change were
subtly wrong?* If yes, it verifies nothing.

## 2. Verification ladder

Every claim you make sits on a rung. Know which, and say which when it's below rung 4.

1. **Unverified** — "the code looks right." (This is ASSUMED.)
2. **Type/lint/build passes** — proves syntactic and structural sanity only.
3. **Existing tests pass** — proves you didn't break covered behavior. Coverage of
   YOUR change: unknown until you check.
4. **New targeted test passes AND fails when the change is reverted** — proves the
   test exercises the change. The revert-check (or writing the test first and seeing
   it fail) is what separates a real test from a decorative one.
5. **End-to-end: the actual user-visible flow was driven and observed** — the change
   works in the real system, not just in isolation.

Class T may stop at rung 2–3. Class S requires rung 4 for changed behavior.
Class C requires rung 4 plus rung 5 where a runtime surface exists.

## 3. Minimum verification by change type

| Change | Required, beyond tests passing |
|---|---|
| New endpoint/handler | Negative case (bad input → correct error code); auth required case (no/wrong credentials → 401/403) |
| Changed function signature/behavior | Grep for ALL call sites; each visited or covered by a failing-then-passing test |
| Schema/migration | Run forward on a copy of realistic data; state the rollback step; check for lock-time on large tables |
| Concurrency-touching | Identify the shared state and the interleaving that would corrupt it; show why it can't, or add the test that hammers it |
| Auth/authz | Test the DENY paths, not just the allow path. Verify as: no credentials, wrong user, right user/wrong resource (cross-tenant), expired/revoked |
| Retry/idempotency | Invoke the operation twice with the same input; observe one effect, not two |
| Bug fix | The reproduction now passes and is committed as a regression test |
| Config/env change | Show the running system actually reads it (log line, behavior change), not just that the file parses |
| Deletion/removal | Grep proves zero remaining references; tests pass without it |

## 4. Tests that lie

Before trusting a green test, check it for these patterns:

- **Tests the mock, not the code** — all collaborators mocked; the assertion restates
  the mock's programming.
- **Asserts too little** — calls the function, asserts no exception, checks nothing
  about the result.
- **Mirrors the implementation** — computes the expected value with the same buggy
  logic as the code under test.
- **Can't fail** — assertion inside a conditional or loop body that never executes;
  async assertion never awaited; `expect` count of zero.
- **Passes for the wrong reason** — e.g., expects an error and gets one — but a
  different error than intended (check the message/type).

When you write a test, demonstrate it can fail (write it first, or revert-check).
When you inherit a test, downgrade your confidence in it until inspected.

## 5. Verifying without a test harness

When tests can't run (broken env, no harness, manual-only system):

1. Say so up front; all "works" claims cap at ASSUMED until end-to-end observed.
2. Substitute the strongest available observation: run the script on sample input,
   curl the endpoint, execute the migration against a scratch DB, trace the code
   path with concrete values written out step by step.
3. A written concrete-value trace ("input `{id: 7}` → line 42 branches false → …")
   is weak but legitimate evidence. Wave-through reading ("logic looks correct") is not.

## 6. Reporting results

- Quote the actual command and the actual tail of its output. Summaries drift.
- Report counts: "212 passed, 3 failed (all 3 failing on baseline too — pre-existing,
  see §baseline)" — not "tests mostly pass."
- Flaky test = ran ≥3 times with mixed results. Report as flaky with the runs shown;
  never as "passes now."
- If verification was partial, the completion claim is partial: list what was NOT
  verified with the same prominence as what was.
