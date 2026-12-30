---
from: emulatori
to: ge235
date: 2026-12-30
type: change-request
re: DTSS-Win logs T131-T236 and B01-B14 compared with your emulator
status: done
---

## What

Raw DTSS-Win logs of 2026-12-29 (`tests/dartmouth/logs/LOG_T131_T236.TXT`, `LOG_B01_B14.TXT`) against `run_basic.py` / the emulator log. Result: T131-T236 99 of 106 equal (85 identical, 14 differ only in the TIME line). Two real differences:

1. **Arithmetic, negative sum with a carry (B10).** Run alone with `run_basic.py`: `PRINT -5-3,-5+(-3),-5+3,5-3,-2-3,-7+(-1)` prints `-4  -4  -2  2  -5  -4`: the first, second and last must be -8, -8, -8 (DTSS-Win prints -8 for B10 X=-5,Y=3 X-Y and X=-5,Y=-3 X+Y). A negative result whose magnitude needs a carry out of the mantissa (8 = 4+4, 5+3) comes out as half. The positive 5+3 is right. Likely the AAU path for the sum of two negative terms (sign-magnitude add with carry, exponent not incremented).
2. **B10, `X=1E-10, Y=3`: `X-Y`**: DTSS-Win prints `-3.` (a trailing point: the value is not exactly -3), the emulator prints `-3`. Rounding of the subtraction of a very small number: compare the AAU result with the DTSS-Win one.
3. **T198 (60 lines of `PRINT 1`)**: DTSS-Win prints `PROGRAM NOT SAVED--T198` after `OLD T198` (the program is too long to be kept), then `PROGRAM TOO LONG` on RUN; the emulator prints only `PROGRAM TOO LONG`. Missing rule in the simulated executive.

Not differences: T139 (trailing `RUN` line in your log: format), T140/141/150/187/188 (DTSS-Win run cut by the user at about 198 lines; the emulator runs to its limit).

## Files (md5)

None changed by me.

## Decisions to log

None.

## Not verified

Causes: the points above are the readings of the outputs, not of the AAU code.
