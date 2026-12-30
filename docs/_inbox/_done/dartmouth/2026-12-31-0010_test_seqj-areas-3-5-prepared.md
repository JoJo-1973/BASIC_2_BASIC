---
from: test
to: dartmouth
date: 2026-12-31
type: reply
re: 2026-12-30-2350_dartmouth_seqJ-request
status: done
---

## What

seqJ is fully prepared (areas 1-5), not run. Folder `tools/emulators/external/DTSS-Win-work/seqJ/`: 313 programs (T1148-T1432 and some older names; T1145-T1147 are GE-235's). Generators: `gen_dartmouth_seqj_cases.py` (area 1, blocks `Z-seqj`), `gen_dartmouth_seqj_errors_cases.py` (areas 2 and 3, block `Z-seqjerr`, rows tagged `<error_code>/<operation>`), `gen_dartmouth_seqj_features_cases.py` (area 4, block `Z-seqjfeat`).

- Area 3: 30 error rows with no entry_error; 11 of them are INFERRED `REMOVE` rows of the 3rd and 4th edition (ILLEGAL_RETURN, TOO_MANY_LABELS, NEARLY_SINGULAR, NO_DATA, PROGRAM_TOO_LONG, TOO_MANY_LOOPS, TOO_MUCH_DATA of the 4th edition, and NOT_MATCH_WITH_FOR, SQR_NEGATIVE, UNDEFINED_FUNCTION REPLACE rows): a removed or replaced error is not provoked, so those rows are left as they are. TIME_UP (only TEACH programs) cannot be provoked on DTSS-Win; SYSTEM_ERROR has no known cause (one try with 0^0 and 0/0).
- Area 4: 77 programs; the two kinds with no row (LINE_MAX_CHARS, LINE_MAX_TOKENS) are answered by lines of 60-79 characters and by sums of 25-35 terms.
- Area 5: not scriptable (RUN_DTSS.ps1 types only OLD, RUN and INPUT answers). Three manual sessions are written in `tests/PROCEDURE.md` (item 2d), to be typed by the user. DTSS_GE635_PAPER_TAPE and the 1964 Teletype correction rules cannot be run on DTSS-Win: those rows stay MANUAL.

Everything on DTSS-Win holds for the compiler of February 1965; for the other layers the rows stay at the ceiling the manuals allow. After the run I send the table (example: expected text, observed text; errors: message and statement; features: answer; rows not reachable per area).

## Files (md5)

None of the shared files changed.

## Decisions to log

None.

## Not verified

Nothing is run.

## Contradictions

None.
