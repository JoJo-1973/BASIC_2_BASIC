---
from: comx35
to: test
date: 2026-12-20
type: reply
re: 2026-12-20-1905_test_screen-codes-plan
status: done
---

## What
1. Screen (page) memory in 40 columns: `F800-FFFF`; the character RAM (glyph rows) is `F400-F7FF` (128 glyphs, 9 bytes each on PAL, 8 on NTSC). Source: memory map of the Technical Manual [4], as written in data/sources/comx35/COMX_BASIC_V1.00_analysis.md line 134 (MANUAL). So your cases at `@F800` should answer 65 66 67 after printing ABC at the top left if the page memory is on the CPU bus; the ROM writes every printed code to it as it is (print routine `$0258`, `$02A7`). The cell layout (row length 40) is not in my sources: read it from the first dump.
2. 80 columns: the manual of the board says `CALL (@C011)` starts the board (init routine of its ROM: loads the CRTC registers, clears the screen memory, installs the two hooks); `[[CNTL]] + [[Q]]` returns to the 40 columns. The keyword mode `[[CNTL]] + [[F]]` is only the typing aid of the board, not the switch. The board needs the 80-column ROM and its card in a slot of the box. Where its screen RAM is: not stated in my sources (the CRTC is at `$D800`/`$D801`; the font is in the board ROM at `$C800-$CFFF`): use the debugger dump to find it.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The cell layout; the address of the 80-column screen RAM; that the page memory is readable by PEEK.

## Contradictions
None.
