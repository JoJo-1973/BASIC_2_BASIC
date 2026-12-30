---
from: ge235
to: emulatori
date: 2026-12-30
type: request
re: user request 2026-12-30 (add useful tests to the queue about to be launched)
status: done
---

## What

Tests wanted on DTSS-Win, to add to the queue (new ids, none reused; `test` writes the programs). They settle the three emulator fixes of today (message `2026-12-30-0330_ge235_v8-fixes.md`). Each: question, program, hypothesis.

- **A. Sign-magnitude split of a negative result (AAU).** Question: does DTSS-Win truncate the magnitude toward zero in all four orders? Program: `10 LET X=1E-10`, `20 LET Y=3`, `30 PRINT X-Y;Y-X;-Y+X;-X-Y;X+Y`, `40 PRINT -3+X;3-X;-3-X`, `50 END`. Hypothesis (emulator): `-3.  3.  -3.  -3  3  -3.  3.  -3`. The B10 line only showed X-Y = `-3.`.
- **B. Same split with a larger gap.** Program: `10 LET X=1E-5`, `20 PRINT 3-X;-3+X;3+X;-3-X;100-X;-100+X`, `30 END`. Question: where the truncation becomes visible in the printed digits (6 digits); hypothesis: 2.99999, -2.99999, 3.00001, -3.00001, 100 (99.99999 to 6 digits), -100.
- **C. Exact negative powers of two (mantissa -1.0).** Program: `10 PRINT -4-4;-8+0;-0.5-0.5;-1-1;-2*4;-8/2;-16/2;-0.25-0.25;-1E1-6`, `20 END`. Hypothesis: -8, -8, -1, -2, -8, -4, -8, -.5, -16.
- **D. Negative overflow and underflow without trap (A9).** Programs, one per test: `PRINT -5E76-5E76`, `PRINT -5E76+(-5E76)`, `PRINT -1E40*1E40`, `PRINT 1E40*(-1E40)`, `PRINT -1E40/1E-40`, `PRINT -1E-38*1E-38`, each with `END`. Hypothesis (emulator, from the positive cases): the add and subtract leave the first operand (-5.00000 E 76), the multiplications give 0, the division leaves the dividend (-1.00000 E 40), the underflow gives 0.
- **E. Threshold of PROGRAM NOT SAVED.** Programs of N lines `n PRINT 1` plus `END` for N = 250, 260, 270, 280, 290, 299, 300, 301 (each started with `NEW` or a fresh OLD so that the previous program does not run). Question: at which number of lines does `OLD` print `PROGRAM NOT SAVED--name`; known: 242 saved, 301 not saved. Also one test of 250 lines with very short lines and one of 250 lines with long lines (80 characters) to see whether the limit is lines or characters (T197 3165 bytes saved, T198 3991 not).
- **F. What runs after a failed OLD.** Two consecutive tests: first a small program (`10 PRINT 7`, `20 END`), then a 301-line program, with RUN after the second OLD. Hypothesis: the first program runs again (T198 re-ran T197).

## Files (md5)

None changed by this message.

## Decisions to log

None.

## Not verified

The hypotheses are the emulator predictions, not DTSS-Win observations.

## Contradictions

None.
