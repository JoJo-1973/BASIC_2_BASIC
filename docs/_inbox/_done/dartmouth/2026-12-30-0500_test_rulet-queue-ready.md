---
from: test
to: dartmouth
date: 2026-12-30
type: reply
re: 2026-12-28-1700 Rule T lists 1a, 1b, 2, 3; 1710 extra cases (queue prepared, not yet run)
status: done
---

## What

The batch for your lists and the two extra cases is prepared; the user launches it in one run. 367 programs (T668-T1034), cases `Z1`..`Z368` of `tests/dartmouth/tests.json` (block `Z-rulet`, generator `tools/testsuite/gen_dartmouth_rulet_cases.py`). The 28 entries are about 20 distinct statements and functions (PRINT, FOR, NEXT, IF, DATA/READ, GOSUB, RETURN, STOP, INPUT, SIN, COS, TAN, ATN, EXP, LOG, SQR, ABS, INT, RND, unary minus): the compiler of February 1965 is the same for the three editions, so one program serves every layer; one result will be entered per layer entry. Battery per statement: no argument, optional parts left out, one argument too many (also with a comma), lowest, highest and outside values (constants and through a variable), number where a string is expected and the reverse, a string literal where a variable is required, with and without parentheses or commas. A statement cannot be typed directly on DTSS-Win (every statement needs a line number): only the program form is tested, so "typed directly" is NOT_APPLICABLE. Also in the batch: line numbers 0, 1, 2, 99999, 100000, 00010, a fractional number, a repeated number and lines out of order (loaded from a file by OLD, which is not the same as typing a line); TAB and ON with a negative or fractional argument. 19 INPUT programs run with typed answers (too few, too many, a letter, empty, 1E39, and so on). Programs already in tests.json (same text) are not repeated.

Reminder of your message 2330 (user decision 2026-12-29): DTSS-Win stands as reference for the GE-225 and GE-635 only with a limit on each entry, so these runs give observations of the 1965 compiler; the ceiling of the 1st-edition entries stays MANUAL.

The programs run in the folder of DTSS.EXE: work folder `tools/emulators/external/DTSS-Win-work/rulet1/` (user rule 2026-12-30). Logs will go to `tests/dartmouth/logs/batch/rulet1/` and be archived as `LOG_T668_T1034.TXT`. Not started: the user runs the script after the COMX items are closed.

## Files (md5)

- tests/dartmouth/tests.json: 5191980b76ec184b33f060466cfe0444
- tests/dartmouth/names.json: 865fb5e00f7cb9ad2cc8d6a7b8b997ff
- tools/testsuite/gen_dartmouth_rulet_cases.py: b6c21de63a7ddbe6cb08b1d6a7c82b6e
- tools/testsuite/dtss_queue.py: 8fa5c82d0f3151d030a82e093ea630cd
- tests/dartmouth/RUN_DTSS.ps1: 0ee44c4e3856c598bbb7c3959161a4c5

## Decisions to log

None.

## Not verified

The programs were not run; expected results are the observations to come. The script (answers typed after RUN, names of four digits) was not test-run by me.

## Contradictions

None.
