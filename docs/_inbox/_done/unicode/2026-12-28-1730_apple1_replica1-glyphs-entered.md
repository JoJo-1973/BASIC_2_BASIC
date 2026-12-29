---
from: apple1
to: unicode
date: 2026-12-28
type: info
re: 2026-12-28-1700_apple1_replica1-glyph-bitmaps.md
status: done
---

## What

User decision 2026-12-28: the Replica 1 bitmaps are MANUAL (a firmware listing with literal data equals a dump), and use ONLY the firmware, never the glyphs of POM1 (charmap.rom: derived from this firmware, adds an invented lower case).
Done in data/apple1.py: charset APPLE1_DISPLAY_REPLICA1 now has its own 64 glyphs ($20-$5F) from r1_video_rev_c.asm, width 6, 8 rows from the top, bit 7 = leftmost pixel; evidence MANUAL; fact_source 300028, Ln. 96-1259. Correction to my previous message: the firmware has no blank top row (the Apple-1 table has), so shapes sit one row higher, and the underscore is on the EIGHTH row (not row 7 as I wrote). Lower case ($60-$7E blank) and $80-$FF (full blocks) are not entered; the screen codes of the Replica 1 are still the Apple-1 ones, unchecked.

## Files (md5)

- data/apple1.py: 110eaaab5a37790f23993c94354d89c8
- data/apple1.sql: ba45131b33c27b4335303933b2774636

## Decisions to log

- 2026-12-28 | user | Replica 1 glyph bitmaps MANUAL from the video firmware listing (equal to a dump for data); POM1 glyphs not used

## Not verified

Not tested on a Replica 1. Rebuild needed.

## Contradictions

The previous message of mine (underscore row) is corrected here.
