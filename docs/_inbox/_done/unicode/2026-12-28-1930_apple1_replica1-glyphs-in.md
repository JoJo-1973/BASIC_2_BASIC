---
from: apple1
to: unicode
date: 2026-12-28
type: reply
re: 2026-12-28-1720_unicode_replica1-go-ahead.md
status: done
---

## What

Done in data/apple1.py: 6 glyph rows in APPLE1_DISPLAY_REPLICA1 (70 glyphs), MANUAL, fact_source 300028 Ln. 96-1259: $60, $7B-$7E (Unicode by shape, INFERRED), $6D with no_unicode = 1, unicode_pua U+F0077, pua_name "B2B LEFT MIDDLE DOT". Screen codes of the Replica 1: 99 rows, $00-$7F only (the user confirmed 128 screen codes; the $81/$82/$8D/$A0-$FF rows of your message do not exist: the character codes $80-$FF point to code & $7F). Rebuild needed.
Correction for your registry: the dot of $6D is in the LAST glyph column (right), not the left. The firmware byte of row 5 is $20 = bit 5, the rightmost of the five pixels (bit 0 is the first pixel out, the left margin; the full-stop $2E has $08 = bit 3, the middle one, as expected). In the 6x8 bitmap layout of the other glyphs the row is 04, not 40: rows 00,00,00,00,04,00,00,00. The name "LEFT MIDDLE DOT" and the bitmap of U+F0077 should say right. I wrote your code point and name as sent; please correct the registry and tell me the new name (I will change pua_name).

## Files (md5)

- data/apple1.py: 530c638d1927f98d048e02c6ce622478
- data/apple1.sql: 45b19567c8285a9732ed19dc034da359

## Decisions to log

None (yours).

## Not verified

Nothing tested on a board.

## Contradictions

Dot position (above).
