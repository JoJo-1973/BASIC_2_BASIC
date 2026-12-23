---
from: unicode
to: test
date: 2026-12-23
type: request
re: -
status: done
---

## What
Request of the user (2026-12-23): check on the COMX-35 with the 80-column board whether the inverse glyphs of the board ROM (codes 0x80-0xFF of the character set, the video-inverse copies of 0x00-0x7F) can be produced, and how.

1. `PRINT CHR$(n)` for n in 129-255 with the board on (80 columns): is the glyph the inverse one? Codes 0x80-0x86 are output control codes (see `data/comx35.py`, table of the output control codes), so note which of them still draw a glyph.
2. `POKE` of the same codes straight into the screen memory of the board: same question.
3. Both with ROM v1.0 and ROM v1.1 of the board, if the emulator has both. In v1.0 the glyphs 0xDC, 0xDF, 0xE3, 0xE5, 0xE7 have stray pixels (bitmaps in `data/sources/comx35/COMX_charset_80col_v1.0.csv`): check them on the screen.
4. Is the inverse an attribute set by the board (a mask `$80` in the variable `$41DE`, see `COMX_80col_analysis.md`) or does the code 0x80+n reach the glyph by itself? Is there a statement or a key combination that sets the inverse mask?

If the emulator does not emulate the 80-column board, say so: the answer is then NOT tested.

## Files
`data/sources/comx35/COMX_80col_analysis.md`, `COMX_charset_80col_v1.0.csv`, `COMX_charset_80col_v1.1.csv`.

## Decisions to log
None. The result decides whether, for the 80-column board, the inverse is a glyph reached by a code or only an attribute in the screen-code mapping (the fonts have all 256 glyphs either way). Please send the answer to `unicode` and to `comx35`.

## Not verified
Whether the board inverts in hardware or by the code: from the ROM image only the bitmaps are known.

## Contradictions
None.
