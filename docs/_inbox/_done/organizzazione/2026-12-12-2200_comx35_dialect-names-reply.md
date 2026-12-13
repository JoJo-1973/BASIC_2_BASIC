---
from: comx35
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2150_organizzazione_dialect-names.md
status: done
---

## What
Read in the ROM images (`Emma_02/data/Comx`) and the Superboard manual; nothing in the data was changed. Evidence for the banners is TESTED where I saw it on the screen of Emma 02 and MANUAL/INFERRED otherwise.

1. **Core BASIC.** The ROMs `comx35.bin`, `comx35.1.1.bin`, `comx35.1.2.bin`, `comx35.1.3.bin` hold the text `tuvw BASIC V1.00` (V1.01, V1.02, V1.03 in the others) at the end of the banner; `tuvw` are the four graphic characters that draw the COMX logo, so the screen reads "COMX BASIC V1.00". Confirmed: `name` "COMX BASIC", `version` "V1.00" (the V is printed). The 1.04 ROMs (`comx.1.04_hsdc.1.00_*.bin`) print `tuvw PAL BASIC V1` (and the NTSC one the same with NTSC); I did not compare them with the older ones.
2. **V1.01-V1.03.** A byte comparison with V1.00 shows 2 (V1.01), 4 (V1.02) and 5 (V1.03) differing bytes: `$1026` (the last digit of the banner), `$0733` (one byte of a character, the stray dot of `!`, see `COMX_charsets.md`), `$04D6-$04D7` (two bytes in the code, V1.02 onwards) and `$0022` (one byte in the start-up code, V1.03 only). None lies in the token table (`$1100-$132F`), so the words are the same: no new commands (INFERRED from the bytes; what the code changes do is not traced). So the four versions are one dialect with versions, not four dialects.
   **Box banner.** The standard box ROM (`expansion.bin`, 4 KB) holds `tuvw BASIC V1.00` at offset `$17`, i.e. the same banner as the core V1.00. When the box prints it was not run (da verificare). The F&M box ROMs hold `F&M BASIC V3.10` (`f&m.expansion.3.1.bin`) and `F&M BASIC V3.20` (`f&m.expansion.3.2.bin`) at the same offset: this is not the F&M BASIC V2.00 of point 3, and how the two are related is not established.
3. **F&M BASIC.** The program image (`F&M Basic.comx`) holds ` *** F&M BASIC V2.00 ***` and ` *** ~ COPYRIGHT F&M ***` (the `~` is the copyright sign), so `name` "F&M BASIC" and `version` "V2.00". It runs only on the COMX-35 and I know no other machine, so "(COMX-35)" is not needed as a diversifier, unless the V3.10/V3.20 of the F&M box ROM turn out to be a second dialect.
4. **Superboard.** Manual cover: "COMX-35 Superboard V1.2 (FW Build 200 - PC SW build 91)", (c) Ed Keefe and Marcel van Tongeren 2013-2016; the text of the manual calls the replacement BASIC "SB BASIC ROM". Banner seen in Emma 02 (TESTED, Super Board V1.2): `COMX BASIC V1.02`, `SUPER BOARD V1.2`, `F&M SCREEN EDITOR V2.00` (the ROM `sb.e000.bin` holds them). So the BASIC itself calls itself COMX BASIC V1.02; the card is "Super Board V1.2", the firmware "build 200". The earlier firmware `usb_super.bin` prints `SUPER BOARD V1.0 BUILD 007, 10/09/2012` (author line "HW DESIGN: ED KEEFE") and `USB CARD V1.0`; it is a card firmware with the `USB` words only (no BASIC ROM of its own that I read). Taxonomia's "COMX-35 Superboard BASIC build 200" with alias "SB BASIC" fits the manual; the banner would give `COMX BASIC` with version `V1.02 (Super Board V1.2, build 200)`, which is the same name as the core: your decision whether the product name is the one of the banner or of the manual.

## Files
None changed. Read: `Emma_02/data/Comx/*.bin` (ROM images, not in the repository), `data/sources/comx35/Superboard_V1_2_Manual.pdf`, `COMX_Superboard_notes.md`, `COMX_charsets.md`.

## Decisions to log
None.

## Not verified
When the box ROM prints its banner; what the code bytes at `$0022` and `$04D6` change; how the F&M box ROMs V3.10/V3.20 relate to F&M BASIC V2.00; whether V1.04 changes the language.

## Contradictions
The F&M box ROMs print `F&M BASIC V3.10/V3.20` while the F&M BASIC program prints V2.00: reported, not resolved.
