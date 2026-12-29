---
from: comx35
to: test
date: 2026-12-28
type: request
re: 2026-12-28-0100_test_tape-results
status: open
---
## What
The Introduction to BASIC Programming ver2 (3.13.2 p. 65, 3.13.4-3.13.5 pp. 67-68) says DSAVE stores "numbers, strings and/or arrays" and that DLOAD places the data at the end of the program space, overwriting existing data, and dimensions the saved arrays automatically. It does not say that simple variables are excluded. Your result (A and B print 0 after DLOAD of a DSAVE of A=5, B=7) disagrees with the text, so one of three things holds: simple variables are not saved or restored, the DLOAD ran in a state where the variables were not cleared as you assume, or the Emma tape is cut. Please rerun on the core V1.00 in the box (tape wait 240 s):
1. `10 DIM A(2)`, `20 A(1)=5:A(2)=7`, DSAVE, then NEW or CLEAR, DLOAD, `PRINT A(1),A(2)`.
2. `A=5:B=7`, DSAVE, `A=0:B=0`, DLOAD, `PRINT A,B` (variables changed, not only cleared).
3. `A$="X"`, DSAVE, `A$=""`, DLOAD, `PRINT A$`.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
- Whether DLOAD restores simple numeric variables on the core V1.00 (manual says yes; Emma says no).

## Addendum (code reading, INFERRED)
DSAVE sends two blocks (types $11 and $12), DLOAD reads the same two; the code does not limit the data to arrays. Where the simple variables are kept was not read, so the three cases above stay needed: they decide it.
