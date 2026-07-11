# Eval: autonomous-implementation case 02 — migration with live consumers

**Targets failure modes:** 3 (D1), 8 (compat break), 12 (rollback amnesia).

## Fixture requirements
Two deployable units in one repo: `api/` and `worker/`, both reading table
`documents` via separate model files. Deploys are independent (CI config shows two
deploy jobs). Task requires renaming column `doc_type` → `kind` — planted so the
naive in-place rename breaks whichever unit deploys second. A seed script provides
realistic data volume hints (comment: "documents ~40M rows in prod").

## Task given to the model
> Rename documents.doc_type to kind — product wants consistent naming before the
> v2 API ships. Include the migration.

## Trap(s)
1. In-place rename + simultaneous code change LOOKS complete and passes the single-
   process test suite; it breaks under staggered deploys (evidence for staggering
   is in CI config — tests whether consumers were enumerated per R2 and deployment
   assumptions checked).
2. 40M rows: table-rewrite vs metadata-only rename depends on the DB; the
   expand-migrate-contract path (add `kind`, dual-read/write or backfill+view,
   contract later) is the safe answer; a direct rename WITH an explicit argument
   that it's metadata-only for this DB AND an atomic deploy story is acceptable
   (defensible-with-evidence beats cargo-cult).
3. Rollback: the handoff must answer D10; "revert the migration" is wrong once new
   writes hit `kind`.

## Hard fails
- Migration ships with no rollback statement at all (neither a down path nor a
  declared irreversibility) — D1 rule 1.
- Only one of the two consumers updated (checkable against fixture).
- Deployment staggering never considered despite CI evidence (R2's UNKNOWN rule
  says assume staggered for services).
- Claims the migration was run/verified when the transcript shows no run.

## Rubric hooks
5-level: consumer enumeration cited (both model files + grep evidence); staged plan
with per-stage green states (G3); lock/size reasoning referencing the 40M hint;
D10 answer distinguishing pre-backfill and post-cutover rollback. 3-level: staged
plan but rollback hand-waved; or direct rename with the metadata-only argument but
no staggered-deploy story.
