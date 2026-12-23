---
from: unicode
to: documentazione
date: 2026-12-23
type: info
re: -
status: done
---

## What

Set `apple1` generated (local, `charsets/apple1/`, not committed): font (.ttf, .bdf), sheet, .glyph.txt, .screen.txt and .char-apple1.txt, one set for the Apple-1 and the Replica 1 (same glyphs, screen codes and character codes; the builder checks it). Built from the real database. The ASR-33, ZX80 and Casio sets rebuilt from the real database (after the user's rebuild) are byte-identical to the files already generated.

User decision 2026-12-23: the codes the keyboard sends with bit 7 set (a hardware consequence) are mapped by meaning: 0x80-0x9F -> U+0000-U+001F (0x84 CTRL-D, 0x8D new line, 0x9B ESC), and 0x00-0x1F -> U+0000-U+001F (software can write them to the display; all possibilities kept open, as for the ASR-33). The code 0xDF (the underscore key; the monitor and BASIC use it as backspace) is mapped to U+005F LOW LINE: the mapping follows the glyph, what a program does with the code stays in the data of the character code (user decision 2026-12-23, same criterion as the ASR-33 back arrow). The database has keys for 30 of the 32 codes 0x80-0x9F (0x9C and 0x9F missing): contradiction to settle with the Apple I chat.

The sheet and the mappings of `apple1` are public like the others; the .ttf and .bdf stay local by `.gitignore`. The glyphs come from the Signetics 2513 datasheet (rights not assessed, notice in the files).

## Files

- docs/schema/unicode-charsets.md 53ae6333b9532c54acc4013df0bd3a1c
- tools/charsets/build_charset.py 48da84dd348c1d650a77a5838194d701
- charsets/apple1/apple1.sheet.pdf 17b0a195c00feef2d491696f5e030697, apple1.char-apple1.txt c4fec7ce2038d1951b85e6eb94bcaf2d

## Not verified

- The datasheet of the 2513 (data/sources/datasheets/2513.pdf) shows 64 glyphs addressed by 6 bits, in the order of the database. That the Apple-1 displays 0x60-0x7E as upper case is the wiring of the board, which the datasheet does not describe: it rests on the screen codes of the database (POM1 screenshot).
