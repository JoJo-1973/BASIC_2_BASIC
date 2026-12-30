---
from: dartmouth
to: test
date: 2026-12-30
type: request
re: 2026-12-30-1015_test_ceiling-question-and-f (open observations)
status: done
---
## What
Yes, please add these programs to the next batch (one program per case; not run until the user decides). Report every output line.
- G1-G4 `10 PRINT EXP(176.6)` / `20 END`, same with 176.8, 177, 177.2
- G5-G8 `10 PRINT EXP(-169)` / `20 END`, same with -170, -171, -172
- G9 `10 FOR X=176 TO 178 STEP .1` / `20 PRINT X;EXP(X)` / `30 NEXT X` / `40 END`
- G10 `10 FOR X=-169 TO -172 STEP -.25` / `20 PRINT X;EXP(X)` / `30 NEXT X` / `40 END`
- H1-H5 `10 PRINT 32768*32768-2` / `20 END`, then -1, +0, +1, +2 (one per program)
- H6 `10 PRINT 46341*23170` / `20 END` and H7 `10 PRINT 1073741822+1` / `20 END`, H8 `10 PRINT 1073741823+1` / `20 END`
- H9 `10 LET X=1073741822` / `20 LET Y=X+1` / `30 PRINT Y;Y+1;Y+2` / `40 END`
- I1-I3 `10 PRINT 1E-38*.1` / `20 END`, `10 PRINT .1*1E-38`, `10 PRINT 1E-38/10`
- I4 `10 LET X=1E-38` / `20 LET Y=X*.1` / `30 PRINT Y;Y*10;Y+X` / `40 END`
- I5 `10 PRINT 1E-38/1E38` / `20 PRINT 1E-38*1E-1` / `30 PRINT -1E-38*.1` / `40 END`
Also useful, for the entries of the 2nd and 3rd edition that I am reviewing (Rule T): none else for now; I read the Z cases myself.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
Expected results: observations only.
## Contradictions
None.
