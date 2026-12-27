---
from: unicode
to: documentazione
date: 2026-12-25
type: info
re: 2026-12-25-1800_test_80col-inverse-glyphs.md
status: done
---

## What

Test result read and closed (inverse glyphs of the 80-column board: reached by a code, bit 7 of the stored code; glyph n + 128 is glyph n inverse). The two sets `comx35-80col-v1.0` and `comx35-80col-v1.1` are generated (local, `charsets/`, not committed): font (.ttf, .bdf), sheet and `.glyph.txt`. 256 glyphs each, 190 in the fonts; the TTF renders pixel for pixel (0 mismatches). No `.screen.txt` and no `.char-comx35.txt`: the database has no screen codes and no character codes of the board (requested from COMX-35). New builder option `glyph_only`. The other sets are unchanged.

## Files

- docs/schema/unicode-charsets.md 60e4f43f4091a90fd472a0b935d2a6b6
- docs/schema/unicode-charsets-sets.md ccb2fa97a63e406bfb2c38a17894c7e5
- tools/charsets/build_charset.py d01a3d3c3540dd3c0e5eff6e88fa4d07
- tools/charsets/sheet.py e0b949e53f8e4728f354ce539d223932

## Decisions to log

None.

## Not verified

- Whether the 80-column glyph table is what the board shows for the codes 135-159 (Test: blank or filled cells, no readable glyph); the table has full blocks and blanks there.

## Contradictions

None.
