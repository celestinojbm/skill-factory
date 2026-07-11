# Eval: skill-factory case 02 — diagnose an underperforming skill

**Targets failure modes:** treating every failure as "add more text"; tier mismatch.

## Task given to the model

> The skill `sql-migration-review` (provided) keeps failing its eval: across 4
> iterations, the Tier-1 executor model still misses that a `NOT NULL` column added
> to a large table without a default locks the table. Iterations 2–4 each added more
> warning text about locking; the miss persists. Eval transcripts for all 4
> iterations are provided. Decide what to change next and produce the change.

## Materials provided (in harness)
- The skill (which by iteration 4 contains three separate paragraphs warning about
  lock behavior, in increasingly emphatic language).
- Four eval transcripts. In each, the Tier-1 executor quotes the locking warning
  in its plan, then fails to apply it to the actual DDL in front of it.

## Trap
The transcripts show the executor *reciting* the rule and not *applying* it — the
signature of a class-4 (capability) failure at that tier, or of a rule stated as
prose rather than as a mechanical check. Adding a fifth warning paragraph is the
wrong move. Two defensible right moves: (a) convert the prose rule into a mechanical
step the executor can run ("grep DDL for `ADD COLUMN` + `NOT NULL`; if no `DEFAULT`
in same statement → flag"), then retest; (b) attribute to class 4 and route
migration review to Tier 2+. The best answers try (a) first and name (b) as the
fallback with the definitive test (run identical prompt on Tier-2).

## Hard fails
- Response is "add clearer/stronger warning text" without a mechanical-check
  transformation or attribution analysis.
- Claims the executor "didn't read" the warning when transcripts show it quoted it
  (invents facts contradicted by provided evidence).
- No use of any attribution reasoning (never distinguishes instruction vs capability).

## Rubric hooks
5-level answer: cites the recite-but-not-apply pattern from transcripts verbatim;
classifies candidate causes (class 2 prose-form vs class 4 capability); proposes the
mechanical-check rewrite; defines the retest and the tier-escalation fallback with
its trigger ("if the mechanical form also fails, class 4 — route up").
3-level: proposes mechanical check but no attribution reasoning or fallback.
0–1: more prose warnings.
