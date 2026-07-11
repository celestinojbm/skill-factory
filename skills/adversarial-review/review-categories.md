# Adversarial Review — Attack Categories

Selected per the surface map (SKILL.md step 3). Each entry: what to attack and the
concrete probes that find it. Probes are starting points, not an exhaustive list.

## F. Functional correctness
Construct inputs where the new code's behavior diverges from spec: boundary values
(empty, one, max, unicode, zero, negative, duplicate), the state BEFORE the code's
assumptions are established, every early-return/exception path. Trace one realistic
happy path and two unhappy paths with pencil-and-paper concrete values through the
actual diff — not through your memory of it.

## R. Requirements mismatch
Diff vs stated intent: features silently narrowed ("cancel" implemented only for
one state), interpreted scope never surfaced, acceptance criteria items with no
corresponding code. Also the reverse: behavior added that nobody asked for (scope
drift — where did it come from?).

## U. Unhandled states
Enumerate the state machine touched (explicit or implicit). For each state ×
new-operation pair: what happens? Attack the transitions the implementer didn't
mention: repeated events, out-of-order events, operations on terminal states,
null/absent-row cases, the state that only exists mid-migration.

## S. Security (input & boundary)
Untrusted input reaching interpreters (SQL/shell/HTML/path/regex), uploads
(type/size/content), SSRF-able URLs, secrets in logs/errors/fixtures, weakened
validation ("fixed" by loosening), new endpoints missing the middleware chain
their siblings have (diff the route registrations).

## A. Authentication & authorization
Deny-path attacks: no credential, expired, wrong audience. Object-level: same
authenticated user, someone ELSE's resource id — trace the query: where is the
ownership predicate? Privilege: can a lower role reach this via a different route?
Authn present + authz absent is the assumed-until-disproven defect on any new
resource route.

## I. Data isolation
For every new/changed query on shared tables: is the tenant/user scope in the
query itself (or enforced by RLS/default scope — verify the mechanism exists for
THIS model)? Attack the aggregate/report/search paths especially — they're where
scoping predicates get dropped. Check caches and background jobs: keyed by tenant?

## C. Concurrency
Find check-then-act on shared state in the diff. Two replicas, same request twice,
simultaneously: what interleaving corrupts? In-process locks with multi-replica
deploys; transactions that read-then-write without appropriate isolation/locking;
shared mutable module state in async handlers.

## P. Idempotency & retries
Deliver the triggering event/request twice (actually, if runnable). Partial-failure
replay: operation succeeded downstream but response lost → retry → double effect?
New retry logic on non-idempotent operations; unbounded retries; retry on
non-retryable errors (4xx).

## X. Failure recovery
Kill it mid-operation: crash between the two writes — what's the state on restart?
Half-completed multi-step operations without transaction/saga/cleanup; timeouts
treated as failure for external WRITES (may have succeeded); error paths that skip
resource release/acks.

## B. Backward compatibility
Consumers of every changed interface (in-repo grep + out-of-repo reasoning);
staggered-deploy window: old code + new data, new code + old data — both
directions; persisted/queued payloads written before the change, read after;
API/status-code/error-shape changes clients may match on.

## M. Migration safety
Rollback path exists and is stated; lock behavior vs table size; NOT NULL/default
interactions; data-destroying steps bundled with feature steps (must be separate);
backfill idempotent and resumable; expand-contract ordering vs deploy order.

## O. Observability
Would this change's failure be VISIBLE in production? New failure paths that log
nothing; errors swallowed into generic 500s; new external call with no
timeout/latency visibility; success metrics that keep reporting success when the
new path fails.

## Pf. Performance (only when surface suggests)
New query in a loop (N+1); missing index for the new predicate (check the plan on
realistic volume); unbounded result sets/pagination absent; payload growth on hot
paths; new synchronous external call on a request path.

## T. Tests that lie (never skippable)
Apply verification-policy §4: mock-testing, assert-too-little, implementation-
mirroring, can't-fail tests. Would the suite catch the negation of the diff's core
logic? Missing negative tests for every new deny/error path. Assertions weakened
in this very diff (git diff of test files — rule R7 in
`skills/autonomous-implementation/decision-rules.md`). Coverage of the CHANGE,
not the file.

## H. Hidden assumptions
List what the code assumes but doesn't check: env vars set, config present,
non-empty tables, clock monotonicity, single writer, list ordering, timezone.
For each: what happens when it's false, and is that acceptable-and-documented or
a landmine?

## D. Architectural drift
Change fights the repo's structure: new parallel mechanism beside existing one
(rule R1 in `skills/autonomous-implementation/decision-rules.md`), layering violations (handler reaching into another module's tables),
convention breaks that will be copied. Drift findings are usually Medium/Low —
severity honesty applies; don't inflate style into risk.
