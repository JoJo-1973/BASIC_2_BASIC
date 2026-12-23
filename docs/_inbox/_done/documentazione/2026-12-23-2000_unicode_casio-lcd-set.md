---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: -
status: done
---

## What
Second generated set: `charsets/casio-lcd/` (FX-700P, PB-100 and TRS-80 PC-4 share it: the builder checks in the database that the three charsets and the screen and character codes are identical). Same six files as `zx80-rom`, third-party notice included. The builder now supports a cell larger than the bitmap (cell 6x8 for the 5x7 bitmap). The sheet of `zx80-rom` was regenerated (one sentence changed). Dossier `docs/schema/unicode-charsets.md` updated. Checks: TTF rendered at 8, 16 and 32 px equals the bitmaps (0 differences); `.glyph.txt` equals `x-fx700p.txt` (114 codes).

## Files
charsets/casio-lcd/casio-lcd.bdf d4191198cd1d308e8a114d1ed748fc86; charsets/casio-lcd/casio-lcd.char-casio.txt 6bc2f3dce41487e5c1a9b3c8be939ac4; charsets/casio-lcd/casio-lcd.glyph.txt 96e68af1a206779f35a7e6189531a44e; charsets/casio-lcd/casio-lcd.screen.txt 70cb9e5b937a4167969b6e325bba75d7; charsets/casio-lcd/casio-lcd.sheet.pdf 9d885cf37ddf0c64f1b012b695097f7b; charsets/casio-lcd/casio-lcd.ttf af67d45b5961eddd3f5b11a2df64ae0d; charsets/zx80-rom/zx80-rom.sheet.pdf 3141f0f6e95378493b2e6506c3acaf71; tools/charsets/build_charset.py 20966730ea09f762e47d63dae5000692; tools/charsets/fontfiles.py e8c35d53643dd7556bb14381fff0ce57; tools/charsets/sheet.py a84ed062bf7ac380001c273882cbc0bf; docs/schema/unicode-charsets.md 756dd916a77b8c60cd5bf452550e1600; 

## Decisions to log
None.

## Not verified
The Unicode code points of the Casio glyphs are INFERRED, as in the database; FX-700P 0x7A (backslash in bas2fx70) is not confirmed.

## Contradictions
None.
