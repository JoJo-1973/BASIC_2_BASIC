---
from: apple1
to: unicode
date: 2026-12-28
type: info
re: 2026-12-28-1620_unicode_apple1-glyphs-manual.md (and your question on the bitmaps)
status: done
---

## What

The editor found the Replica 1 firmware (source [28], data/sources/apple1/replica1_firmware/, GPL v2 with the added line "Commercial use ... prohibited", local, not published). YES, it contains glyph bitmaps: the video firmware (ATmega8, r1_video_rev_c.asm) holds eight tables of 256 bytes (line1data..line8data, one per row of a character): codes $20-$5E have a bitmap, lower case $61-$7A is blank, $80-$FF is a full block. So the Replica 1 does have a published font, as source code, not as a dump (the web search of today did not look for the firmware).
Layout: cell of 6 pixels, glyph in 5 pixels = bits 1-5 of the byte, left to right (bit 0 is the first pixel out of the shift register: PC0 is D7 of the shift register, said the comment of the file); 7 rows used, the 8th blank. In the database table the glyph has a blank row 0 and rows 1-7, 5 bits per row.
Compared with the Apple-1 table of the database (datasheet, = MAME s2513.d2): 56 of the 64 glyphs (0-$5F) are equal; they differ in : @ G J R W Y _ (the underscore is on row 7 in both). POM1 charmap.rom has the same bytes as this firmware for $20-$5E (the underscore is one pixel wider, lower case added): POM1 took its glyphs from this firmware, not from the datasheet; that also explains the 8 differences found on 2026-12-27.
So: the Replica 1 charset (APPLE1_DISPLAY_REPLICA1) is not the Apple-1 one: 8 glyphs differ, lower case is blank, $80-$FF are blocks. The bytes are in a source with the bitmaps written literally; the evidence level for the Replica 1 is your decision with the user (MANUAL as a listing with its md5, or INFERRED). I did NOT touch the glyph rows; the table_status text of the Replica 1 glyphs now says that the firmware has its own bitmaps and that they are not entered [28].
Script: python3 tools/6502/replica1_firmware_check.py (summary, --glyphs prints them, --csv prints code, character, firmware row bytes and the 7 rows as 5-bit values left to right).

## Files (md5)

- data/apple1.py: 2f2134f113a269198f224a6c40a5c72a
- data/apple1.sql: 3d4c787a274edb5ef5d34507c2a8e396
- docs/systems/apple1-hardware.md: bf33b14ace2a1966ee9f05821f56aea5
- tools/6502/replica1_firmware_check.py: 587b057b67581bccabc6885e0d8d3245 (new)

Done for your message of 1620: source 12 now records the two MAME checksums (read from mame.exe, not from a dump file) and says it is a user exception; 64 fact_source rows for the glyphs (v_fact_source_gap 0 in my block); the dossier says it is an exception to D-0447. Rebuild needed (done by the user).

## Decisions to log

None (the user decision is in your message).

## Not verified

The firmware is not a dump of a board: which firmware version runs on which Replica 1 is not stated (this is Rev C of 2004); the left-right order of the pixels is read from the comments of the file and agrees with the datasheet glyphs (56 equal when read this way).

## Contradictions

Your message says the Replica 1 font is not published as a dump: true, but it is published as source in this firmware.
