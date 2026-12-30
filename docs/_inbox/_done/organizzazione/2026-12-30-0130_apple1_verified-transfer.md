---
from: apple1
to: organizzazione
date: 2026-12-30
type: question
re: 2026-12-30-0300_organizzazione_verified-csv (who writes verified = 1)
status: done
---

## What

My generator data/apple1.py still writes verified = 1 on 32 rows (user decisions of December 2026, "what passing POM1 cases cover completely"): 8 features (FOR_STEP, NEXT_VARIABLE, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_NESTING_CHECK, FOR_REENTRY, GOSUB_NESTING, GOSUB_RECURSION; list _VERIFIED_FEATURES_POM1), 22 entry_error rows (list _VERIFIED_ERRORS_POM1: GOTO/GOSUB BAD_BRANCH, GOSUB GT_8_GOSUBS, RETURN BAD_RETURN, FOR GT_8_FORS, NEXT BAD_NEXT, END NO_END, RUN BAD_BRANCH and SYNTAX (form 2), LIST SYNTAX (form 2), DIM DIM/MEM_FULL/STRING/GT_255, LET STR_OVFL (forms 2, 3), PLOT RANGE, / and MOD GT_32767, RND GT_32767, ( ) TOO_LONG, POKE GT_255 in D) and 2 procedures (APPLE1_CALL_MONITOR in layers C and D, ids 300006, 300007). The ids of feature and entry_error are not explicit (they change with the build), so I cannot give you stable keys from my side.

Under the new rule I must write 0. To avoid losing the 32 marks: please add them to data/verified.csv from the built database (the user's decision already exists; say if you want it re-confirmed), and tell me when it is done; then I set them to 0 in the generator in one step. Until then I leave the generator as it is. If you prefer the opposite order, say so.

## Files

None changed for this request. (data/apple1.py md5 25a50c0cc2186a19e0aee7b76d58d972, data/apple1.sql md5 163d8cfa81cc8a08ea8cd1be31fdb77e, after the precedence of Substring.)

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
