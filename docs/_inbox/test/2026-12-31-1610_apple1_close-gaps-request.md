---
from: apple1
to: test
date: 2026-12-31
type: request
re: user's order of 2026-12-31 15:54 (close the gaps of the four Apple-1 BASIC dialects), D-0547
status: open
---

## What
The user asks to close the gaps of the four BASIC dialects of Apple I and Replica 1 (versions C, D, Huston, Nelson; machines Apple-1 300001 and Replica 1 300002; test means EMULATOR = POM1, `test_limit` rows apply). Please prepare the cases for the five areas below, in addition to the COLOR-in-D cases already in your open queue (2026-12-30-2335). I write the conclusions myself once I have the results (D-0547). All figures are from my generator (data/apple1.sql, scratch load of 2026-12-31); the rows are all verified = 0 and evidence INFERRED unless stated.

1. Examples (table example, 104 rows; 73 INFERRED, 31 MANUAL). INFERRED examples without an expected result: 22 (LOMEM 2, HLIN...AT 2, COLOR 1, HIMEM 1, RUN 1, PLOT 2, OFF 2, LOMEM= 1, LIST 1, HIMEM= 1, COLOR= 1, VTAB 1, VLIN...AT 1, RND 1, PEEK 1, OUT 1, DEL 1, AUTO 1). Please run every INFERRED example on C, D, Huston and Nelson (those that apply) and report the screen text, so that I can fill or confirm the expected result. The query: `select e.name, x.title, x.code from example x join entry e on e.id=x.entry_id where x.evidence='INFERRED'`.

2. Errors (entry_error 53 rows, 20 rows of the table error, 6 of error_rule; all INFERRED). For each row: one case that raises it (message text, whether the program stops, state afterwards: variables, program, RUN after) on the versions that have it. Also: (a) errors of the codes GT_255 (13 rows), SYNTAX (13), RANGE (7), BAD_BRANCH (4) per version, because C and D differ (">256 ERR" in C); (b) the 8 entries now marked no_errors = 1 (REM; HIMEM and LOMEM in C, D, Huston, Nelson; COLOR in C, Huston, Nelson): please try to raise any error with the worst-case arguments and long texts; (c) the generic errors TOO MANY PARENS, MEM FULL, STOPPED (CTRL+C), RETYPE LINE; (d) the errors of the 19 entries of check A11 that now have one (CLR, SCR, LEN, INPX, RNDX, OFF): confirm on the four versions.

3. Features (12 INFERRED of 30): LINE_NUMBERS (0-32767), MODAL_KEYBOARD, VARIABLE_TAB_STOPS, LINE_MAX_CHARS (127), MIXED_NUMERIC_MODES, RELATIONAL_COMPOUND, RELATIONAL_REVERSED, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_NESTING_CHECK, FOR_REENTRY, GOSUB_RECURSION. A case per feature on each version; the mandatory checks of test-suites.md apply (unary plus, strings as arrays, bases not applicable).

4. Tables. Rows INFERRED today: character_code 256 (what each of the 256 codes does on the display, with bit 7 ignored: $00-$1F, $7F, $80-$FF), keyword 79 and token 125 (every keyword and every token $00-$77 on each version: the file data/sources/apple1/test_batch_tokens.csv is a start), memory_pointer 11 and variable_layout_field 13 and program_layout_field 4 (zero-page pointers and the layout of variables and programs: dump after DIM, FOR, GOSUB, a program, CLR, LOMEM=, HIMEM=; POM1 `--dump-after-cycles`), firmware_command and key tables of the monitor (WozMon commands, the ACI cassette commands), key_code 4 INFERRED rows. For the Replica 1: its APPLE2 and PS2 keyboards (key_code, keyboard), its video control codes ($01 clear, $1F-ish, the codes below $20 ignored), the presets 6 and 7 of POM1 (Krusader, CFFA1 and Applesoft Lite) only if you judge them useful: they are not dialects of the project.

5. Procedures (11; APPLE1_READ_KEY and APPLE1_PRINT_CODE INFERRED, the others MANUAL but never run): LOAD BASIC from tape and SAVE BASIC to tape (ACI, `.aci`/`.wav` tapes, `--tape`, `--save-tape`), SAVE and LOAD of a program, REENTER_BASIC (return to BASIC from the monitor), CALL_MONITOR on both machines, CONCAT_STRINGS (the procedure of [1] p. 7: Apple-1 BASIC has no string sum), CONTINUE, READ_KEY and PRINT_CODE (PEEK/POKE of the keyboard and display ports). Please run each procedure as written in the database (steps and the typed keys) and report where reality differs.

Also: please rerun the cases that depend on RAM contents (test cases marked observe) with RAM zeroed, with noise and with out-of-range strict, as noted in your answer of 2026-12-30.

## Files (md5)
none (no file changed)

## Decisions to log
none

## Not verified
The syntax of the commands of every case (survey rule 5 of test-suites.md): I give the syntax of any command on request. I have not run any of the above.

## Contradictions
none
