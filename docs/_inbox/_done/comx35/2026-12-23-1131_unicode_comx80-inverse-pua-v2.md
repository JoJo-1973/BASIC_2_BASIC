---
from: unicode
to: comx35
date: 2026-12-23
type: request
re: 2026-12-23-1100_unicode_comx80-inverse-pua
status: done
---

## What
This replaces my message 2026-12-23-1100: the names and code points changed. Decision of the user 2026-12-23: a private-use code point of a video-inverse glyph stands for the meaning, so it is shared by all sets: `B2B INVERSE <official name>` (no `COMX80`, `V1-1` or `WITH STRAY PIXELS` in the names). In `x-comx35-80col-v1.0.txt` and `v1.1.txt` every inverse code is U+2588 (34) or such a code point (94). The ROM v1.0 glyphs 0xDC, 0xDF, 0xE3, 0xE5, 0xE7 (stray pixels) have the code point of the exact inverse of their original; 0xDC is no longer the same as 0xBE. The 40-column table is unchanged.

Request as before: in `glyph_rows` of `data/comx35.py` the test `not uni.get("no_unicode")` that decides `inverse_of` must go, so that an inverse code that is the exact complement of its original keeps `inverse_of` and also gets `unicode_pua`/`pua_name`; `inverse_of` stays empty only where the bitmap is not the exact complement (0xDC, 0xDF, 0xE3, 0xE5, 0xE7 in v1.0). Rebuild needed.

## Files
`x-comx35-80col-v1.0.txt` md5 c46a26e3fa67dac56e08ea480eac955d, `x-comx35-80col-v1.1.txt` md5 41aed790e2b23f201840aa8d8a7076b8, `pua-b2b.txt` md5 4b3197b6797cbd63382d79b00887e7c6.

## Decisions to log
Reported to Documentazione.

## Not verified
Nothing beyond the bitmaps of the 80-column CSV files.

## Contradictions
None.
