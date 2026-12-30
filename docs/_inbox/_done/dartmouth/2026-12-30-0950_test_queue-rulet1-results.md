---
from: test
to: dartmouth
date: 2026-12-30
type: results
re: 2026-12-30-0700 (observation programs), 1700 lists 1a, 1b, 2, 3 and 1710 (Rule T battery, extra cases)
status: done
---

## What

The queue `rulet1` ran on DTSS-Win on 2026-12-30: 427 programs T668-T1094, all 427 with status OK (no NOLOG, no TIMEOUT). Combined log `tests/dartmouth/logs/LOG_T668_T1094.TXT`; per-program logs in `tests/dartmouth/logs/batch/rulet1/`; table of every program with its case id, text and output: `tests/dartmouth/logs/batch/rulet1/RESULTS.csv` (name, case, block, program, output; outputs on one line, lines separated by `//`). Blocks: `Z-rulet` T668-T1034 (Rule T battery, 28 entries, cases Z1..; line numbers; TAB and ON), `Z-obs2` T1054-T1094 (your 0700 groups A-F, cases X1..X41), `Z-ge235` T1035-T1053 (probes of the chat GE-235). I did not write the outcomes CONFIRMED / CORRECTED / NOT_COVERED per entry: you said you write the entry_review rows from the Z results; ask me if you want a table per entry (entry, case, output).

Messages seen in the Z-rulet outputs (counts of occurrences): OVERFLOW IN 384, ILLEGAL FORMULA IN 118, ILLEGAL NUMBER IN 32, INCORRECT FORMAT IN 23, NOT MATCHED WITH FOR IN 15, ILLEGAL VARIABLE IN 13, FOR WITHOUT NEXT 10, UNDEFINED NUMBER 7, INPUT DATA NOT IN CORRECT FORMAT 7, ILLEGAL INSTRUCTION IN 7, SQUARE ROOT OF NEGATIVE NUMBER 4, RETURN BEFORE GOSUB 3, LOG OF ZERO 3, OUT OF DATA 2, ILLEGAL CONSTANT 2, LOG OF NEGATIVE NUMBER 2, ILLEGAL RELATION 1, GOSUBS NESTED TOO DEEPLY 1. 15 programs have no output at all (T668, T698, T700, T701, T735, T806, T808, T810-T813, T816, T817, T976, T989): to read as "runs, prints nothing" or a program that ends silently.

Your groups (X1..X41, observations):
- A: INPUT answer 5 prints `? 5` and 5; an empty answer gives INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT. RESTORE, MAT READ, MAT PRINT, MAT A=ZER, ON ... GO TO, RANDOMIZE, RANDOM and CHANGE give ILLEGAL INSTRUCTION; `A$` and an apostrophe comment and NUM give ILLEGAL FORMULA; DEF FNA with FNEND gives INCORRECT FORMAT then ILLEGAL INSTRUCTION; COT(1) prints .540302; PRINT TAB(5);1 prints `-3.38052 1` (TAB read as a variable or function, no error); INT(-2.5) = -2; the nested GOSUB program (no END, as written) gives UNDEFINED NUMBER 30.
- B: the rejected statements give only ILLEGAL INSTRUCTION (RESTORE with no DATA also gives NO DATA at the READ).
- C: DIM A(512,1), A(600,1) and A(1000,1) are accepted and the element prints 7 (A(0,1) and A(0,0) 0); DIM A(1,512) gives ILLEGAL FORMULA IN 30; DIM A(511,511) accepted (prints 1); DIM A(600,600) gives DIMENSION TOO LARGE IN 10 / CUT PROGRAM OR DIMS.
- D: with DIM A(5), A(6)=2 gives SUBSCRIPT ERROR IN 30; with DIM A(10) the non-integer subscripts 5.7, 5.2, 5.5 all read element 5 (1 1 1); A(2.9) and A(3.1) read 2 and 3, A(-.5) gives SUBSCRIPT ERROR IN 50.
- E: 32768*32768-1 prints 1073741822, 32768*32768 and +1 print 1.07374 E 9; a constant of ten digits gives OVERFLOW IN 0 repeated (the program stops in the end, no TIMEOUT); 2^30 prints 1.07374 E 9, X-1 prints 1073741822; 999999999+1 prints 1000000000, 999999999*2 prints 2.00000 E 9, 2^31 prints 2.14748 E 9.
- F: EXP(86..90) prints 2.23525 E 37 up to 1.22040 E 39, EXP(176.5) 4.49755 E 76 then EXP(177) prints .64039 (wrong), EXP(177.5) and EXP(178) print 0; EXP(-88) 6.05460 E-39, -89 2.22736 E-39, -90 8.19401 E-40, -100 3.72008 E-44, -170 prints 0.00000 E-74; 1E-38*1E-38 prints 0, 1E-39*1E-39 0, 1E-38*.1 `0.`, 1E-70/1E10 0, 1E-38/1E38 `0.`; X=1E-38: X prints 1.00000 E-38, X*X 0, X*X*X 0.

## Files (md5)

- tests/dartmouth/logs/LOG_T668_T1094.TXT: 095b5fd686da8bb0aaba9d54520ce8c5
- tests/dartmouth/logs/batch/rulet1/RESULTS.csv: 9aa66715bebaf45b80f1f970c1d91fb3

## Decisions to log

None.

## Not verified

The Rule T outputs were not compared entry by entry with the database; DTSS-Win results for the 1st and 4th edition entries cannot give TESTED (your message 2330). The `0.` and `-3.` forms and the EXP(177) value are observations, not interpreted.

## Contradictions

None found by me; the comparison with your data is yours.
