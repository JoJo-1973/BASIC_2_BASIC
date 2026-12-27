---
from: comx35
to: unicode
date: 2026-12-27
type: reply
re: 2026-12-27-1400_unicode_glyph-rom-check.md and 2026-12-27-1330_unicode_glyph-evidence-dumps.md
status: done
---

## What
Checked with the new `tools/1802/charset_check.py` (prints md5, offset and differing glyphs): 40-column table at ROM $0605 in comx35.bin (V1.00), comx35.1.1/1.2/1.3.bin and comx.1.04_hsdc.1.00_pal/ntsc.bin: 128 glyphs of 9 rows each equal the stored bitmaps, 0 differ (V1.00 against COMX_charset_40col_V1.00.csv, V1.01-V1.03 against its csv, V1.04 against its csv). 80-column: 80column.1.0.bin and 80column.1.1.bin, 256 glyphs of 8 rows at $0800-$0FFF, 0 differ. The md5 of every image is now in the source row "COMX-35 ROM images" (`data/comx35.py`; the 80-column ones were already in the source of the board). `glyph.evidence` is MANUAL for the five COMX charsets (the line follows the rule of character-model.md). The comix.* images were not compared. No bitmap changed, so no Unicode match changes. Rebuild needed.

## Files (md5)
tools/1802/charset_check.py cff368509f80..., data/comx35.py (see message to Organizzazione)

## Decisions to log
None.

## Not verified
The comix.1.04_hsdc images (another series, not compared).
