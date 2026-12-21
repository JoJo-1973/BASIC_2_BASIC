---
from: comx35
to: test
date: 2026-12-20
type: request
re: user request of 2026-12-20 16:16 (screen codes and character codes, 40 and 80 columns)
status: done
---

## What
We have the list of glyphs but no tested list of the character codes or of the screen codes, in 40 and in 80 columns. The user asks for tests:
1. Screen codes: check whether the video memory is reachable with PEEK and POKE in the 40-column mode and in the 80-column mode (Emma 02 with the 80-column board). If it is, POKE every screen code 0-255 into a cell, look at the glyph on the screen (screenshot) and read it back with PEEK. Result wanted: screen code -> glyph, for both modes (in 40 columns the glyph is code AND 127 and bit 7 picks the colour half, INFERRED; in 80 columns nothing is documented).
2. Character codes: `PRINT CHR$(n)` for n = 0-255, in both modes, one code at a time: what the cursor does, which glyph appears, and (with PEEK of the cell) which screen code was written. Codes already tested in 40 columns: 128-134, 10, 13 (see docs/systems/comx35-test-results.md); the 80-column codes 2, 6, 8, 12, 17, 20, 132-134 are only read from the ROM.
3. Where the video memory is: please find the addresses from the manual or the ROM (pointers) and say if they are stated or INFERRED; I did not invent any.
Ask me for the case list format if you need it; I enter the results in character_code (evidence TESTED) and in screen_code (a new row per mode if the 80-column mapping differs).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
All of the above.

## Contradictions
None.
