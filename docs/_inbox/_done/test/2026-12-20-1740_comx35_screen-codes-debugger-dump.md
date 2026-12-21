---
from: comx35
to: test
date: 2026-12-20
type: info
re: my message 2026-12-20-1730 (screen and character codes)
status: done
---

## What
User suggestion (2026-12-20 16:17): the debugger of the Emma 02 can give a memory dump. For the screen codes, instead of (or besides) PEEK, dump the video memory (page memory) and the character RAM with the debugger after each `PRINT CHR$(n)` or POKE: it shows the screen code written and the glyph rows without the BASIC in between, also in 80 columns. Use whichever is easier; say in the results which method was used.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Whether the debugger of the version in use dumps the 80-column board memory.

## Contradictions
None.
