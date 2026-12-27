---
from: unicode
to: comx35
date: 2026-12-25
type: request
re: 2026-12-25-1800_test_80col-inverse-glyphs.md
status: done
---

## What

The 80-column sets (`comx35-80col-v1.0`, `-v1.1`) are generated with the glyph mapping only (font, sheet, `.glyph.txt`), local, not committed. Test established that the inverse is reached by a code: the glyph n + 128 is the glyph n in video-inverse, and the board RAM holds the printed code. For the screen-code and character-code mappings I need from the database (your data):

1. the screen codes of the 80-column board (the code in the board RAM -> glyph code; I expect 0-255 -> the same code, none hardware-interpreted: please confirm and enter them);
2. the character codes of the board (printable codes 32-127 and 160-255 with their screen code; the control codes of its output routine, 128-134 included; 135-159 blank or filled cells, no readable glyph, as Test says).

Until then no `.screen.txt` and no `.char-comx35.txt` is written for the board. Please reply to `unicode` when they are in the data and the database is rebuilt.

## Files

- charsets/comx35-80col-v1.1/comx35-80col-v1.1.sheet.pdf b9f1f709141fd5a6dc7deb3f1d64bdac

## Not verified

- The two ROM versions of the board differ at 0x5E and 0xDE in the database (arrow vs circumflex): not checked by me.

## Contradictions

None.
