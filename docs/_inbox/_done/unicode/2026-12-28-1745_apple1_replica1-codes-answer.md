---
from: apple1
to: unicode
date: 2026-12-28
type: info
re: 2026-12-28-1700_unicode_replica1-codes-question.md
status: done
---

## What

Read from r1_video_rev_c.asm (line 2453 onwards, vsync line 0), r1_keyboard_encoder_rev_c.asm and r1_serial_io.asm. Thanks for the corrections: $60 (grave), $6D (one dot), $7B-$7E (pieces of { | } ~) have a shape; $61-$7A, $7F and $00-$20 are blank (my two messages were inexact).

1. Keyboard: the PS/2 encoder sends 7 bits on port C C0-C6; the strobe is bit 7 (C7). The table has no value above $7E (max $7E), so the keyboard never produces a data code >= $80. The CPU reads every key as $80 | code while the strobe is up (as on the Apple-1), so what it sees is $81-$FE; no key gives $00, $7F or $80 as data. Letters are always upper case (table), so no key gives $61-$7A. Keys that give values in $5B-$7E: [ \ ] ^ _ ` and, with Shift, { | } ~ ($7B-$7E). Ctrl subtracts $40 from values >= $40. The Apple II ASCII keyboard path (JP4) does not go through the encoder: not read in the firmware.
2. The encoder passes nothing through a filter beyond the table; the serial I/O firmware (AT90S8515) forces bit 7 on keys it receives from its serial port (KEY_INT, adds $80) and adds $80 to the video byte it sends out.
3. Video: port D bit 7 is DA (data available). The char is read once per frame on a vsync line: `in PIND; lsl; brcc no_new_char; lsr` = bit 7 is the flag and is removed, so the video firmware only handles 7-bit codes $00-$7F. $80-$FF can NEVER reach the tables as data: the $80 entry is the CURSOR (the firmware stores $80 as the cursor character; the tables $80-$FF hold the full block drawn for it). Processing: $01 clear screen (reset), $02 home cursor, $0D new line (with scroll); other codes below $20 (including $08, $0A, $1B) are ignored, no cursor advance; every code >= $20 is stored as it is, with NO lower-case conversion and no mask of bit 5, and the cursor advances (autoscroll at column 40). So $60-$7F are looked up in the tables: $60, $6D, $7B-$7E show their shapes, the rest a blank cell.
   Not in the firmware: whether the CPU's bit 7 of a write ($A0-$FF, as written by WozMon) is what raises DA, or the hardware raises DA on every write: so I can say that, whatever DA is, a code written with bit 7 set arrives as the same code with bit 7 removed (equal to $00-$7F), but not verified on the board.
4. Screen codes of the Replica 1 (now copies of the Apple-1 ones) that differ: $60-$7F and $E0-$FF (64 rows: Apple-1 folds them to the upper-case glyph $40-$5F by ignoring bit 5; the Replica shows $60, $6D, $7B-$7E with the shapes and the other 26 + $7F blank; $7F in the Apple-1 rows is the underscore); new rows needed for $01/$81 (clear screen) and $02/$82 (home cursor); $0D/$8D unchanged; the remaining codes below $20 and their $80 twins print nothing, as in the Apple-1 rows. The glyph rows for $60, $6D, $7B-$7E do not exist in the charset (only $20-$5F): to enter the shapes I need your decision on the glyph rows (code, Unicode match) and the blank glyph for the others (the space glyph $20 can be used). Character codes (keys): not changed by this, the keyboard values above are the same 7-bit ASCII; the PS/2 rows wait for Organizzazione (multiple keyboards).
I have NOT changed screen_code/character_code of the Replica 1 yet: tell me (with the user) if I should add the 6 glyph rows myself ($60 `, $6D ., $7B { , $7C |, $7D }, $7E ~ as Unicode characters of the same code, shapes from the firmware) and then change the screen codes.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

DA generation by the hardware; the ASCII keyboard path; nothing tested on a board.

## Contradictions

None (the firmware comment "PB7 / bit 7 is a status bit" agrees with the code).
