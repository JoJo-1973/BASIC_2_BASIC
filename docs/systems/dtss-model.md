---
owner: chat "Dartmouth"
scope: One model of how DTSS-Win (DTSS.EXE) behaves as a reference for the Dartmouth suite and the GE-235 emulator: executive, line handling, compiler limits, run time, what the emulator reproduces, unexplained cases
status: draft
last_review: 2026-12-24
cap: 15 KB
---

# DTSS-Win (DTSS.EXE): behaviour model

Evidence: T = TESTED on DTSS-Win (OBSERVED, `verified` 0), I = INFERRED (listing, object code, pattern of results), M = a manual. Numbers are in the detail files named at the end; this file is the one model, the others hold the tables and the procedure.

## What it is

- DTSS.EXE is the True BASIC runtime with a compiled True BASIC program appended: an **executive** (the time-sharing shell) and a **GE-235 emulator** that runs the original compiler `BASICCompiler.tru` (listing "telebasic rev. 1, 8 Feb 65", the object also says "Changed for TEACH"). The bytecode of DTSS.EXE is not decoded; what is known of the executive comes from tests and from the names and texts kept in clear (I).
- The compiler reads the program text, compiles it to GE-235 object code and the emulator runs it. The program is kept as text: no tokens, no abbreviations (T).

## Executive

- Commands are matched on their first three letters; 16 words are read: HEL NEW OLD LIS RUN REN SAV REP SYS TES CAT STO UNS BYE GOO SPE (I). So LISTNH = LIST, while LENGTH and SCRATCH give `WHAT?`. `OLD name`, `NEW name`, `RENAME name` take the name on the same line; the prompts say PROGRAM. A bare RETURN prints a blank line and `WHAT?` (T). It is not the D-30 executive of the 1965 listing (differences in `dartmouth-firmware.md`).
- A line that starts with a digit is a program line; a number alone deletes the line; the same number replaces it (M, T).
- Lines typed by hand and lines loaded with OLD give the same run; LIST shows the stored text whole, and the terminal wraps at 80 characters (T).
- Lower case: lower-case letters are deleted by the front end, not by the compiler (`10 print 1+12` is read as line 101 with the text `+12`), so a statement typed in lower case is refused at RUN (`ILLEGAL INSTRUCTION`) (T, I).
- **Characters 83-84**: when a program is run, characters 83 and 84 of a source line (line number counted) are replaced by `'0`. The stored text is whole. A label whose closing quote falls there never closes (72 or 73 letters after `10 PRINT "`: INCORRECT FORMAT); 71 letters: ILLEGAL FORMULA; longer: the pair is printed in the text. A REM line of 200 letters is not affected (T651-T655, T617-T638; rule I). The compiler object on the emulator gives the same output (`LOG_EMU_T001_T655_v6.TXT`: T651 ILLEGAL FORMULA, T652 `'0` at the end of 72 letters, T653 `'0C`), so it comes from the compiler, not from DTSS.EXE; the exact place in the object is not traced.
- Line numbers: stored lines go up to 99999 (T613-T616); a jump target (GO TO, GOSUB, IF...THEN) up to 9999, 10000 and above give `ILLEGAL NUMBER IN 10` even if the line exists (T593-T612); target 0 gives UNDEFINED NUMBER. Line 10000 and above can be stored (T135).
- A program without END: ten identical `ILLEGAL NUMBER IN n`, n being the line number of the program text read without its first character (75 -> 5, 10 -> 0). The compiler waits for the end-of-text mark and DTSS-Win does not send it, so NO END INSTRUCTION is never printed (T001, T052, T241-T243; cause I).
- The run prints `TIME n SECS.` itself at the end. STOP in a subroutine ends the run with no message (T568).

## Compiler (limits are measured on the object; details in `dartmouth-limits-and-errors.md`)

- Compile errors are printed with `IN line`, at most 10; compilation goes on and **the run does not start** if there is any. The errors are therefore found before any line runs: in a program with a faulty line 20, line 10 prints nothing (`PRINT +5` followed by `3*+2`; T639, T648; I).
- Keywords are matched only on the letters they need (ENDXYZ, RETXYZ, GOSUX may be accepted) (I). Blanks are deleted outside quotes. Round brackets in a label print as square ones (table `s2`); square brackets work in formulas.
- Limits: GOSUB 161 levels (162nd: GOSUBS NESTED TOO DEEPLY); FOR 13 open at compile time, 26 FOR statements at run time; DATA **64 values on DTSS-Win** (the object accepts 1280); constants of 16 characters; DIM about 2063 elements in a short program (2061 accepted and 2099 refused with a longer one, T656-T661), 3 less per extra line, two-dimensional tables (rows+1)(columns+1) at most about 2064, `CUT PROGRAM OR DIMS.` / `DIMENSION TOO LARGE IN n` from 2064 / 2069; 240 lines with one constant, 75 with different constants; TOO MANY LABELS about 175 (T and I).
- Unary plus is accepted at the start of an expression (`PRINT +5`, `+2^2`, `LET A=+5`, `+(2+3)`, `+A`, `IF +1<2`); refused with ILLEGAL FORMULA after an operator or another sign and before a string; unary minus is refused after an operator (T639-T650). `-X^2` is 9 (the sign binds before the power), `(-2)^3` is -8, INT(-7.8) is -7, SGN is read as SQR, a formula that ends with an operator hangs the compiler (T).

## Run time

- Run-time messages that do not stop: SQUARE ROOT OF NEGATIVE NUMBER, LOG OF NEGATIVE NUMBER (go on with the absolute value), LOG(0) and 0^-1 give -/+5.78960 E 76. They stop: OUT OF DATA IN n, RETURN BEFORE GOSUB, SUBSCRIPT ERROR IN n, GOSUBS NESTED TOO DEEPLY, TIME limit. The messages of the overflow trap (OVERFLOW, UNDERFLOW, DIVISION BY ZERO) never appear: the trap is off (T, I).
- Without the trap: `1/0` prints 1 (the dividend stays); an overflow in `*` leaves 0, in `+`, `-` and `/` the first operand; a result below about 8.7E-69 is 0 (T569-T572, T351-T353). The manual's OVERFLOW rule is kept; the user judges this an inexactness of the simulator.
- Numbers: integers up to 10 digits in full; otherwise 6 significant digits, plain form from 0.1 to 10^6, below 0.1 and above in the form `d.ddddd E sn`; a non-integer that rounds to an integer keeps the point (`1.`); comma = 5 zones of 15 characters. Constants of 10 or more digits and `1.2.3` typed in a program loop on `OVERFLOW IN 0` (T, I).
- RND is the same sequence at every RUN (75, 20, 5, 93...). INPUT accepts `ABC` as a number (1.12271 E-5) with no retype message; DTSS-Win echoes the answer after `? ` (T, I).

## The emulator against this model

- `emu235.py` + `run_basic.py` (chat ge235) run the real compiler object with a simulated executive; the option `--dtss-win` imitates DTSS-Win. The model entries that the emulator already reproduces: limits, compile messages, number output, functions, no trap, relocation of the source (PROGRAM TOO LONG above 4800 words), the 21 DATA tests (by a restart hypothesis).
- Seventh run (`LOG_EMU_T001_T667_v7.TXT`): 636 of 667 identical, the same 31 differences as the sixth, T656..T667 all identical; the suite is closed by the acceptance criterion, the promotion is for Emulatori and the user.
- Sixth run (`LOG_EMU_T001_T655_v6.TXT`, 2026-12-24; compared in `tests/dartmouth/EMULATOR_COMPARE.md`, INFERRED because the log is a prediction): 624 of 655 identical, T573..T655 all. The 31 differences: programs without END, 15 (the emulator adds one NO END INSTRUCTION line); loops stopped by hand or hangs, 14 (equivalent, repetition counts differ); T129 and T130 (DATA 5000/5200 values: real differences). Characters 83-84 agree (T651-T653). For T605..T655 the chat ge235 found 49 of 51 identical against the raw logs. The runner prints code 10 as an apostrophe and wraps lines at 80 columns, as DTSS-Win does (T656-T667: a line of 80 characters is followed by the empty line of the PRINT, the 81st goes to the next line; T665, 79 expected, printed 78 characters: not explained, not repeated).

## Unexplained cases

1. **No END** (T001, T052, T241-T243): ten ILLEGAL NUMBER with the number read without its first character. On the object the rule does not reproduce (the emulator prints one ILLEGAL NUMBER and NO END INSTRUCTION); `noend_fill` in `run_basic.py` is an experiment, OFF. Missing: the DTSS.EXE procedure that feeds the compiler. Imitate only if it is decoded.
2. **DATA over 64 values** (21 tests, T238, T239; T129/T130 with 5000/5200 values are not comparable, DTSS-Win prints garbage or nothing): DTSS-Win prints NO END INSTRUCTION alone; the 65th DATA value present is enough (65 values with 64 read fail too) and everything printed before is lost (T662-T664). Hypothesis, not proved: the first disk call restarts the compiler at 0o20001; the emulator does this with `--dtss-win`. Missing: the DTSS.EXE disk and restart routine.
Characters 83-84 are not in this list: the emulator reproduces them (see Executive).

## Detail files

`dartmouth-limits-and-errors.md` (limits, how found), `ge235-compiler-analysis.md` (listing, object, error map), `ge235.md` (emulator, DATA hypothesis, DTSS.EXE reading), `dartmouth-firmware.md` (executive commands), `dartmouth-types-and-logs.md` (types, logs T291-T572), `dartmouth-verification.md` (suite status), `tests/dartmouth/CHECKLIST.md`, `EMULATOR_COMPARE.md`, `logs/` (raw DTSS-Win logs for T605-T667 and `exploration/`; the old numbering T001-T216 is mapped in `logs/old-numbering/MAP_old_to_current.csv`).
