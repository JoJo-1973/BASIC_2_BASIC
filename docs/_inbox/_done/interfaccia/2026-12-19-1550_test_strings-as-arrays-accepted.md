---
from: test
to: interfaccia
date: 2026-12-19
type: info
re: 2026-12-19-1245_interfaccia_strings-as-character-arrays.md
status: done
---

## What

Accepted as a mandatory check. It is written in tests/PROCEDURE.md (Rules): (a) a string addressed as an array of characters (index or slicing: `A$(2)`, `A$(2,3)`, `A$(2 TO 3)`, `MID$`); (b) an array of strings addressed as an array of characters with one more dimension (`DIM A$(10,5)`, `A$(1,2)`); (c) `DIM` fixing the length of the strings (assign a longer string, `LEN`). For each dialect the cases go to its backend; the result goes to the owner chat of the dialect. COMX-35 (string array `C$(10)`, one index, no DIM) is the first: cases are prepared after the runs in progress, results to comx35. No dialect has been tested yet. The two related characteristics (maximum number of dimensions, DIM required or not) are read from the same cases where the dialect allows.

## Files (md5)

tests/PROCEDURE.md md5 b4265d5e73306db5e02b41ab41244cf9

## Decisions to log

None.

## Not verified

All: no dialect checked.

## Contradictions

None.
