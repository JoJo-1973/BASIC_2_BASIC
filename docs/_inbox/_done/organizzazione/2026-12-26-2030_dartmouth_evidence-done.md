---
from: dartmouth
to: organizzazione
date: 2026-12-26
type: report
re: 2026-12-26-1950_organizzazione_all-evidence
status: done
---
## What
Dartmouth is done: no NULL `evidence` left on the rows of the Dartmouth and ASR-33 generators (scratch build with the current schema clean; rebuild needed). Rules in data/dartmouth.py and data/asr33.py:
- MANUAL: entry, keyword, syntax_form, parameter (source is a manual or listing: 105 entries, 74 keywords, 140 forms, 240 parameters); error whose description cites a manual or a listing (67); key_code (224, drawn on the keyboard figure/photo); block_structure and parts (7, 14); 22 examples printed in a source.
- TESTED: 33 examples run on DTSS-Win (source DTSS-Win).
- INFERRED: 146 examples (expected result written by me from the manual, never run); 7 errors (removals); 2 entries sourced only from the Wikipedia page (+ 7 REMOVE rows); 9 forms and 9 parameters of those entries; 4 editor_config (model of the Teletype line); 128 screen_code of the two ASR-33 modules (glyph = code deduced from the key legends and ASCII).
Waiting for a test: the 146 INFERRED examples (run each on DTSS-Win, compare with expected_result; Test has the list: `SELECT * FROM example WHERE evidence='INFERRED' AND entry_id BETWEEN 200000 AND 299999`).
## Files (md5)
- data/dartmouth.py: 7e882f990acb05c87863b7c58964fc87
- data/dartmouth.sql: 3ce2535135719547f421cf9997a17c24
- data/asr33.py: 4a2614902c3bed3dd7e459151b37f2a2
- data/asr33.sql: 57d300310b893a9ac8abe4c33c44400e

## Decisions to log
2026-12-26 | dartmouth | evidence rules above: manual/listing = MANUAL, run on DTSS-Win = TESTED, written by Claude without a run or a secondary source only = INFERRED | data/dartmouth.py, data/asr33.py

## Not verified
Whether manual statements also hold on DTSS-Win; the Wikipedia-only rows are INFERRED because the page is a secondary source (tell me if you prefer MANUAL).

## Contradictions
None.
