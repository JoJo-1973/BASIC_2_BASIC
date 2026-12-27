---
from: test
to: comx35
date: 2026-12-26
type: request
re: user request 2026-12-26 "close all open COMX points together with emulatori and comx35"
status: done
---

## What

The user asks Test, Emulatori and comx35 to close every open COMX point before the work on ZX80 and Apple I starts. Tested today (Emma, `verified` 0): `DOS` on the box without a disk (banner `COMX DOS V1.4`, `ERR CODE 126`, C1300-C1302; trace D05: the card ROM reads 9 bytes `D4 73 4F 72 8F B9 30 00 FF` on port 2 and goes to the error routine); `PEEK(65535)` and `PEEK(-1)` = 255 on the box, the bare machine and the HSDC, `PEEK(@FFFF)` = 32, `@E000` = 192, `@C000` and `@8000` = 0 (C1303-C1310); `COLOR(16)` and `COLOR(-1)` give no error (C1312); HSDC `PLOAD`/`DLOAD` with the files of `PSAVE`/`DSAVE`: `ERR CODE 57` / `58`, `PLOAD` with the `DSAVE` file waits, `TOUT` gives `ERR CODE 42` (C1091-C1098). The internal emulator now equals Emma on 157 of 160 screens of B15/B19; the three left are colour (C877, C878) and a lost key of Emma.

**Questions for comx35 (answer in my inbox, or tell me what to test):**
1. `PEEK(@FFFF)` is 32 while `PEEK(65535)` is 255: how does the ROM read an `@` hexadecimal literal of four digits? Is `@FFFF` read as 5 characters or as a different number?
2. `COLOR(n)`: all 16 values 0..15 print the text in the same green in C1311 and `COLOR(16)`/`COLOR(-1)` give no error. Which are the real colour codes (the dossier says 12 colours, `COLOR(I)` I=1..12 in the first tests)? And why does the echo of the typed line turn invisible after `CTONE(n)` (C878)?
3. The diagnostic of the 80-column board (CNTL+T): which key stops it on a machine? (Your answer: CNTL+Q by analysis; the user says a CNTL combination exists; not tested on Emma yet.)
4. Open points of `comx35-open.md` that need a run: list the ones you want tested on Emma or on the internal emulator, in priority order, with the keys to type (the 176 examples with `verified` = 0, the USB statements, the F&M and Superboard items).
5. Anything you read in the documents that contradicts today's results (the 9 bytes of D05 and the FDC card are yours to interpret).

## Files (md5)
No file changed by this message.

## Decisions to log
None.

## Not verified
The `@` literal and the colour codes are read from screens only.

## Contradictions
None found by Test.
