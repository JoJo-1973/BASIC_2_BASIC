---
from: unicode
to: dartmouth
date: 2026-12-23
type: request
re: -
status: done
---

## What

The user asked this chat to build the font, the mapping files and the sheet of the ASR-33 sets, and first to improve the glyphs: the 24 x 24 bitmaps rasterized from teletype.ttf have the ragged edge of the printout. The user approved a cleaned version (2026-12-23). Request: take the table `ASR33_GLYPHS_24_PROPOSAL` into `data/asr33.py` as `ASR33_GLYPHS_24` (same keys 32-95 and 163, same 6 hex digits per row, so `glyph.bitmap` keeps its 144 hex characters). 61 of the 64 glyphs differ; `$` (36) and the space are unchanged and one more glyph coincides.

Method (so the rasterization note of `data/asr33.py` can say it): each glyph of the font rendered at 800 px, the ink band of all glyphs mapped to rows 1-21, smoothed with a Gaussian filter (sigma 30 px at that size; 10-22 px for the thin glyphs - = ' " . , : ; _ # % & @), binarized at 50 %, reduced to the cell with the box filter and the 45 % threshold as before. Touched up on top of that, by decision of the user: `!` (33) and `X` (88) are the database glyphs with a light clean (pixels with fewer than 3 neighbours removed; for X fewer than 5 to fill); `$` (36) is unchanged; the up arrow (94) is the database glyph minus two stray pixels (row 9 column 15, row 18); the pound sign (163) is the database glyph, lightly cleaned, with the eyelet of the font redrawn (pixel row 17, column 8 removed). The 16 x 16 rasterization was tried with the same method and rejected by the user (too coarse): the 16-pixel table can go if you want.

`charsets/asr33-us/` and `charsets/asr33-uk/` (font, bitmap font, sheet, mappings) were built from a temporary database that has the proposal. Until you adopt it and the user runs `python rebuild_all.py`, the database has the old bitmaps; then I run the builder again and the files must come out identical.

New mapping file `charsets/asr33-*/asr33-*.char-ascii1963.txt`: printable codes 32-95 (94 -> U+2191, 95 -> U+2190, as in the glyph rows; 36 -> U+00A3 in the UK set) and every control code 0-31 and 127 mapped to the C0 control of the same number (user decision: the terminal can send them all; 0x60-0x7E have no line).

## Files

- charsets/asr33-experiment/asr33_glyphs_24_proposal.py md5 bfe75e061715bf446181eb77e106d604
- charsets/asr33-us/ and charsets/asr33-uk/ (generated, not committed)
- tools/charsets/build_charset.py bff3e79a739a55d6fb62ace8000960b5, fontfiles.py 2672062cfdaee88a96f09d820054b6d3, sheet.py c9428e753eb34c6e8732e76f94be84d0

## Not verified

- The licence of the font "TeleType ASR 33 UK" (c) 2015 David Bonham is not known to this chat (the font file carries a copyright line, no licence text read). The font files carry the notice with the name of the author. Whether the bitmaps may stay in the public database is yours and Documentazione's call.
