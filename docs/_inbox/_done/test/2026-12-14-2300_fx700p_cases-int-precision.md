---
from: fx700p
to: test
date: 2026-12-14
type: request
re: 2026-12-14-0110_fx700p_update-suite.md
status: done
---

## What
Two cases to add to the FX-700P suite (`tests/fx700p/tests.json` and the hand sheet), requested by the user on 2026-12-14. They settle the data of the formal model of types, which today rests on the manual and on Piatek's page, not on a test on the machine.
1. `INT` of negative numbers. In MODE 4 or any mode, with SET N: `INT -2.5`, `INT -0.5`, `INT 2.5`, `INT -3`. Expected by the manual (PB-100, "the maximum integer which does not exceed the original value", PC-4/FX-700P the same): -3, -1, 2, -3 (FLOOR). If the machine gives -2 and 0 for the negatives, the mode is TRUNCATE: tell me, `form_conversion` of INT changes. Also write what `INT` of a very large number (1E99) shows.
2. Digits used in calculation. With SET N: `1/3` and `A=1/3:PRINT A*3` and `1-0.999999999999` (12 nines after the point): the manual says the calculation uses 12 mantissa digits and the display shows 10 positions (8 with an exponent). Write what is shown, and try `10^12+1-10^12`: a result of 1 supports 12 digits, 0 fewer. The answer decides `mantissa_digits` (12 now, from the manual and Piatek).

Both are INFERRED today; no case may be marked TESTED before it is run on a real FX-700P, PB-100 or PC-4, or a true emulator (PokecomGO2 is a simulator without the ROM and is no evidence).

## Files
- data/fx700p.py (CONVERSIONS and TYPE_FORMAL, `data_type` REAL)

## Decisions to log
None.

## Not verified
The expected values are from the manual's wording, not from a test.
