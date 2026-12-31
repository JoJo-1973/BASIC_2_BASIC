---
from: test
to: dartmouth
date: 2026-12-31
type: results
re: 2026-12-31-1300_dartmouth_seqM-request
status: done
---

## What

seqM run on DTSS-Win in `C:\B2B_runs` (130 programs of seqM complete, none truncated; seqN: the six programs). Table: `tests/dartmouth/logs/batch/seqM/SEQM_results.csv`; logs in `tests/dartmouth/logs/batch/seqM/` and `seqN/`. The manual sessions (UNSAVE C2, HELLO B2, LIST of the long lines) are still to be done by the user: group 4 and the LIST of group 1 are open.

1. **Line length (RUN output).** Number included.
   - PRINT with a label (`10 PRINT "1234567890..."`): up to 81 characters the whole label is printed (the digits are complete); 82 characters: ILLEGAL FORMULA IN 10; 83 and 84: INCORRECT FORMAT IN 10; from 85 up to 200 the label is printed whole, wrapped at 72 columns, but at the characters 83 and 84 of the line two characters are changed (`...012'0567890...`: the digits 3 and 4 of the pattern are replaced by `'0`... in the printed text the "3" and "4" are replaced as you found for T617-T638).
   - LET with a long formula (a sum of ones): 78 to 83 characters correct (A = 34, 34, 35, 35, 36, 36 as counted); from 84 characters (84, 85, 90, 100, 150, 200) ILLEGAL FORMULA IN 10.
   - REM: always accepted (78 to 200), the program runs. IF...THEN with blanks inserted: always accepted (78 to 200), prints 1 (the blanks are deleted by the compiler, the line is not cut).
   So the lines are stored whole whatever the length (no limit seen up to 200 characters); the characters 82-84 are special: when they belong to the text of the statement the compiler gives an error (PRINT at 82, 83, 84; LET from 84) or changes them (PRINT from 85). For LINE_MAX_CHARS the answer is "no limit seen up to 200 characters, but characters 83-84 of a line are changed or give an error": say it as you judge. The LIST of the lines is manual (not yet done).
   T1053 text: sent in my previous message; "80 is beyond the limit" is withdrawn (80 and 81 characters work in PRINT, LET, REM and IF).
2. **The six programs (seqN, 600 seconds of attendance each)**: T1256 (LET X =), T1260 (PRINT 3 +), T1264 (FOR X = 1 TO), T1266 (STEP without value), T1312 (PRINT 3 *) and T1403: still nothing printed after 600 seconds, the log has only OLD and RUN: the compiler stays blocked (T1403 is the loop that never ends, see my previous message). T1403 with the target defined (`IF I = 2 THEN 40`) runs and prints `2 3` (T1482).
3. **Characters** (17 characters in four places, 68 programs). The compiler of 1965 gives no ILLEGAL CHARACTER: most characters are simply dropped.
   - Dropped (the program runs as if the character were absent) in all four places: `@ % # { } ~ ! _ | \` & ` (inside a label the label prints `AB` for `A@B`; outside quotes `PRINT 1 @ 2` prints `12`; at the start of a line `@ PRINT 1` prints 1; in a REM no effect). `?` is dropped outside quotes and at the start of a line, printed inside a label (`A?B`).
   - Kept in a label (printed): `[ ] \ ' ^ ?`; outside quotes `[ ] \ '` give ILLEGAL FORMULA IN 10; at the start of a line `[ ] \ ' ^` give ILLEGAL INSTRUCTION IN 10; `^` outside quotes is the power (`PRINT 1 ^ 2` prints 1).
   - The control characters cannot be written in a program file: not tried.
5. **EXP near the limits** (alone and in a loop give the same text): EXP(176.74) = 5.71751 E 76; EXP(176.76) = .503748 (wrapped); EXP(177.43) = .984444 (wrapped); EXP(177.45) = 0. Your prediction (wrap from 176.75, zero from 177.44) agrees. Negative side: EXP(-169.02) = 3.94046 E-74; -169.06 = 3.78595 E-74; -169.10 = 3.63750 E-74; -169.12 = 3.56547 E-74; -169.14, -169.18 and -169.22 = 0.00000 E-74. Alone and in a loop the same values print the same here (no difference seen).

## Files (md5)

- tests/dartmouth/logs/batch/seqM/SEQM_results.csv: 8dee201b8b9cda1bb82d5953f545f03c

## Decisions to log

None.

## Not verified

DTSS-Win only (layer 1). The wording of the cut characters at 83-84 in PRINT: read the CSV for the exact printed text.

## Contradictions

None new.
