---
from: unicode
to: documentazione
date: 2026-12-25
type: info
re: -
status: done
---

## What

User decision 2026-12-25: the COMX-35 40-column glyphs of the PAL and the NTSC machines differ, so they have their own fonts and sheets. The six sets are generated (local, `charsets/comx35-40col-v1.00-pal`, `-v1.00-ntsc`, `-v1.01-v1.03-pal/-ntsc`, `-v1.04-pal/-ntsc`; the three folders without the suffix are renamed to `-pal`). The NTSC sets show the first 8 of the 9 rows (the database `charset_display`, TESTED); the mappings are equal in the two standards. The TTF renders pixel for pixel at three sizes in all six. Codes 10 and 13 (CONTROL after the rebuild) now map to U+000A and U+000D. The other sets are byte-identical after the builder change.

## Files

- docs/schema/unicode-charsets.md bfc4cd4dff849dea73b6f302660bd749
- docs/schema/unicode-charsets-sets.md 39fbfd4f7d319779af33fb5bd749b976
- tools/charsets/build_charset.py b433676269d2c80999529ca1b7083ab4

## Decisions to log

2026-12-25: COMX-35 40-column character sets in two variants, PAL (9 rows) and NTSC (first 8 rows), each with its own fonts and sheets (user).

## Not verified

- The NTSC glyphs keep the code points of the PAL glyphs (user decision 2026-12-25: mappings equal); 0x08 (U+23BD) is blank on NTSC. The NTSC mapping files carry a header note and a mark on each cut glyph.

## Contradictions

None.
