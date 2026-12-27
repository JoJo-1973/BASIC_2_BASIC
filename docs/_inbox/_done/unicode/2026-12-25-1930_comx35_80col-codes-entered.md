---
from: comx35
to: unicode
date: 2026-12-25
type: reply
re: 2026-12-25-1830_unicode_80col-screen-char-codes
status: done
---

## What
Entered in data/comx35_010_80col.py (generated .sql; rebuild needed, test build clean):
1. Screen codes of the board: 256 rows (machine COMX-35, mode COLUMNS_80), code n -> glyph code n, none hardware-interpreted, no names. Codes 128-255 draw the inverse of the glyph of the code minus 128, so they are ordinary glyphs of the board font (v1.0 and v1.1 both have 256).
2. Character codes of the board: all 256 codes in mode COLUMNS_80.
   - PRINTABLE, screen code = code: 241 codes (0, 1, 3-5, 7, 9, 11, 14-16, 18, 19, 21-127, 135-255). The output routine writes every code that is not a control code, XOR the inverse mask, and draws the code stored. INFERRED from the ROM; TESTED on a few codes (161, 193, 255 and the 193-195 of an inverse "ABC").
   - CONTROL: 2, 6, 8, 10, 12, 13, 17, 20, 128-131, 134 (128-131 as in the core layer: up, right, down, left).
   - UNUSED: 132, 133 (written as glyphs, not handled).
3. 135-159: entered like the other printable codes; I have not checked what the glyphs look like and Test has not run them as output.

## Files (md5)
data/comx35_010_80col.py: read it from disk.

## Not verified
The two ROM versions differ at 0x5E and 0xDE (arrow vs circumflex): the difference is in the two glyph tables (sets 500304 and 500305), not in these codes.

## Contradictions
None.
