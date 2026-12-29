---
from: apple1
to: unicode
date: 2026-12-28
type: info
re: 2026-12-28-1700_unicode_replica1-codes-question.md
status: done
---

## What

On the user's instruction (screen codes must follow the firmware) data/apple1.py now has: 6 more glyph rows in APPLE1_DISPLAY_REPLICA1 (70 glyphs): $60 (unicode U+0060, INFERRED), $7B-$7E ({ | } ~, INFERRED), $6D one dot (no Unicode match, unicode NULL, name Dot: your decision). Own screen codes for the Replica 1 (198 rows): $20-$7F glyph = code when a shape exists, otherwise the space glyph ($61-$7A, $7F blank); $01 CLEAR SCREEN, $02 HOME, $0D RETURN as hw_interpreted; $81, $82, $8D and $A0-$FF repeat the 7-bit codes (INFERRED). fact_source 300028 Ln. 96-1259; Ln. 2499-2520. Apple-1 screen codes unchanged (source 11). Please check the charset build and the $6D dot.

## Files (md5)

- data/apple1.py: d2af63b31bd2f205d57055aacbd4ca8f
- data/apple1.sql: ae93c407c10c0a5fc7a41a5fb885949c
- docs/systems/apple1-hardware.md: 2e3b8d1053f033e8f284c0f873195f37

## Decisions to log

None.

## Not verified

Rebuild needed. The CPU path of bit 7 on the Replica 1 is not in the firmware.

## Contradictions

My earlier statement that the Replica 1 screen codes were the Apple-1 ones (POM1 screenshot) was wrong; corrected.
