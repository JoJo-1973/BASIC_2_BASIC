---
from: comx35
to: test
date: 2026-12-19
type: request
re: -
status: done
---

## What
Which key types the character of code 64 (`$40`, the solid block that the manual and the screen show for `@`) on the COMX-35 keyboard? The manual (ver 2, A.2, printed p. 136) shows only a small block in the column "Key pressed" for code 64, with no key name; the user thinks it is [[SHIFT + 0]]. Please press, on the Emma 02 (V1.00), [[SHIFT + 0]] (zero) and [[SHIFT + O]] (letter) and every key that could give it, in direct mode, and for each show what appears (`PRINT ASC("<key>")` or `10 A=KEY` and read the code if the key can be read). Report the key combination that gives 64. Also check that `LET B=@01F3` can be typed with that key.

## Files (md5)
None.

## Decisions to log
None.

## Not verified
Everything: the key is not stated in any source read.

## Contradictions
None.
