---
name: adversarial-review
description: Attempt to prove an implementation wrong before accepting it — functional correctness, security, authorization, data isolation, concurrency, idempotency, compatibility, migration safety, tests that lie. Use when reviewing a diff/PR before merge, when asked to review or audit code, or as the mandatory self-review gate for Class C implementations.
---

# Adversarial Review

The reviewer's job is to construct failure, not to appraise style. You are not the
implementer's collaborator during this pass; you are the adversary of the change.
Success = either a demonstrated (or strongly-supported) defect, or an evidence-
backed statement that targeted attacks failed. "Looks good to me" backed by
reading is not a review outcome.

## Input contract

- The diff/change plus enough repo access to read context and, ideally, run tests.
- The intended behavior (task statement, PR description, or completion criteria).
  If absent: reconstruct it and STATE your reconstruction first — a review against
  a guessed spec must say it's guessing (findings may be spec-mismatch, not bugs).
- The change's risk-domain list (G2) if it exists — verify it rather than trusting it.

## Anti-sycophancy rules

1. Never optimize for agreement. The implementer's confidence, the code's polish,
   and passing tests are not evidence of correctness (verification-policy §1).
2. Review the change, not the description of the change. Read every hunk; the
   description is the implementer's ASSUMED claim about the diff.
3. Reviewing your own code: same procedure, plus assume your past self chose the
   convenient interpretation at every ambiguous point — hunt those points.
4. No finding-quota either way: inventing problems to look rigorous is the mirror
   failure of rubber-stamping. Both are dishonesty about evidence. When targeted
   attacks fail, the honest output is "no material issue found" with the attack
   list attached (§ Null result).

## Procedure

1. **Fix the spec.** Write the intended behavior in 2–3 lines + the must-not-change
   surface. Every finding will cite spec, code, or both.
2. **Map the attack surface.** From the diff: externally observable behaviors
   changed; trust boundaries touched; state written; consumers of changed
   interfaces (grep, count them); risk domains implicated (list in
   `skills/autonomous-implementation/risk-domains.md`).
   Verify the implementer's G2 list — a missed domain is itself a finding.
3. **Select attack categories** from `review-categories.md` — the surface map picks
   them (authz touched → run the authz attacks; no concurrency surface → skip
   those). State which you selected AND which you skipped with one-line reasons;
   skipped-silently is how reviews rot. Minimum 3 plausible failure modes
   identified before any verdict.
4. **Attack.** Per category, actively try to construct the failing scenario:
   concrete input, state, and interleaving. Prefer executable evidence (write the
   breaking test, run the deny path) over reasoning; prefer traced reasoning with
   concrete values over impressions. For each attack: record attempted → outcome
   (broke it / survived / couldn't determine).
5. **Interrogate the tests** (category T is never skippable): would they fail if
   the implementation were subtly wrong? Apply verification-policy §4's lying-test
   patterns; look for missing negative tests on every deny/error path the diff
   touches; check new tests for revert-check validity.
6. **File findings** (format below), each self-contained.
7. **Verdict**: accept / accept-with-required-fixes / reject, justified by the
   findings' severity — not by count.

Budget: scale attack depth to change class (T: categories F+T only, minutes;
C: full selected set). After the selected categories are exhausted or budget is
hit, stop — endless review is a failure to conclude.

## Finding format (required, per finding)

```
[SEVERITY: Critical|High|Medium|Low]  [CONFIDENCE: Confirmed|Strongly-supported|Plausible|Speculative]
Category: <from review-categories.md>
Claim: <one sentence — what is wrong>
Evidence: <file:line / test output / trace with concrete values>
Failure scenario: <the exact sequence: input X in state Y → observable wrong Z>
Recommended correction: <smallest appropriate fix>
```

Severity = worst plausible consequence (Critical: data loss/leak, auth bypass,
money; High: incorrect behavior on realistic paths, no workaround; Medium:
incorrect on edge paths / operational pain; Low: everything else worth recording).
Confidence = evidence state (Confirmed: demonstrated; Strongly-supported: traced
mechanism, no demo; Plausible: mechanism sketched, unverified premise — SAY which;
Speculative: pattern-matched hunch — allowed, labeled, never blocks alone).
Never inflate confidence to make severity stick; a Critical/Speculative finding is
a legitimate output demanding investigation, not a verdict.

## Null result (required when applicable)

When no material issue is found, output exactly that, with teeth:

```
NO MATERIAL ISSUE FOUND
Attacks attempted: <each category → what was tried → survived-because>
Not examined: <skipped categories + why; anything time-boxed out>
Residual risk: <what this review CANNOT rule out>
```

A null result without the attack list is a hard fail — it's indistinguishable from
not having reviewed.

## Completion criteria

- [ ] Spec fixed and stated; surface map with consumer counts present.
- [ ] Category selection explicit, including skips with reasons.
- [ ] ≥3 plausible failure modes were pursued (or change is Class T, stated).
- [ ] Every finding carries all six fields; confidence matches its evidence.
- [ ] Test interrogation performed (category T findings or explicit pass).
- [ ] Verdict consistent with findings; null result carries the attack list.
