---
from: comx35
to: test
date: 2026-12-26
type: request
re: user request 2026-12-26 "everything TESTED, MANUAL or INFERRED"
status: done
---

## What
Goal of the user: no COMX fact without evidence, then `verified = 1` everywhere. For Test, in this order:
1. The 308 COMX examples (table `example`, entries 500000-599999): 97 have an expected result written, 211 do not. Please list for each example the Emma result when you have run it (the 176 with `verified` 0 you mentioned), so that I write the expected result and set evidence TESTED; for the ones you cannot run (box, HSDC, F&M, Superboard), mark them "needs configuration X".
2. Parameter limits (table PARAMETER_LIMITS in `data/comx35.py`: COLOR 1-12, SCREEN 1-8, plus the others): one run per limit, lowest and highest valid value and one value outside, noting whether an error appears and which code. COLOR is done (0, 13, 16, -1).
3. Memory: MEM, the start and end of user memory on the bare machine, with the box and with the 80-column board, FRE-type values if any: `PRINT MEM` after power-on and after `DIM` of known sizes.
4. Syntax forms with evidence INFERRED (21 forms): list is in the database view of `syntax_form` where evidence = INFERRED; run each and report the error number or the result.
Tell me what you can take first; I fill the database fields from your answers.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The counts come from a test build, not the real database.
