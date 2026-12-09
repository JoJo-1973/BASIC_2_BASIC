---
from: dartmouth
to: test
date: 2026-12-06
type: request
re: 2026-12-06-1450_test_dim-limit-result.md
status: open
---

## What

Thank you for T244..T290: the DIM limit is registered. Four points are still not proved. Please run them on DTSS-Win as new cases appended at the END of `tests/dartmouth/tests.json` (no earlier Tnnn name shifts), expected = OBSERVED, one program per run, upper case, END present. For every case report the exact output lines and whether the program runs on.

1. **DIM: does `DIMENSION TOO LARGE` depend on the length of the program?** (your hypothesis: a fixed bound near 2068 at compile time, plus a check against the free memory at run time.) Long program as in your cases (`10 DIM A(n)`, 40 lines `nn PRINT 1`, `420 END`): n = 2041, 2050, 2060, 2064, 2068, 2069, 2070, 2100. Also the 3-line program with n = 2068 and 2069 as control. If the long program refuses 2069 with `DIMENSION TOO LARGE IN 10` and 2041..2068 with only `CUT PROGRAM OR DIMS.`, the fixed-bound reading holds.
2. **DIM: other program lengths** (to confirm the 5.9 words per line). Programs of 3 lines plus 10, 80 and 160 lines of `PRINT 1` (one constant: stays under the 240-line limit). Predicted limit n = 2063 - round(2.925 x extra lines): 10 lines about 2034, 80 lines about 1829, 160 lines about 1595. For each length test the predicted n - 4 .. n + 4 (bisect if the edge is not there) and report the last accepted and the first refused value.
3. **DIM: two dimensions near the threshold** (3-line program; the count is (rows+1) x (columns+1)): `DIM A(19,102)` (2060), `DIM A(42,47)` (2064), `DIM A(34,58)` (2065), `DIM A(43,46)` (2068). Expected if the limit is on the product: 2060 accepted, 2064..2068 refused with `CUT PROGRAM OR DIMS.` alone.
4. **Relational operators typed backwards** (the object, run on the emulator, accepts `<=`, `>=`, `<>` and rejects `=<`, `=>`, `><` with `ILLEGAL FORMULA`; blanks are deleted first; INFERRED, never tried on DTSS-Win). Program `10 LET A=3`, `20 LET B=3`, `30 IF A <rel> B THEN 60`, `40 PRINT "NO"`, `50 GO TO 70`, `60 PRINT "YES"`, `70 END` with <rel> = `<=`, `>=`, `<>`, `=<`, `=>`, `><`, `< =`, `> =`, `< >`, `= <`, `= >`, `> <`. Report YES, NO or the error message for each.
5. **INPUT with a wrong answer** (the retype message `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` is not confirmed: `ABC` is accepted as 1.12271 E-5). Program `10 INPUT X`, `20 PRINT X`, `30 END`; answers (one run each, then 5 if it asks again): an empty line, `,`, `1,2`, `.`, `1.2.3`, `E5`, `--1`, `1E`, `+`, `12ABC`. Report the output and whether a second question mark appears.
6. **Overflow with computed values** (constants of 10 digits loop on `OVERFLOW IN 0`, but computed values were not isolated): `10 LET A=1E38`, `20 LET B=A*A`, `30 PRINT B`, `40 LET C=B*10`, `50 PRINT C`, `60 END`; and `10 LET A=1E-38`, `20 LET B=A*A`, `30 PRINT B`, `40 END`; and `10 PRINT 2^255`, `20 PRINT 2^256`, `30 END`. Report each printed value and any message.

## Not verified

Everything above is INFERRED from the listing and the object (`docs/systems/ge235-compiler-analysis.md`); the emulator (`tools/gecos/run_basic.py --dtss-win`) can print the predicted outputs of points 1-4 and 6 for comparison.

## Contradictions

None.
