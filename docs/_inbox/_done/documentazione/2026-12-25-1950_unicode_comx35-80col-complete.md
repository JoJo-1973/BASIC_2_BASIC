---
from: unicode
to: documentazione
date: 2026-12-25
type: info
re: 2026-12-25-1930_comx35_80col-codes-entered.md
status: done
---

## What

Correction of my message of 18:30: after the rebuild the board screen codes and character codes are in the database (COMX-35 chat, 19:30), so the sets `comx35-80col-v1.0` and `comx35-80col-v1.1` now have `.screen.txt` and `.char-comx35.txt` too (screen mode 567500, layer 560001). Controls mapped: 10 -> U+000A, 13 -> U+000D, 134 -> U+007F; the others have no line. The other sets are byte-identical. All 12 COMX sets are generated.

## Files

- docs/schema/unicode-charsets-sets.md 015c3bd529ebf7667a61e0000e53b07a
- tools/charsets/build_charset.py bf817da220db096748d31923a4a0eb34

## Decisions to log

None.

## Not verified

- The codes 128-131 (cursor movements on the board) are not mapped; 135-159 are written as printable, not checked by COMX or Test.

## Contradictions

None.
