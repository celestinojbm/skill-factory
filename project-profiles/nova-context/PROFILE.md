# Project Profile: Nova Context

Last verified against: **never** — the repository was not accessible when this
profile was created (2026-07-11). Every entry below derives from the project
owner's mission brief and is labeled ASSUMED (owner-stated) or UNKNOWN. The first
agent with repo access must run `skills/repository-forensics/SKILL.md` (full mode)
and upgrade/correct this profile before treating any of it as CONFIRMED.

Verification debt: **all sections.**

## A. Stable invariants

### Purpose & shape
Context-capture and understanding platform: browser-extension capture feeding an
API with timeline views (ASSUMED — owner-stated). Security- and
architecture-sensitive; privacy is a product promise, not a feature (ASSUMED —
owner-stated emphasis).

### Security & trust boundaries
- Has authentication; mechanism UNKNOWN.
- Captured content is user-private by default; privacy controls and visual
  redaction exist (ASSUMED — owner-stated). Redaction correctness is a security
  boundary: treat any redaction/OCR/media change as risk-domain D8.
- Encrypted media pipeline exists (ASSUMED — owner-stated). Note for forensics:
  verify the encryption is live end-to-end, not present-but-unwired — this exact
  claim-shape is the classic doc/code contradiction.
- Audit logging exists (ASSUMED — owner-stated); treat audit-log completeness as
  an invariant: changes that add data mutations must add audit entries unless the
  repo's convention says otherwise (UNKNOWN — verify convention).

### Data & privacy constraints
Handles captured browsing content — among the most sensitive data classes an
agent will touch (screens may contain third-party PII, credentials, private
communications). Consequences, binding regardless of what forensics finds:
- Never copy captured-content fixtures into logs, tests, evals, or handoffs.
- Cross-user isolation failures are Critical severity, always.
- Deletion/retention obligations UNKNOWN — before implementing any
  deletion-adjacent feature, resolve this (do not assume soft-delete is fine).

### Architectural invariants
UNKNOWN — to be populated by forensics. Owner-stated subsystem list to map:
browser extension capture, API, timeline, authentication, Notion integration,
privacy controls, visual redaction, encrypted media pipeline, OCR, audit
logging, object storage.

### Non-negotiable conventions
UNKNOWN. Until verified: apply this system's defaults (kernel + risk-domains),
Class C treatment for anything touching capture ingestion, redaction, encryption,
auth, or storage of media.

## B. Current implementation state
UNKNOWN in full. Do not infer subsystem maturity from the owner's capability
list — "current capabilities include X" is a claim about intent-to-have, not
about wiring (see repository-forensics core rule 3).

## C. Temporary context
- (2026-07-11) Owner priority: careful repo understanding, incremental
  implementation, privacy guarantees, testing, adversarial verification — i.e.
  default to forensics-before-implementation and reviewer-pairing on Class C.
