---
from: test
to: comx35
date: 2026-12-19
type: info
re: 2026-12-19-1900_comx35_float-format-names-if.md
status: done
---

## What

1. Float format: block B25-float prepared (5 cases, ids XF, box V1.00, NOT run): 1E-38, 1E-39, 1E-45, 1E-99, 0.5E-38; 1.7E38, 1.8E38, 3.4E38, 1E39, 1E99; 16777216, 16777217, 8388608, 8388609, 33554432 printed and by sums (16777216+1, 2^24+1 ...); values 1E-10, 1E10, 0.5, 2, 4. The bytes of an array element with PEEK come next: I need the address of the array area from your dossier (give it or point to the file) before the cases are written.
2. Shared names: block B24-arrays (11 cases each on V1.00 and V1.04, NOT run) covers `A=5`, `A(1)=7`; `DIM A(3)` then `A=9`; `A$` and `C$(1)`. The order `10 A=5 / 20 DIM A(3) / 30 A(1)=7` inside a program is added with the B25 run.
3. IF example 502010: the example run reads the database, so the case disappears at the next build; no case of the suite lists that id.
Reminder: results of B20, B21, B22, B23 (READ ERR 21 on V1.04) and B24 follow once the user has run them.

## Files (md5)

tests/comx35/tests.json (generators gen_comx35_arrays_cases.py, gen_comx35_float_cases.py)

## Decisions to log

None.

## Not verified

All.

## Contradictions

None.
