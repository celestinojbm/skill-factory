# A/B Protocol

The claim under test: *skill S improves model M's performance on task class T.*
Everything here exists to keep the comparison from measuring something else.

## Setup

- **Arms.** Arm A (baseline): M with the generic system prompt and NO skill text.
  Arm B: identical, plus the skill package (and only the parts the skill's own
  loading rules say to load — loading the whole repo into B tests the repo, not
  the skill).
- **Hold constant:** model + version, temperature/sampling, tool set, harness,
  fixture state (reset between runs), case wording, context budget. If B gets
  extra context length consumed by the skill text, note it — it's part of the
  skill's real cost.
- **Fixture reset is part of the harness.** Cases that mutate a repo must restore
  it (fresh clone/worktree per run). A B-arm run on a fixture dirtied by the
  A-arm is void.
- **Runs per arm:** minimum 1 per case for a smoke signal; 3 per case before
  claiming `validated` (agent variance is high; a 1-run win is noise). Report
  per-run results, not just means.

## Order & contamination

- Run arms in independent sessions. Never let arm A's transcript be visible to
  arm B or vice versa.
- The judge must not know which arm it is scoring (strip skill text and arm labels
  from what the judge sees, where feasible — transcripts betray arms by their
  structure; that's acceptable, labels are not).

## What to record per run

Case id, arm, model+version, date, transcript, diff (if any), tokens used,
wall-clock, hard-fail flags, dimension scores, judge's quoted evidence, judge
model+version. Append to the skill's README results table.

## Reading results

- **Skill wins the case** when B beats A on the case's primary metrics (each case
  file names them) with no new hard fails introduced.
- **Skill validates** per skill-factory exit conditions: wins ≥2 of 3 cases,
  regresses none, across the minimum runs.
- **Regression on ANY dimension** (e.g. recall up, false positives up) is reported
  and blocks `validated` until accepted explicitly as a tradeoff in the README.
- Token/time cost deltas are results, not footnotes: a skill that doubles cost for
  a marginal quality gain may still lose the routing argument
  (capability-router: recipe modifier assumes the recipe is cheap).

## Common invalidators (void the run, fix the harness)

Different model version between arms; fixture drift; judge saw arm labels; case
leaked into skill text (skill quotes the eval — overfitting, see workflow §10);
tool failure mid-run (class-5 attribution — rerun, don't score); judge scored
without quoting evidence (redo judging, not the run).
