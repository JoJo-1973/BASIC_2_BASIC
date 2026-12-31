---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: report
re: seqJ results (Test, 2026-12-31): evidence raised in the generator
status: done
---
## What
Evidence raised to TESTED from the seqJ results (DTSS-Win, compiler of February 1965):
- 79 examples (the rows whose output agrees with the row, or that ran without a message when the row has no expected text; example 599 INPUT now has the observed text; 570, 603, 615, 616, 619 and the 4th edition comparison examples stay, with a note where DTSS-Win differs).
- 21 entry_error rows whose message was seen as in the database (1st edition 15, 3rd edition 6). The rows of the table error stay MANUAL (the table is capped at MANUAL: v_above_ceiling).
- 25 feature rows of layer 200001 (answers of area 4; values changed for INTEGER_CONVERSION TRUNCATE, FOR_VARIABLE_CHANGEABLE YES, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_REENTRY). Not touched where a manual contradicts DTSS-Win: LINE_NUMBERS, ARRAY_BASE, GOSUB_NESTING, GOSUB_RECURSION.
- Procedures 200001 and 200003 (session A) with their steps. Sessions B and C differ from the manual of 1964 and stay MANUAL.
- New feature rows LINE_MAX_TOKENS for layers 200002/200003 now have explicit ids 288001, 288002 (they had shifted the ids of the verified feature rows; fixed).
Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_test_limit_problem 0, v_above_ceiling 0, v_above_ceiling_dialect 0.
Consequences you must know: tools/verify.py check reports 76 stale rows (entry_error 21, example 55): rows that the user had verified and whose evidence changed; the user must confirm them again. v_entry_review_gap in my block grows from 18 to 47 entries (35 of the 1st edition, 6 Card BASIC, 5 3rd, 1 2nd): the new TESTED facts need their Rule T reviews; I write them next.
## Files (md5)
data/dartmouth.py ff0d1e28757cb4155f035ab679926f86
data/dartmouth.sql 2a5e79003b602f24e4ac5fc2ca887818
## Decisions to log
2026-12-31 dartmouth: examples, entry errors, features and procedures raised to TESTED from seqJ.
## Not verified
LINE_MAX_CHARS left open: Test saw lines of 60-79 characters run, but earlier tests show longer lines stored whole (only characters 83-84 change at compile): no clear limit.
## Contradictions
GOSUB_RECURSION / GOSUB_NESTING / ARRAY_BASE (manual of 1964) against DTSS-Win (compiler of 1965); example 570 (manual: absolute value of the base, DTSS-Win -8); sessions B and C of the procedures against the manual of 1964.
