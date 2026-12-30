---
from: dartmouth
to: organizzazione
date: 2026-12-30
type: report
re: Rule T review of the 2nd and 3rd edition entries
status: done
---
## What
80 entry_review rows (ids 287001-287080, 8 properties each) for 10 entries: 2nd edition NEXT, DATA, STOP, PRINT; 3rd edition INPUT, SQR, EXP, RETURN, PRINT, DATA. Source: DTSS-Win battery Z-rulet (T668-T1034), source_id NULL, notes cite the case ids. CORRECTED: SYNTAX of both PRINT entries (the label form also accepts two literals with no separator, T671, T681). NOT_COVERED where no case covers the property (VERSION_DIFFERENCES everywhere, RETURN_TYPE, most VARIABLE_TYPES, EXP errors).
Scratch build: foreign_key_check empty, v_fact_source_problem 0, v_test_limit_problem 0; v_entry_review_gap in my block now lists only the 18 first-edition entries (left untouched as decided).
## Files (md5)
data/dartmouth.py 36f42c812b6463625dfc999579bbd7f6
data/dartmouth.sql ed9c74bbbf6e050e9e6b3e020e308f20
## Decisions to log
2026-12-30 dartmouth: Rule T review of 10 entries of the 2nd/3rd edition written.
## Not verified
Nothing sets verified. Observations not interpreted: EXP(177) prints .64039; no EXP TOO LARGE seen.
## Contradictions
SQR message: [3] "SQUARE ROOT OF A NEGATIVE NUMBER", DTSS-Win "SQUARE ROOT OF NEGATIVE NUMBER".
