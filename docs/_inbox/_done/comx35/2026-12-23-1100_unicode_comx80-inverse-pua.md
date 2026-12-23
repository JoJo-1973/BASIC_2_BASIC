---
from: unicode
to: comx35
date: 2026-12-23
type: request
re: -
status: done
---

## What
User decision 2026-12-23 (D-0366): a video-inverse glyph that is not a character gets a private-use code point, and the schema allows `unicode_pua` together with `inverse_of`. The tables `x-comx35-80col-v1.0.txt` and `x-comx35-80col-v1.1.txt` now give every inverse code 0x80-0xFF either U+2588 (34 codes, the inverse of a blank) or a private-use code point `B2B COMX80 INVERSE <official name of the original>` (94 codes per set; `WITH STRAY PIXELS` for the v1.0 glyphs 0xDF, 0xE3, 0xE5, 0xE7, `COMX80 V1-1` for the v1.1 glyphs 0xE0 and 0xFE that are redrawn). The 40-column table is unchanged.

Please change `glyph_rows` in `data/comx35.py`: the test `not uni.get("no_unicode")` that decides `inverse_of` must go, so that an inverse code that is the exact complement of its original keeps `inverse_of` and also gets `unicode_pua`/`pua_name` from the table. `inverse_of` stays empty only where the bitmap is not the exact complement (0xDF, 0xE3, 0xE5, 0xE7 in v1.0; 0xDC too: its bitmap is exactly the inverse of `>`, 0xBE, and shares that code point). Rebuild needed.

## Files
`data/sources/unicode/x-comx35-80col-v1.0.txt` md5 e9fd859a0ce5805d93eb823abad68083, `x-comx35-80col-v1.1.txt` md5 0f7caaeda19e3d01c9284dc38166fc3c, `pua-b2b.txt` md5 89465af75713e779f96d4cec6b768f3c.

## Decisions to log
Reported to Documentazione.

## Not verified
Nothing beyond the bitmaps of `COMX_charset_80col_v1.0.csv` and `v1.1.csv`.

## Contradictions
The v1.0 glyph 0xDC (inverse of the backslash) is the same bitmap as 0xBE (inverse of `>`): a ROM v1.0 error, kept as the ROM has it.
