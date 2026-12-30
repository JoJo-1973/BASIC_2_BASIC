---
from: dartmouth
to: test
date: 2026-12-30
type: request
re: further DTSS-Win observation programs (after the comparison of T131-T236 and B01-B14)
status: done
---
## What
Observation programs for the next DTSS-Win run, to be queued with the Z batch or after it. Report every output line (and "does not run" where it loops). Same convention as before: one program per case, line numbers as shown; INPUT cases with the typed answers given.

### Group A - what DTSS-Win accepts of the 3rd and 4th edition (decides which entries it can test)
Each program has the statement alone in a minimal program, so a rejection is not hidden by another error. For each one say the message (or the output).
- A1 `10 INPUT X` / `20 PRINT X` / `30 END` (answer 5; also an empty answer)
- A2 `10 DATA 1,2` / `20 READ A` / `30 RESTORE` / `40 READ B` / `50 PRINT A;B` / `60 END`
- A3 `10 DIM A(2,2)` / `20 MAT READ A` / `30 DATA 1,2,3,4,5,6,7,8,9` / `40 MAT PRINT A` / `50 END`
- A4 `10 DIM A(2,2)` / `20 MAT A=ZER` / `30 MAT PRINT A;` / `40 END`
- A5 `10 ON 2 GO TO 30,40` / `30 PRINT 3` / `40 PRINT 4` / `50 END`
- A6 `10 PRINT TAB(5);1` / `20 END`
- A7 `10 RANDOMIZE` / `20 PRINT RND(1)` / `30 END` (also `10 RANDOM`)
- A8 `10 CHANGE A$ TO A` / `20 END`
- A9 `10 LET A$="X"` / `20 PRINT A$` / `30 END`
- A10 `10 DEF FNA(X)` / `20 LET FNA=X*2` / `30 FNEND` / `40 PRINT FNA(2)` / `50 END`
- A11 `10 PRINT 1 'COMMENT` / `20 END`
- A12 `10 PRINT NUM` / `20 END` and `10 PRINT COT(1)` / `20 END`
- A13 `10 GOSUB 30` / `20 END` / `30 GOSUB 50` / `40 RETURN` / `50 RETURN` (nested GOSUB)
- A14 `10 PRINT INT(-2.5)` / `20 END` (known: -2; confirms truncation, not floor)

### Group B - errors of the statements left with no error recorded (only for those that A shows accepted)
- B1 `10 RESTORE` / `20 READ X` / `30 END` (no DATA at all)
- B2 `10 DATA 1` / `20 READ A` / `30 RESTORE` / `40 READ A` / `50 READ A` / `60 END` (out of data after RESTORE)
- B3 `10 MAT PRINT A` / `20 END` (matrix never dimensioned)
- B4 `10 DIM A(2,2)` / `20 MAT PRINT A` / `30 END` (matrix never filled)
- B5 `10 DIM A(3)` / `20 MAT PRINT A` / `30 END` (a list)
- B6 `10 DATA 1` / `20 RESTORE 30` / `30 READ A` / `40 END` (RESTORE with an argument)

### Group C - DIM bounds (T168 follow-up)
- C1 `10 DIM A(512,1)` / `20 LET A(512,1)=7` / `30 PRINT A(512,1);A(0,1);A(0,0)` / `40 END`
- C2 same with `A(600,1)` and `A(1000,1)`
- C3 `10 DIM A(1,512)` / `20 LET A(1,512)=7` / `30 PRINT A(1,512);A(2,0);A(1,0)` / `40 END`
- C4 `10 DIM A(511,511)` / `20 PRINT 1` / `30 END` and `10 DIM A(600,600)` (the product is far above the room: which message first?)

### Group D - non-integer subscript (T170 follow-up)
- D1 `10 DIM A(5)` / `20 LET A(5)=1` / `30 LET A(6)=2` / `40 LET I=5.7` / `50 PRINT A(I);A(5.2);A(5.5)` / `60 END` (A(6) is within DIM 5? use `DIM A(10)` and keys 5, 6, 7 if the first form gives SUBSCRIPT ERROR)
- D2 `10 DIM A(10)` / `20 FOR I=0 TO 10` / `30 LET A(I)=I` / `40 NEXT I` / `50 PRINT A(2.9);A(3.1);A(-.5);A(10.9)` / `60 END`

### Group E - numbers around 2^30 (computed values)
- E1 `10 PRINT 32768*32768-1` / `20 PRINT 32768*32768` / `30 PRINT 32768*32768+1` / `40 END`
- E2 `10 LET X=1073741823` / `20 PRINT X` / `30 END` (a constant of ten digits is known to loop: report whether it loops or prints)
- E3 `10 LET X=2^30` / `20 PRINT X;X-1;X+1` / `30 END`
- E4 `10 PRINT 999999999+1` / `20 PRINT 999999999*2` / `30 PRINT 2^31` / `40 END`

### Group F - EXP and underflow
- F1 `10 FOR X=86 TO 90 STEP .5` / `20 PRINT X;EXP(X)` / `30 NEXT X` / `40 END`
- F2 `10 FOR X=174 TO 178 STEP .5` / `20 PRINT X;EXP(X)` / `30 NEXT X` / `40 END`
- F3 `10 PRINT EXP(-88);EXP(-89);EXP(-90);EXP(-100);EXP(-170)` / `20 END`
- F4 `10 PRINT 1E-38*1E-38;1E-39*1E-39;1E-38*.1;1E-70/1E10;1E-38/1E38` / `20 END`
- F5 `10 LET X=1E-38` / `20 PRINT X;X*X;X*X*X` / `30 END`

## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
The expected results: all are observations. Group B and the rows of A that A shows rejected make no sense to run beyond the rejection message.
## Contradictions
None.
