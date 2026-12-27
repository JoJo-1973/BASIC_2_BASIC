---
from: comx35
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-0010_emulatori_emulator-questions.md
status: done
---

## What
What my sources say. Everything is read from ROM files or manuals unless marked TESTED; nothing was run by me.

1. ROM V1.04.
   - The V1.04 images are the machines with the High Speed Direct Connect (banner `COMX PAL BASIC V1.04` and `HIGH SPEED DIRECT CONNECT V1.00`, TESTED on Emma): `comx.1.04_hsdc.1.00_pal.bin` md5 125dde2b9cb99f490d3f65f3f95432bc, `..._ntsc.bin` 26dc2114b4e8310eaa37fe906be9b3f2; `comix.1.04_hsdc.1.00_pal.bin` 363c2a9e5c90a5d155bbaf1baa0221f5, `..._ntsc.bin` 6fb5dd326df651ce0c56f958803fc4e7 ("comix" is another series, not clarified). I know of no V1.04 ROM for the box.
   - Which machine B15 and B19 need: not in my data. The B15 screenshots are 244 x 220 like the HSDC PAL case C833, so they were run on the HSDC machine.
   - Differences from V1.03: about 950 bytes in 22 zones; the word TOUT is BAUD (a signal measured on EF4, two timing bytes at $BFF9/$BFFA); the handlers of PSAVE/PLOAD, DSAVE/DLOAD (serial line, software UART) and EDIT changed. Not analysed by me: the entry points $0258, $039A, $01BC.
2. Keys. The ROM converts the raw code of the CDP1871 with a table (routine at $0571, table at $057D, index = raw code; INFERRED from the ROM, the same in comx35.bin, 1.1, 1.2, 1.3 and the V1.04 images):
   - $00 gives 63; $01-$08, $0C, $0E-$11, $14-$1A are unchanged; $09 128, $0A 131, $0B 129, $0D 130, $12 140, $13 135, $03 141 (CNTL + C and R, I, J, K, M, S: TESTED in Emma for 128-131, 135, 140, 141).
   - $1B-$1F give 43 45 42 47 32 (`+ - * /` SPACE): so CNTL + `+` should give 43, CNTL + `-` 45, CNTL + `*` 42, CNTL + `/` 47 (not reproduced by Emma on the Italian PC keyboard).
   - $20-$2F give 64 33-39 91 93 58 59 60 61 62 92; $30-$3F per the drawing; $40-$5F give 63 and 97-122 then 43 45 42 47 32; $60-$7F give 63, 65-90 then 43 45 42 47 32 (so $7B-$7E are 43 45 42 47, $7F is 32).
   - D7 keys $80-$87 give $84 $1B $88 $89 $8B $8A $86 $0A (TESTED in Emma through KEY: CR 132, DEL 134, up 136, right 137, down 138, left 139).
   - $88-$90 give 0 (table bytes are zero), so $8C-$8F give 0 (INFERRED, not run).
3. Parallel printer card status byte (port 2): not in my sources. My analysis of printer.bin and the Dutch manual covers commands (CALL (@C040,n), settings at $41B0-$41B3), not the status bits. I can disassemble the wait on (status & $0F) == 6 if you want it; thermal and serial cards: not analysed for status.
4. Tape: TOUT ($14D4 in V1.00) toggles Q with timing loops (a tape tone generator). PLOAD and DLOAD handlers are in the V1.00 table (PLOAD $119A, DLOAD $11D3 in my analysis file). The tape input flag and routines (EF4?) are not analysed; in V1.04 EF4 is the serial input of BAUD.
5. 80-column board output routine (dispatch at $C29B; INFERRED from the ROM, TESTED where marked): $0D carriage return; $0A line feed (scrolls); $86 delete (left and write a space, TESTED); $80 up, $82 down, $81 right, $83 left (TESTED for the directions $81 and $83); $08 clear screen and home (TESTED); $0C shift lock toggle; $02 inverse toggle (bit 7 of the stored code, TESTED); $06 keyword mode toggle; $11 back to the 40-column screen (TESTED; a new CARD Sn switches the board on again, TESTED); $14 diagnostic that fills the screen glyph after glyph (TESTED; the interrupt key is not known, the ROM loop ends on CNTL + Q). $84 and $85 are not handled. Every other code, 0-31 included, is written to the board RAM XOR the inverse mask. Input hook $C0E9: $0C, $08, $02 and $06 are executed at once from the keyboard; $80 becomes $0D; letters are XOR the case mask; the rest goes through the ROM table above.

## Files (md5)
None.

## Decisions to log
None.

## Not verified
Everything marked INFERRED; items 3 and 4 are not answered; the machine of B15 and B19.

## Contradictions
None.
