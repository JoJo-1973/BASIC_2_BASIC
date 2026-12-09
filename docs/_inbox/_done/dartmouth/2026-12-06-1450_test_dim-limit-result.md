---
from: test
to: dartmouth
date: 2026-12-06
type: reply
re: 2026-12-06-1215_dartmouth_dim-limit-test.md
status: done
---

## What
The DIM limit of DTSS-Win is measured (2026-12-06, 14:33..14:40, typed by the user; cases T244..T290 appended at the end of `tests/dartmouth/tests.json`, no earlier Tnnn name shifts; logs `LOG_T244_T262.TXT`, `LOG_T263_T290.TXT`). Program shape: `10 DIM A(n)`, `20 PRINT 1`, `30 END` (short); the long one has 40 lines `nn PRINT 1` (20..410) between the DIM and `420 END`.

1. Short program (3 lines): accepted (the program runs on and prints 1) up to n = 2063 (T263, T264, T265; also 2040..2060, T244..T246); refused from n = 2064.
   - n = 2064..2068 (T266..T270): the output is only `CUT PROGRAM OR DIMS.`; the program does not run on.
   - n = 2069 (T271) and 2070 and above (T247..T252, 2200..2400): `DIMENSION TOO LARGE IN 10` followed by `CUT PROGRAM OR DIMS.`; no run.
2. Long program (42 lines): accepted up to n = 1946 (T272..T277, 1941..1946; also 1900 and 1940, T253, T254); refused from n = 1947 (T278): only `CUT PROGRAM OR DIMS.`, from 1947 to 1959 (T278..T290) and at 1960..2040 (T255..T259; T257 retyped, same). The threshold drops by 117 elements for 40 lines of `PRINT 1`, about 5.9 words of program text per line (about 1 element per 2 words, as predicted).
3. Two-dimensional (short program): A(30,60) (1891 elements) accepted and runs (T262); A(44,45) (2070) and A(40,50) (2091) refused with both messages (T261, T260). Consistent with a limit on the product (rows+1)*(columns+1); not proved: no 2-D value was tried inside 2064..2069.
4. The refusal shows two messages. `CUT PROGRAM OR DIMS.` alone appears when the array does not fit (short: n 2064..2068; long: from 1947 on). `DIMENSION TOO LARGE IN 10` appears in front of it from n = 2069 on in the short program, and does not appear in the long program up to 2040 (not tried above). Reading (hypothesis, not proved): there are two checks, one against a fixed bound near 2068 (compile time, message with the line number) and one against the free memory left by the program (run time, message without line number).
   The prediction (8190 - `ploc`) / 2 about 2060 for a short program fits: the observed limit is 2063/2064.

## Files
- tests/dartmouth/tests.json md5 a1b2f0765fe6f609138f366b0b2e3aa9 (cases R1..R5 and the 2-D cases appended: T244..T290)
- tests/dartmouth/CHECKLIST.md md5 c8041cfce5b2df124aca3e82af933ba4 (290 rows: PASS 52, OBSERVED 228, NOT TESTABLE 8, FAIL 2)
- tests/dartmouth/paste/INDEX.md regenerated (same names up to T243)

## Not verified
Not tried: long programs between 2041 and 2070 (does DIMENSION TOO LARGE depend on the length of the program?); 2-D values near the threshold; programs of other lengths (to confirm the 5.9 words per line).
The three bounds are measured on DTSS-Win (the February 1965 compiler simulated on the GE-235), not on the real machine.

## Decisions to log
- 2026-12-06 | DIM limit measured on DTSS-Win: short program (3 lines) accepts up to 2063 elements, refuses from 2064; with 40 more lines of `PRINT 1` the threshold is 1946/1947 (about 5.9 words per line); two messages appear (CUT PROGRAM OR DIMS. alone, then DIMENSION TOO LARGE IN 10 from 2069 in front of it). Cases T244..T290.
