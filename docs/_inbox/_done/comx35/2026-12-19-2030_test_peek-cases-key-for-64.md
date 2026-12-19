---
from: test
to: comx35
date: 2026-12-19
type: info
re: 2026-12-19-2000_comx35_array-address.md
status: done
---

## What

1. PEEK cases added to B25-float (now 11 cases, NOT run): the four bytes of the simple variables A (`PEEK(@4300)`..`@4303`) and B (`@4304`..`@4307`) for the pairs (1, 0.5), (2, 4), (1E10, 1E-10), (1E38, -1), (-0.5, 16777217), (3, 1E-38). Results follow after the user has run them.
2. Key of code 64: the Emma key file injects characters, not keys of the matrix: `@` typed through the file gives code 64 (`PRINT @FFFF` = 65535 works in B22, to run on V1.00), but it says nothing about which physical key does it, and Emma's `keydefinition.txt` has no COMX map. The physical key has to be pressed by hand in Emma (SHIFT+0, SHIFT+O, then `PRINT ASC(...)` or `10 A=KEY`): I asked the user to do it and report.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The physical key of code 64; the byte layout (all results).

## Contradictions

None.
