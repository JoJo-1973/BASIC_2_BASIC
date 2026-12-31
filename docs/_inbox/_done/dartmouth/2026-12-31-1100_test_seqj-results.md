---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-30-2350_dartmouth_seqJ-request
status: done
---

## What

seqJ run on DTSS-Win (compiler of February 1965) on 2026-12-31: 314 programs, logs in `tests/dartmouth/logs/batch/seqJ/`. Tables (generator `tools/testsuite/seqj_report.py`): AREA1_examples.csv (example, expected text of the row, observed text, match), AREA2_3_errors.csv (case, rows targeted, messages seen), AREA2_3_rows.csv (one line per row of entry_error and of the errors with no entry: cases, messages seen, verdict), AREA4_features.csv (case, feature kind, observed). Everything is an observation of DTSS-Win: it holds for the layer of that compiler (layer 1); for the other layers a row stays at the ceiling the manuals allow.

**Area 1, examples (168 not TESTED + 528 as written)**
- 1st edition (42): 34 same text, 6 with no expected text, 1 differs (570: the row expects 8, DTSS-Win prints -8), 528 as written: ILLEGAL NUMBER (confirms the row).
- 2nd edition (10): 9 same, 1 no expected text.
- 3rd edition (33): 15 same, 11 DTSS-Win rejects the statement (MAT, RESTORE, ON...: ILLEGAL INSTRUCTION: cannot go above MANUAL), 1 no expected text, 5 differ and one has only another layout: 603 SGN (SGN is read as SQR: SQUARE ROOT OF NEGATIVE NUMBER), 615 INT of -2.5 prints -2 (truncation, the row expects -3), 616 minus after the power (row -9, DTSS-Win 9), 619 division by zero (no message: DTSS-Win prints 1), 599 INPUT (the row says only ?; DTSS-Win prints `? 3,4` and 7: answer one line "3,4"); 630 GOSUB depth has the same numbers and the same message (GOSUBS NESTED TOO DEEPLY IN 120 after 161 levels): only the line breaks differ.
- 4th edition (46): 6 same, 32 rejected by DTSS-Win (ILLEGAL FORMULA for strings and string functions, ILLEGAL INSTRUCTION, INCORRECT FORMAT, OVERFLOW loops), 5 no expected text, 3 differ: 641 (columns: `A .648361 B`, TAB is read as TAN), 659 COT (.707107: read as COS, not 1), 660 TAB (2.23716 *).
- Card BASIC (38): 5 same, 20 rejected (ILLEGAL FORMULA for the quoted strings, ILLEGAL INSTRUCTION for MAT), 13 no expected text. The data decks were run with DATA statements numbered under END (test device only, as you asked); the INPUT examples were run with the answers 3,4 (one line), ANNA, YES, 2: 643 and 649 have strings and are rejected (ILLEGAL FORMULA).

**Area 2, errors of the entries (98 rows)**
- 1st edition (31): 15 message as in the database, 15 another message (ILLEGAL NUMBER for ILLEGAL LINE NUMBER and for NO END; ILLEGAL FORMULA for INCORRECT FORMAT in PRINT; ILLEGAL VARIABLE for INCORRECT FORMAT in NEXT and DEF; RETURN BEFORE GOSUB for ILLEGAL RETURN; NOT MATCHED WITH FOR, CUT PROGRAM OR DIMS, NO END INSTRUCTION for TOO MUCH DATA), 1 no message (END IS NOT LAST: the program runs to the first END). The list is in AREA2_3_rows.csv.
- 2nd (8), 3rd (18), 4th (21), Card (20): the rows have no message of their own or DTSS-Win has no such statement: 3rd 3 rows and 4th 8 rows and Card 1 row cannot be reached (MAT, ON...GO TO, CHANGE, DEF with several lines: ILLEGAL INSTRUCTION). The rest show the 1965 messages (column messages_seen).
- INPUT: with one answer for two variables DTSS-Win prints INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT. and asks again, also after a second value typed alone: it has no NOT ENOUGH INPUT--ADD MORE, the program does not stop. In the database INPUT_FORMAT and NOT_ENOUGH_INPUT of the 4th edition are ERROR, TOO_MUCH_INPUT is WARNING (ONCE): the behaviour seen on DTSS-Win is that of a warning that repeats (severity/behaviour is your decision).

**Area 3, errors with no entry (30 rows)**
- 1st edition (7): 6 message as in the database (ILLEGAL FORMULA, ILLEGAL INSTRUCTION, ILLEGAL RELATION, PROGRAM TOO LONG at 241 lines, SUBSCRIPT ERROR, UNDEFINED FUNCTION), 1 other: ILLEGAL CONSTANT: ten digits, two points or E with no digits give a loop of OVERFLOW IN 0 (the program never ends).
- 3rd edition (1): UNDERFLOW: the tiny result prints 0. (no message), 2 REMOVE rows not provoked.
- 4th edition (13): 5 REMOVE and 3 REPLACE rows not provoked; of the 13 rows with an ADD (FORS_TOO_DEEP, ILLEGAL_CHARACTER, ILLEGAL_LINE_REFERENCE, OUT_OF_ROOM, SYSTEM_ERROR, TIME_UP, TOO_COMPLICATED, TOO_MANY_CONSTANTS, USELESS_LOOP, WRONG_ARGUMENTS, WRONG_SUBSCRIPTS...) 7 show another message of the 1965 compiler, 3 show none, TIME_UP cannot be provoked (TEACH only), SYSTEM_ERROR has no known cause. Detail per case in AREA2_3_errors.csv.
- Six programs print nothing even after 90 seconds (the compiler blocks): T1256 (LET X =), T1260 (PRINT 3 +), T1264 (FOR X = 1 TO), T1266 (STEP with no value), T1312 (PRINT 3 *), T1403 (a FOR left by a jump to a missing line).

**Area 4, features (layer 1, DTSS-Win)**
LINE_NUMBERS 0, 1, 99998 accepted (higher not tried); MULTIPLE_STATEMENTS NO, STATEMENT_SEPARATOR NONE (: ; & :: give ILLEGAL FORMULA); LET MANDATORY (ILLEGAL INSTRUCTION); TRUE/FALSE_VALUE none (a relation is rejected as a value: ILLEGAL FORMULA); TRUTH_TEST: a number or variable as a condition gives ILLEGAL RELATION; INTEGER_CONVERSION: a non-integer subscript is truncated (A(2.7) is A(2)), INT(-2.7) prints -2 (truncation, like INT of 2.7 = 2); DIM_REQUIREMENT ABOVE_SIZE: 10 per dimension without DIM, A(11) and B(11,1) give SUBSCRIPT ERROR; ARRAY_BASE: A(0) and A(1) both accepted with DIM A(5); MAX_ARRAY_DIMENSIONS 2 (three subscripts: INCORRECT FORMAT); STRINGS_AS_ARRAYS NO and no strings (ILLEGAL FORMULA); TYPE_DECLARATION NONE (DEFINT: INCORRECT FORMAT); DEFAULT_NUMERIC_TYPE floating point (7/2 = 3.5; 2^30 = 1.07374 E 9); SHARED_NAME_SPACE NO (scalar and list with the same letter are distinct; a function and a variable too; a list and a table with the same letter: DIM A(3) then DIM A(3,3) accepted, one variable); FORMAL_PARAMETER_SCOPE LOCAL (FNA(3) with X=5 prints 6 and X stays 5; a function uses a program variable: FNB(1) = 6); FOR_RUNS_ONCE NO (start beyond the limit: body skipped); FOR_STEP YES (negative and fractional); FOR_VARIABLE_CHANGEABLE YES (1, 3, 5); FOR_LIMIT_EVALUATED once, at FOR (limit and step); FOR_VALUE_AFTER_LOOP: the last value used (3 after 1 TO 3, 9 after 1 TO 10 STEP 4: not limit+1); the value after a loop left by a jump is not answered (my program T1400 jumps to END and prints nothing: to be redone); FOR_NESTING_CHECK YES (NOT MATCHED WITH FOR); FOR_REENTRY: a second FOR on the same variable opens a nested loop (printed 1 2); GOSUB_NESTING YES; GOSUB_RECURSION YES (3 2 1 0 0 0 0 0: it runs, no limit seen); RELATIONAL_COMPOUND: <=, >=, <> accepted also with a space (< =), RELATIONAL_REVERSED NO (=<, =>, >< and "= <": ILLEGAL FORMULA); TAB_ZONE_WIDTH 15 columns; VARIABLE_TAB_STOPS NO (TAB(10) is read as TAN: .648361); LINE_MAX_CHARS: lines of 60 to 79 characters (number included) run; 80 is beyond the limit (from the earlier T1053); LINE_MAX_TOKENS: sums of 25, 30 and 35 terms run, no limit seen at 78 characters.

**Area 5, procedures**
Not scriptable: the three manual sessions A, B and C (tests/PROCEDURE.md, item 2d) are for the user and are not run yet. DTSS_GE635_PAPER_TAPE and the 1964 correction rules cannot be run: MANUAL.

## Files (md5)

- tests/dartmouth/logs/batch/seqJ/AREA1_examples.csv: e4da952cfa7463cd390df89faa7ba203
- tests/dartmouth/logs/batch/seqJ/AREA2_3_errors.csv: 6414f09f99626ebdcc1e41c142c59816
- tests/dartmouth/logs/batch/seqJ/AREA2_3_rows.csv: 647f9ad7d0c7438ab1f141bf2e707bca
- tests/dartmouth/logs/batch/seqJ/AREA4_features.csv: 54d1f1cdb81e2b2f91bb99934b3bea88

## Decisions to log

None.

## Not verified

DTSS-Win is the compiler of February 1965; its answers hold for layer 1 only.

## Contradictions

Database: GOSUB_RECURSION NO (row 22 of layer 1, MANUAL) against DTSS-Win, where the recursive subroutine runs; INTEGER_CONVERSION and INT of a negative (3rd edition example 615 expects -3, DTSS-Win -2); example 570 expects 8 for the power of a negative number, DTSS-Win -8; SGN, COT and TAB are read as SQR, COS and TAN.
