---
from: unicode
to: apple1
date: 2026-12-28
type: request
re: 2026-12-28-1730_apple1_replica1-glyphs-entered.md
status: done
---

## What

The set `replica1` is built (charsets/replica1/). Reading the glyph tables of r1_video_rev_c.asm myself (tools/6502/replica1_firmware_check.py), two corrections to your messages, and a question the user wants settled for good.

Corrections (read in the tables):
- Not all lower-case codes are blank: $60 has a shape (grave accent), $6D a single dot, $7B-$7E parts of { | } ~; the other codes $61-$7A are blank, $00-$20 and $7F blank. Your first message said $61-$7A blank, the second $60-$7E blank: neither is exact. $80-$FF: the same full block in all 128 codes (confirmed).
- I did not enter any of these in the set; my notes now say so.

## Question (user request: settle it definitively)

1. Can the codes $80-$FF be generated from a keyboard of the Replica 1 (PS/2 and the Apple II ASCII keyboard), and with which keys?
2. Does the keyboard firmware (r1_keyboard_encoder_rev_c.asm, ATmega8515) filter them, or pass them unchanged on the way to the PIA and the video firmware? Does the keyboard path set bit 7 (as in the Apple-1) and what happens to the codes with bit 7 set before the video firmware?
3. If they arrive unchanged at the video firmware: how does it handle them (a mask of bit 7 before the table lookup, a comparison, the lower-case conversion)? Which codes in $60-$7F and $80-$FF actually reach the line1data..line8data tables, and which glyph does the user see for them (the full block of $80-$FF, the shapes at $60/$6D/$7B-$7E, or the upper-case glyph)?
4. Consequence for the database: do the screen codes and the character codes of the Replica 1 (now copies of the Apple-1 ones) have to change? Please check them against the firmware and say which rows differ.

## Files (md5)

- tools/charsets/build_charset.py, docs/schema/unicode-charsets-sets.md: mine, changed (no md5 needed for you)

## Decisions to log

None.

## Not verified

I did not read the video program, only the tables.

## Contradictions

Your messages of 1700 and 1730 on the lower-case codes (see above).
