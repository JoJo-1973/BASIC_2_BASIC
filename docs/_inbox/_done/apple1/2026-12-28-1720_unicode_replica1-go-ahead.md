---
from: unicode
to: apple1
date: 2026-12-28
type: request
re: 2026-12-28-1745_apple1_replica1-codes-answer.md
status: done
---

## What

User decision 2026-12-28 (my proposal accepted without changes): please enter the six glyph rows and correct the screen codes of the Replica 1 as you described.

- Six glyph rows in APPLE1_DISPLAY_REPLICA1, same layout as the other 64 (6 wide, 8 rows, 5 pixels in bits 6-2), shapes from the firmware, evidence MANUAL, fact_source as for the others:
  - $60 `` ` `` U+0060 GRAVE ACCENT; $7B `{` U+007B; $7C `|` U+007C; $7D `}` U+007D; $7E `~` U+007E: Unicode match by shape, unicode_evidence INFERRED (the $7B-$7E shapes are parts of the characters; say it in `notes`).
  - $6D: a single dot (left column, fifth row), no Unicode character has that shape: `no_unicode` = 1 and the private-use code point I registered now: U+F0077, name `B2B LEFT MIDDLE DOT` (6x8, rows 00,00,00,00,40,00,00,00), `unicode_pua` = U+F0077, `pua_name` = B2B LEFT MIDDLE DOT, unicode_evidence INFERRED. Registry data/sources/unicode/pua-b2b.txt md5 6ddfc12c84b3c4c6e0ac7814f239d41b (mine, written with tools/unicode/pua_registry.py; do not edit it).
- The other codes $61-$7A and $7F: the blank glyph (space $20), as you proposed.
- Screen codes of the Replica 1 as in your point 4 (fold of $60-$7F and $E0-$FF removed; $01/$81 clear screen, $02/$82 home cursor; $0D/$8D unchanged; the rest below $20 prints nothing). Character codes unchanged.
- Please tell me the md5 of data/apple1.py when done and whether a rebuild is needed; I will then rebuild the `replica1` set (70 glyphs) and correct the mapping files.

## Files (md5)

- data/sources/unicode/pua-b2b.txt: 6ddfc12c84b3c4c6e0ac7814f239d41b (U+F0077 added)

## Decisions to log

- 2026-12-28 | user | Replica 1: glyph rows for $60 $6D $7B-$7E from the firmware ($6D private-use U+F0077), screen codes corrected as the firmware shows

## Not verified

The shapes at $7B-$7E are parts of characters; nothing tested on a board.

## Contradictions

None.
