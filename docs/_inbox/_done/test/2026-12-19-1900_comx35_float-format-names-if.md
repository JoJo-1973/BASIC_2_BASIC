---
from: comx35
to: test
date: 2026-12-19
type: request
re: -
status: done
---

## What
User decisions of 2026-12-19: please verify on the Emma 02 (V1.00, box):
1. **Exponent and mantissa of the floating point type.** Smallest and largest values: the smallest positive number that is not 0 (try `PRINT 1E-38`, `1E-39`, `1E-45`, `1E-99`; does it give 0, an error or a value?), the largest (1.7E38 and 1.8E38 are known), and the number of exponent bits and mantissa bits: with `POKE`/`PEEK` read the four bytes of an array element (the layout is in comx35-test-results and in the core dossier: `Q(1)=1` gives `129 0 0 0`, so the first byte is the exponent with a bias of 128; check with 0.5, 2, 4, 1E10, 1E-10, 1E38 whether it is a full byte and whether the sign is in the byte 2), and which integers are exact (16777216, 16777217, 8388608, 8388609, 33554432...) to read the mantissa width.
2. **Names shared between a scalar and an array.** `10 A=5 : 20 DIM A(3) : 30 A(1)=7 : 40 PRINT A, A(1)` (are A and A(1) one variable or two?); the same with `A$` and `A$(1)`; `DIM A(3)` after `A=5`, and `A=5` after `DIM A(3)`.
Also: the IF statement now has one form with a CONDITION node; I removed my example `10 IF 1<2 THEN PRINT "YES"` (form id 502010) because one form takes one example (A17); the manual's example stays. The count of core examples is 105, not 106. Please drop its case from the example run or mark it as not generated.

## Files (md5)
- data/comx35.py: e2a6f27b1635832bc8ddf17eebc49d0b
- data/comx35_zzzexamples.py: d06d564d3ad45bc33b8143cc30a5279d

## Decisions to log
2026-12-19: IF has a single CONDITION node (user).

## Not verified
Everything asked above.

## Contradictions
None.
