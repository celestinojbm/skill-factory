# Repository State Assessment — Output Template

Every material claim in sections 3–11 carries CONFIRMED/INFERRED/ASSUMED/UNKNOWN.
CONFIRMED requires a citation (file:line or command). Keep section 1 under 15 lines;
it is what a decision-maker reads.

```markdown
# State Assessment: <repo> (<commit sha>, <date>)
Purpose of this assessment: <the task/question that motivated it>
Mode: full | scoped(<subsystem>)   Budget used: <n tool calls / time>

## 1. Executive state assessment
<What this system is, what demonstrably works, the 2–3 most important risks or
gaps, and whether the motivating task is safe to start. Plain sentences,
confidence-labeled.>

## 2. Repository map
<Top-level structure annotated: what each significant dir is, which parts are
live/legacy/dead per liveness rules. Note monorepo package graph if applicable.>

## 3. Runtime architecture
<Components; per component: how it starts (entry point citation), how components
communicate (edge citations). State what was NOT traced.>

## 4. Important data flows
<Per core data type: ingress → validation → storage → egress narrative with
citations; gaps marked at the exact hop.>

## 5. Trust boundaries
<Authn enforcement point(s); authz enforcement point(s) incl. object-level checks;
tenant/user isolation mechanism; secrets handling; internet exposure.
"NOT FOUND" entries are findings and belong here, prominently.>

## 6. Current baseline
<Verbatim: build result, test result (counts + failing names), lint. Or: why no
baseline could be established. Pre-existing failures listed.>

## 7. Confirmed capabilities
<Features with a verified live wiring path (entry→execution→test/run evidence).>

## 8. Incomplete / dark capabilities
<Present-but-unwired, flag-gated-off, half-built. Evidence per item.>

## 9. Contradictions
<Doc↔code, config↔code, test↔code, schema↔model. Each: both sides cited.>

## 10. Risks
<Ranked. Each: what could go wrong, likelihood evidence, blast radius.>

## 11. Unknowns
<Ranked by how much they matter to the purpose. Each: what would resolve it.>

## 12. Recommended next action
<One specific action (files/commands), why it is safest-useful (ties to §10/§11),
and what to verify before/after.>

## 13. Evidence appendix
<Commands run with result digests; files read; anything a reader needs to
spot-check sections above without redoing the work.>
```
