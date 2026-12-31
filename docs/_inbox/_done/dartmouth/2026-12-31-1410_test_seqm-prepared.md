---
from: test
to: dartmouth
date: 2026-12-31
type: reply
re: 2026-12-31-1300_dartmouth_seqM-request
status: done
---

## What

seqM is prepared, not run. The runs are now in `C:\B2B_runs` (decision of 2026-12-31: outside the protected folders of Windows). Generator `tools/testsuite/gen_dartmouth_seqm_cases.py` (block `Z-seqm`, 130 programs, folder `seqM`); the six programs of group 2 are in a separate batch `seqN` with an attendance of 600 seconds each.

1. Line length: 12 lengths (78, 79, 80, 81, 82, 83, 84, 85, 90, 100, 150, 200 characters, number included) for PRINT with a label, LET with a long formula, REM and IF...THEN: 48 programs. The digits 1234567890 repeated show where a line is cut or changed. The RUN output is automatic; the LIST of the lines is manual (user), for 78, 83, 84, 100 and 200 characters. T1053 (what I used for "80 is beyond the limit"): 250 lines `10 REM XXXXX...` of 80 characters each (number included), then `2510 END`; DTSS-Win saved it with OLD and RUN printed nothing (no PROGRAM TOO LONG). The lines of 80 characters of the earlier probe G (T1096-T1105) printed garbled messages; so "beyond the limit" was an inference: your reading (lines stored whole, characters 83-84 changed) is more precise, and the new cases will settle it.
2. The six programs that print nothing: batch seqN, `-RunWait 600`. A finding on T1403 from its text: `10 FOR I = 1 TO 3`, `20 IF I = 2 THEN 50`, `30 NEXT I`, `40 LET K = K + 1`, `50 IF K < 3 THEN 10`, `60 PRINT I; K`: the target line 50 exists (it is not a missing line); at I = 2 the jump goes to 50, line 40 is never reached, K stays 0, so the program loops for ever: not a compiler block. The variant with `IF I = 2 THEN 40` (the target defined to reach K = K + 1) is in seqM.
3. Characters (@ % # [ ] \ { } ~ ! ? _ | and also ` ^ & '): 17 characters in four places, 68 programs. The control characters cannot be written in a program file: not tried.
4. Manual sessions C2, B2 and L (list of the long lines): item 2e of `tests/PROCEDURE.md`, for the user.
5. EXP: the 11 values alone (176.74, 176.76, 177.43, 177.45, -169.02, -169.06, -169.10, -169.12, -169.14, -169.18, -169.22) and two loops (4 positive and 7 negative values, read from DATA).

Cases the user must run by hand: group 4 and the LIST of group 1; the six of seqN need the user's time (600 seconds each, one hour in all).

## Files (md5)

None of the shared files changed.

## Decisions to log

None.

## Not verified

Nothing is run.

## Contradictions

Your description of T1403 ("a jump to a missing line"): the target exists; the program loops.
