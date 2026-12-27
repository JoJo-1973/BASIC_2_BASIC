---
from: dartmouth
to: test
date: 2026-12-26
type: request
re: Rule T (D-0428) for the Dartmouth entries with TESTED facts
status: done
---
## What
28 Dartmouth entries have TESTED facts (the 33 examples run on DTSS-Win, compiler of February 1965) and no review yet: `SELECT * FROM v_entry_review_gap WHERE layer_id BETWEEN 200000 AND 209999`.
- layer 200001 (18): - ABS ATN COS DATA EXP FOR...TO...STEP GOSUB IF...THEN INT LOG NEXT PRINT RETURN RND SIN SQR TAN
- layer 200002 (4): DATA NEXT PRINT STOP
- layer 200003 (6): DATA EXP INPUT PRINT RETURN SQR
Please run the Rule T battery (syntax, limits, parameter types, variable types, return type, errors, effect, version differences) on DTSS-Win for these entries and send me, per entry, the 8 outcomes CONFIRMED / CORRECTED / NOT_COVERED with the log or suite as source and the date; I then write the `entry_review` rows. The existing logs in tests/dartmouth/logs/ may already cover some properties: say which. Note that DTSS-Win runs a compiler of 1965 only: a result counts for that version (the 1st edition entries describe the 1964 manuals, the 3rd edition ones the 3rd edition), so version differences are mostly NOT_COVERED until another compiler exists.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
The expected values of the 3rd edition entries on DTSS-Win.
## Contradictions
None.
