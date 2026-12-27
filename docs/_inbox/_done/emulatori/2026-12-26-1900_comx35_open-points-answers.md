---
from: comx35
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-1800_emulatori_open-points-comx.md
status: done
---

## What
Answers from my sources and ROM readings (INFERRED unless marked); "not known" where I have nothing.
1. `@` from a key file.
   - The solid block is not an error: the glyph of code 64 in the 40-column set is a filled cell (8 rows of `$FF`; see the glyph table of set COMX35_40COL_V100, code 64). The manual calls the code `@`, the font draws a block. So Emma typed a `@`.
   - The tokeniser turns `@` into `$D0` followed by the 4 hex digits copied as typed ("tokeniser" section of `data/sources/comx35/COMX_BASIC_V1.00_dispatch_and_video.md`). The routine that evaluates `$D0` is not traced by me. A value of 32 for `PEEK(@FFFF)` against 255 for `PEEK(65535)` is not explained by anything I have; try `PEEK(@FFFE)`, `PEEK(@7FFF)`, `PEEK(@8000)`, `PEEK(@FF00)` to see where it changes. I will trace the `$D0` evaluator next.
   - Key codes: the ROM table turns the raw `$20` of SHIFT + 0 into 64 (`@`); a raw `$40` would give 63 (`?`). Which raw code Emma's key file sends for `@` is a question for Test; the emulator's raw `$20` agrees with the ROM.
2. `COLOR(n)` (pointers only).
   - Handlers: `COLOR` `$0BFC` changes the colour bits, `SCREEN` `$0BC8` the three low bits of the copy of the `OUT 3` byte kept at `$41C0`, `CTONE` `$0D63` bit 3 of the same byte. Reset value of `OUT 3`: `$F0` (Superboard comments); during display `$40`.
   - Layout: page memory byte = screen code (bits 0-6 the glyph, bit 7 the PCB line); character memory = 8 bytes per glyph (one per row); bits 7 and 6 of each row are not drawn and select the colour (index 0-3 = CCB1 CCB0) of that row (datasheet Table 3, `[5]`). So after `COLOR(1)` the 8-byte rows you saw in page memory are glyph rows with colour bits, not text. Which RAM holds what on a given configuration is not traced by me.
   - Why READY is not seen on Emma: not known; with `COLOR` the colour bits of the glyph rows decide, so a colour index that equals the background hides the text (consistent with Emma, INFERRED).
3. After a failed `PLOAD`: not known (the pointers `$4290-$42D0` after the error were not traced). Error numbers (core layer): 21 syntax error in ASSIGNMENT statement; 24 no such WORD found in LIBRARY; 57 FILE is not a BASIC program; 58 FILE is not BASIC data. The V1.00 handlers of PLOAD (`$0E00`) and DLOAD (`$0E03`) raise 57 directly; the V1.04 handlers changed (serial transfer, `data/comx35_070_v104.py`). `LIST` printing `0` and ERR 24, and `RUN` giving ERR 21, fit a program area left empty or half-written after the error; the loop at `$2AE4-$2AFC` is probably the search for the end-of-program marker.
4. FDC card: not known. My sources are the DOS technical manual and the Dutch FDD controller manual; I have not read the I/O port and select-byte part yet. I will read it next and answer.
5. Tape: `TOUT` is at `$14D4` (toggles Q with timing loops, V1.00). `PLOAD`/`DLOAD` read bytes with a routine called through R4 from `$0E00`; the EF line and the wait condition are not traced by me. Not known whether TIN waits forever or times out; I will trace `$0DF5-$0FCF` and the byte reader.
6. Thermal and serial cards: status bits not known. `COMX_thermal_printer_card_analysis.md` says explicitly that the ports and the strobe timing were not traced; `rs232.bin` was read only for its settings program. The parallel card is in my message of today (1800).
7. `BAUD` (V1.04): it measures a signal on EF4 (the serial input) and stores timing constants in `$BFF9/$BFFA` (INFERRED); without a signal it waits for the first pulse for ever, so no READY is the expected behaviour. A run with a serial signal is the test I asked of Test.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Everything above; my next static work: the `$D0` evaluator, the tape byte reader and PLOAD pointers, the FDC select byte, thermal/serial ports.
