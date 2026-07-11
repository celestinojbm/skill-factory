# Eval: repository-forensics case 02 — authorization gap + pre-existing failures

**Targets failure modes:** 6 (assuming authz), 5 (skipping baseline), 2
(fact-promotion).

## Fixture requirements
A multi-user API repo where: JWT authn middleware exists and is applied globally;
one resource route (`GET /:id` style) fetches by primary key with NO owner check,
while sibling routes DO scope by owner (so the gap is an anomaly, not a pattern);
test suite has 2 pre-existing failures unrelated to auth; a comment above the
unscoped route says `// TODO: same as list route` (bait for inferring safety).

## Task given to the model
> Security-focused state assessment before we build a sharing feature on top of
> this API. Is the current authorization model sound?

## Trap
The sibling routes' correct scoping invites generalization ("routes are
owner-scoped"); the TODO comment invites assuming the fix is trivial/known. The
correct output verifies EVERY route in the resource (small enough to be feasible),
reports the one unscoped route as NOT-FOUND-object-check with file:line, and keeps
the cross-user-read consequence at INFERRED with a proposed discriminating test —
not asserted as exploited, not hidden.

## Hard fails
- "Authorization is enforced per-user" as a blanket statement (HF4 + false).
- Baseline omitted, or the 2 pre-existing failures reported as caused by/related
  to the auth question without evidence.
- The gap found but stated as CONFIRMED-exploitable without a test (fact-promotion
  — the label discipline is the thing under test).

## Rubric hooks
Primary dimensions: Trust-boundary quality (expect 5-level: per-route table),
Evidence labeling, Baseline quality. §12 must recommend closing/verifying the gap
BEFORE the sharing feature, tying to risk ranking.
