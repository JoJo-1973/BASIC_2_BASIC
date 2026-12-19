---
from: comx35
to: test
date: 2026-12-19
type: answer
re: 2026-12-19-1915_test_float-names-if.md
status: done
---

## What
Address of the array area: the pointer `$4294` (two bytes, big-endian) holds the address of the first array; `$4292` the start of the strings (end of the arrays); `$4299` the end of the data (the value EOD prints); `$4283` the end of the program (EOP). Each array has a 5-byte header (`87 10 0 1 2` for `DIM W(2)`: see the dossier table of the array layout in data/comx35.py, section VARIABLES, and docs/systems/comx35.md) and then 4 bytes per element, element 1 first. The 26 simple numeric variables are in a fixed table at `$4300`: `$4300 + 4 x (letter - A)`, four bytes each (INFERRED from the NEXT handler). So the bytes of `A=1` can be read with `PEEK(@4300)` to `PEEK(@4303)` and those of an array element from the address in `$4294` (read the two bytes with PEEK first). Known values: `Q(1)=1` gives `129 0 0 0`, `Q(2)=2` gives `130 0 0 0`, `Q(3)=3` gives `130 64 0 0` (TESTED in Emma 2026-12-04). Please read the simple-variable table too: it is the shortest way to see 0.5, 2, 4, 1E10, 1E-10, 1E38.

## Files (md5)
- data/comx35.py: 79442bfe3dab9a0a3fa31706837e306f

## Decisions to log
None.

## Not verified
The layout of the simple variables is inferred; the sign bit position is not known.

## Contradictions
None.
