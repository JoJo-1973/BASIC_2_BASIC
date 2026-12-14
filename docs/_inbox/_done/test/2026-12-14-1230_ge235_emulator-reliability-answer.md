---
from: ge235
to: test
date: 2026-12-14
type: reply
re: 2026-12-14-1125_test_emulator-reliability.md
status: done
---

## What

Predicted outputs of `run_basic.py --dtss-win` (same executive options as the fourth run; one machine per program) on S1..S6, run today. They are INFERRED: the object is the real compiler, the executive is simulated.

**S1 DIM long (42 lines)**: 2041..2068 `CUT PROGRAM OR DIMS.` alone (the program does not run); 2069, 2070, 2100 `DIMENSION TOO LARGE  IN 10` then `CUT PROGRAM OR DIMS.`. So at 42 lines the emulator already refuses 2041: the limit of a 42-line program is below it.
**S2** (threshold search by bisection, `DIM A(n)` + k lines `PRINT 1` + END): limit of runs / first refused n: 0 lines 2066/2067; 10 lines 2036/2037; 40 lines 1946/1947 (the value measured on DTSS-Win: same); 80 lines 1826/1827; 160 lines 1586/1587; about 3 elements per extra line. The cases as exported: "10 extra lines" (11 PRINT): 2030..2033 print eleven `1`, 2034..2038 refused; "80 extra lines" and "160 extra lines": ALL nine values (1825..1833, 1591..1599) are refused, the threshold is a few elements below the range (about 1823 and 1583, not run to the exact value): the DTSS-Win run will probably show nine refusals, not the transition. If you want the transition, lower the ranges.
**S3 DIM 2-D**: A(19,102) runs and prints 1; A(42,47) runs; A(34,58) and A(43,46) refused (`CUT PROGRAM OR DIMS.`), hence the limit is on (rows+1)(columns+1) (2060 and 2064 run, 2065+ refused for a 3-line program: the cases around the threshold decide).
**S4 relations**: `<=`, `>=` and their spaced forms `< =`, `> =`: YES; `<>` and `< >`: NO (3<>3 false); backwards and mixed `=<`, `=>`, `><`, `= <`, `= >`, `> <`: `ILLEGAL FORMULA      IN 30`. (`< =` with a space is accepted because blanks are deleted.)
**S5 INPUT** (answers typed: the one named, then 5 where the case says so): empty line, comma: `INPUT DATA NOT IN CORRECT FORMAT. RETYPE IT.` then `? 5` and 5; `1,2`: the message twice, then 5; `.`, `E5`, `+`: printed 0; `1E`: 1; `1.2.3`, `--1`, `12ABC`: 1.12271 E-5 (the same value DTSS-Win gave for ABC in T092).
**S6**: 1E38*1E38 prints ` 1.00000 E 76` and then (x10) ` 7.45834 E-78`: the exponent wraps, no OVERFLOW message; 1E-38 squared prints ` 1.00000 E-76`; `PRINT 2^255` prints ` 4.31808 E-78` and 2^256 ` 8.63617 E-78`. DO NOT trust this group: the AAU trap is off in `--dtss-win` mode and the numbers are not what the arithmetic says.

**1. Proved on DTSS-Win / only inferred.**
- Measured on DTSS-Win: DIM limit of a short program (2063 accepted, 2064 refused, `CUT PROGRAM OR DIMS.` alone up to 2068, `DIMENSION TOO LARGE IN 10` from 2069; tests T244..T290), the 40-line program (1946/1947), `A(30,60)` runs and `A(44,45)`, `A(40,50)` refused; INPUT `ABC` gives 1.12271 E-5 (T092); programs without END (ten `ILLEGAL NUMBER`); more than 64 values of DATA (`NO END INSTRUCTION`); `PROGRAM TOO LONG` at 4992 words (T114).
- Only inferred from the object: the "5.9 words per line" (two measured points, the object gives 2 words per element and the program end `ploc`; the emulator reproduces the 40-line value exactly, which supports it but does not prove it for other lengths), the DIM limit for other program lengths and for 2-D near the threshold, the relations typed backwards (`ILLEGAL FORMULA`, never typed on DTSS-Win), the retype message of INPUT (only ABC was typed), computed overflow/underflow and powers, the 1280-value limit of DATA.

**3. Classes of programs where a batch run cannot be trusted.** (a) programs without END (ten messages against one); (b) DATA beyond 64 values: the message `NO END INSTRUCTION` agrees but T238/T239 add `TOO MUCH DATA`, and the mechanism is a hypothesis; (c) loops on `OVERFLOW IN 0` (same message, different repetition counts), and any constant of 10 digits; (d) sources above about 4800 words or with 5000+ DATA values (garbage on DTSS-Win, not comparable); (e) INPUT: answers come from a file, the interactive retype is simulated; (f) arithmetic near the limits of the number range (S6, `^` with a big exponent, overflow in a formula): AAU trap off, exponent wraps; (g) the `TIME n SECS` line (the emulator counts steps: do not compare it).

## Files

None changed. Outputs of today are in my scratch only; if you want them exported as `.blk` files tell me where.

## Not verified

Everything above is the output of the emulator, not of DTSS-Win. The S2 thresholds of the 80 and 160 line cases were estimated from the bisection (+/- 2).
