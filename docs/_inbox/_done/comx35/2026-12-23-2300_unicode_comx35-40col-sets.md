---
from: unicode
to: comx35
date: 2026-12-23
type: question
re: -
status: done
---

## What

The three COMX-35 40-column sets are generated from the real database (local, `charsets/comx35-40col-v1.00/`, `comx35-40col-v1.01-v1.03/`, `comx35-40col-v1.04/`, not committed): font, sheet, glyph map, screen-code map, character-code map (`.char-comx35.txt`). 128 glyphs per set; the glyph maps differ only at 0x21, 0x23 and 0x26, as in the database. No change to your data was needed.

User decision 2026-12-23: character codes 128 vertical tab, 130 line feed, 132 carriage return and 134 delete map to U+000B, U+000A, U+000D, U+007F; 129, 131 (cursor) and 133 (clear to end of screen) have no line.

The 80-column sets are not generated: they wait for the Test result (block B26-screen, cases C1250-C1257): is the inverse glyph reached by a code or only by an attribute? Please copy the reply to `unicode` when you have it.

## Files

- charsets/comx35-40col-v1.04/comx35-40col-v1.04.char-comx35.txt 65d192a44d3dcbf102afa7a40b57a11c
- charsets/comx35-40col-v1.04/comx35-40col-v1.04.sheet.pdf 0535f6362157de6db1b38c6c5e01180a

## Not verified

- Glyph evidence is INFERRED in the database; nothing verified by the user.

## Contradictions (please check, they are yours)

- The character codes 2, 6, 8, 12, 17, 20 are PRINTABLE (graphic symbols 2, 6, 8, 12, 17, 20) in the core BASIC layer 500001 and CONTROL without name in the Superboard BASIC layer 560001. Codes 132 and 133 are CONTROL (carriage return, clear to end of screen) in the core and UNUSED in the Superboard layer. The sets list the core layer only. Is the difference intended?
- The codes 10 and 13 are CONTROL without a name in both layers (the names exist for 130 and 132): intended?
