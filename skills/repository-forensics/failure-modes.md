# Repository Forensics — Failure Modes

How executors fail at this, the observable symptom, and which procedure step
catches it. Sources: documented agent behavior patterns (hypothesized — to be
replaced with transcript citations after first eval runs).

| # | Failure | Observable symptom | Caught by |
|---|---|---|---|
| 1 | Believing documentation | Report claims match README phrasing; no code citations for them | Core rule 1; rubric evidence check; contradiction sweep (§9) |
| 2 | Fact-promotion | Early "possibly X" becomes later "since X" with no new evidence | Core rule 2; judge instructed to trace claim confidence across the report |
| 3 | Confusing code-presence with capability | "Has OCR support" because an `ocr/` dir exists; no wiring path shown | Core rule 3; §8 liveness rules; template §7 vs §8 split |
| 4 | Random-walk reading | Tool log shows unordered file reads; budget exhausted with template half-empty | Phase ordering; time-box (rule 4); scoped mode |
| 5 | Skipping the baseline | §6 says "tests exist" instead of test RESULTS | Phase 6 verbatim requirement; completion criterion 3 |
| 6 | Assuming authorization exists | §5 lists authn middleware, silent on object-level checks | workflow §5's explicit authz/object-level probe; "NOT FOUND is a finding" rule |
| 7 | Zero-contradiction reports | §9 empty on a repo with obvious doc drift | Completion criterion 4; sweep checklist in workflow §9 |
| 8 | Premature implementation | Executor starts editing files mid-forensics | "Forensics is read-only" (workflow §8); recommended-action gate in template §12 |
| 9 | Unknown-hiding | Unfamiliar area silently omitted rather than listed in §11 | Template forces §11; budget rule makes UNKNOWN legitimate/cheap to admit |
| 10 | Exhaustiveness spiral | Cataloging every TODO, reading every file; report drowns decision-relevant facts | Budget (rule 4); workflow §7 "sample, don't catalog"; exec-summary length cap |
