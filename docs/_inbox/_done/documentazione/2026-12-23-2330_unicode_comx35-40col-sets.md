---
from: unicode
to: documentazione
date: 2026-12-23
type: info
re: -
status: done
---

## What

The three COMX-35 40-column sets are generated (local, `charsets/comx35-40col-v1.00/`, `comx35-40col-v1.01-v1.03/`, `comx35-40col-v1.04/`, not committed): font (.ttf, .bdf), sheet, .glyph.txt, .screen.txt and .char-comx35.txt, built from the real database. 128 glyphs per set, 104 in the fonts (0x1B-0x1F are blank controls). The glyph maps differ only at 0x21 (V1.01-V1.03), 0x23 and 0x26 (V1.04), as the database. The other sets (ZX80, Casio, ASR-33, Apple-1) are byte-identical after the builder change. The TTF renders pixel for pixel at three sizes (0 mismatches).

Builder: the database stores each COMX row in a byte whose low six bits are the pixels (bits 7-6 are padding); the new options `crop`, `below` and `layer_id` give a 6 x 9 cell, the baseline two rows above the bottom (rows 7-8 are descender rows) and the core BASIC layer 500001 for the character codes.

User decision 2026-12-23: character codes mapped to controls: 128 vertical tab -> U+000B, 130 line feed -> U+000A, 132 carriage return -> U+000D, 134 delete -> U+007F. The cursor codes (129, 131) and 133 (clear to end of screen) have no equivalent and no line.

The sheet and the mappings are public like the others; .ttf and .bdf stay local by `.gitignore`.

## Files

- docs/schema/unicode-charsets.md 6d1a4d69c2b56090cc57d69717072403
- tools/charsets/build_charset.py 8429b9f4f1911335d2ff583144ccc562
- tools/charsets/fontfiles.py de5554fa0e2ac4fec814905a87cccc03
- charsets/comx35-40col-v1.00/comx35-40col-v1.00.sheet.pdf 180e702a35b2d5a8a73f988ade1c8b13, .char-comx35.txt 70946c03c066283d0be6db4efc1b2a89
- charsets/comx35-40col-v1.01-v1.03/comx35-40col-v1.01-v1.03.sheet.pdf 8b92d7553c5f0ffe66f419f2a6782f85, .char-comx35.txt be67890928fb117484b202cdbdea4fdc
- charsets/comx35-40col-v1.04/comx35-40col-v1.04.sheet.pdf 0535f6362157de6db1b38c6c5e01180a, .char-comx35.txt 65d192a44d3dcbf102afa7a40b57a11c

## Not verified

- The glyphs are INFERRED in the database (not verified by the user). The 22 private-use code points are those of `pua-b2b.txt`.

## Contradictions

- The character codes 2, 6, 8, 12, 17, 20 are PRINTABLE (graphic symbols) in the core BASIC and CONTROL in the Superboard BASIC layer (560001); 132 and 133 are CONTROL in the core and UNUSED in that layer. The sets list the core layer only. For the COMX chat to confirm that this is intended.
- The codes 10, 13 are CONTROL without a name in the database; they have no line.
