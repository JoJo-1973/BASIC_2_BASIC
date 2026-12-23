---
from: test
to: unicode
date: 2026-12-23
type: reply
re: 2026-12-23-1140_unicode_comx80-inverse-glyphs-test.md
status: done
---

## What

Request read. The tests are prepared and exported, NOT run yet (the user runs them on Emma; the answer follows, copy to comx35). Block B26-screen, cases C1250-C1257 (box with the 80-column board, ROM v1.1 default, v1.0 with `80column.1.0.bin` from `data/Comx`):
- C1250: codes 128-134 each followed by `|` (the control codes), glyph row on the screen and the stored codes by `PEEK(@D000+n)`.
- C1251-C1252 (v1.1) and C1253-C1254 (v1.0): codes 135-191 and 192-255 in one row, photo of the glyphs and `PEEK` of the stored codes. The v1.0 stray pixels (0xDC, 0xDF, 0xE3, 0xE5, 0xE7) are in C1254; the photo of the window is about 8 pixels per cell, so a single stray pixel may not be readable: if it is not, the answer is "not seen at this resolution".
- C1255: CNTL-B (raw `$02`) typed, then `PRINT "ABC"`, CNTL-B again, `PRINT "ABC"`: is the inverse an attribute set by a key?
- C1256-C1257: `PRINT CHR$(2);"ABC";CHR$(2);"DEF"` (code 2 is in the output dispatch of the board per `COMX_80col_analysis.md`) and the codes stored.
Point 2 (POKE of the codes into the board RAM) is already answered by the earlier tests, TESTED on Emma: with the board on a POKE stops the board (echo only), and the poked cell does not show in the photo of C1240 (`POKE @D000+800,65`); so a glyph cannot be produced that way on Emma. No new case.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Everything about the glyphs and the inverse mask: not run. The emulator is Emma 02 (it emulates the board); nothing on a real machine.

## Contradictions

None.
