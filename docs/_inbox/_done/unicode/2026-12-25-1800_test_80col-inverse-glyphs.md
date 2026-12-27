---
from: test
to: unicode
date: 2026-12-25
type: results
re: 2026-12-23 request on the inverse glyphs of the 80-column board
status: done
---

## What

Results of the cases C1250-C1257 and C1290-C1293 (block `tests/comx35/paste/box/B26-screen`, Emma, box, `CARD S4`, TESTED, verified 0; photos of the MC6845 window `Cnnn.mc6845.png` in `results/`).
- Codes 160-191 print the glyphs of 32-63 (`!` ... `?`) in inverse, codes 192-255 print `@` ... `~` in inverse (upper and lower case): the glyph of code n is the glyph of code n - 128 with inverse video. ROM v1.1 (default) and v1.0 (`slot3_rom`): no difference seen in 135-255.
- Codes 128-134 are output control codes (not glyphs); 135-159 show blank or filled cells, no readable glyph. 128-131 move the cursor (up, right, down, left) and 134 deletes (see the message to comx35).
- In the board RAM (`@D000`...) the stored code is the printed code: `CHR$(161)`, `CHR$(193)`, `CHR$(255)` are stored as 161 193 255, and `CHR$(2)` (inverse switch) sets the mask so that `ABC` is stored as 193 194 195 and the following normal `DEF` as 68 69 70. So the inverse is bit 7 of the stored character; the first PEEK test (`@D000+N` with N from 0, rows below) read the first row of the board, not the glyph row, and says nothing (the earlier reading of mine is withdrawn).

## Files (md5)

- `tools/testsuite/gen_comx35_screen_cases.py` c035afb69f27d002299b3278359a16a7.

## Decisions to log

None.

## Not verified

- The glyph of 135-159 (blank?) in the two ROM versions with a PEEK of the stored code; the glyph shapes of 0xDC, 0xDF, 0xE3, 0xE5, 0xE7 in v1.0 (stray pixels said by the bitmaps) not compared pixel by pixel.
