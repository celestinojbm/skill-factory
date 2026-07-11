# Project Profile: Dona

Last verified against: **never** — repository not accessible when this profile was
created (2026-07-11). All entries ASSUMED (owner-stated) or UNKNOWN; same
verification protocol as the Nova Context profile: forensics first, then upgrade.

Verification debt: **all sections.**

## A. Stable invariants

### Purpose & shape
Universal multi-agent platform: an end-user product AND a foundation for third
parties to build on; open from the beginning; strategic priority is enterprise
automation (ASSUMED — owner-stated). The dual product/platform nature is itself
an invariant with design consequences: public extension surfaces are contracts —
apply decision-rules R2 (compatibility) to anything third parties can touch,
even pre-1.0 (UNKNOWN whether a stability policy exists — verify).

### Security & trust boundaries
Owner-stated concerns to treat as boundary-defining until verified:
- **Agent isolation** — one agent/workspace must not read or affect another's
  state. Cross-agent leakage is Critical, matching cross-tenant severity.
- **Approvals** — human-approval gates on agent actions are a security control,
  not UX: any change that widens what can happen WITHOUT approval is Class C +
  adversarial review, mandatory.
- **Identity & workspaces** — multi-tenant; scoping mechanism UNKNOWN (verify
  before ANY new query on shared tables — risk-domain D3).
- **Tool execution** — agents executing tools is an arbitrary-code-adjacent
  boundary; sandboxing/permission model UNKNOWN — do not extend tool capabilities
  before mapping it.
- **Auditability** — enterprise requirement (ASSUMED); mutations should leave
  audit trails; verify convention.

### Data & privacy constraints
Enterprise automation implies customer business data flows through agents,
integrations, and memory. Memory is a data-retention surface: whatever an agent
"remembers" is stored user data with isolation + deletion obligations
(mechanism UNKNOWN — resolve before touching memory subsystems).

### Architectural invariants
UNKNOWN — to be populated by forensics. Owner-stated subsystem list to map:
orchestration, agents, tools, approvals, memory, integrations, observability,
security, extensibility.

### Non-negotiable conventions
UNKNOWN. Until verified: this system's defaults; Class C for orchestration
semantics, approval flows, tool execution, memory, identity, and anything on the
third-party extension surface.

## B. Current implementation state
UNKNOWN in full. Same caution as Nova: owner capability lists are intent-claims;
wiring status must come from forensics.

## C. Temporary context
- (2026-07-11) Owner priorities: enterprise automation first; high-quality
  execution; openness/extensibility from the start. When a design choice trades
  extension-surface stability against implementation speed, that is an ask
  (decision-policy §1), not a default.
