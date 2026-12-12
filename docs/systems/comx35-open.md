---
owner: chat "COMX-35"
scope: COMX-35 open questions and the items to demonstrate in the future test suite; the rest of the dossier is in comx35.md
status: draft
last_review: 2026-12-12
cap: 15 KB
---

# COMX-35: open questions and test items

## 1. Open questions

Details are in the table `open_question` (layers 500001-590001); the real blockers:

- **R8 at `CALL (@C040)`.** The handler at `$2C00` loads R8/RA only for 2- and 3-argument forms, so with no argument R8 keeps its previous value. An emulator run would settle it; the CPU emulator `tools/1802/emu1802.py` has no keyboard input path and the typed keys never reach `$2C00`. Blocked on a working tokenised-input path. Who: COMX chat.
- **DOS parser forms and READ with addresses (questions 1 and 5).** The routines at `$B600/$B700` (handler, table at `$B72C`) are RAM and are in neither `fdc.bin` (8 KB at `$C000`) nor the BOOT block of the disk images. A dump of the card RAM, or a DOS ROM that includes it, is needed. Who: the user.
- **Printer cards.** Thermal entries `$C100/$C103/$C106` (to `$C1D7/$C2BB/$C12E`) and serial entries (`$C216/$C1CA/$C20F`) are not traced, so they are unnamed. Serial card: banner `V1.00` against the manual's `V2.00` cannot be tied; the manual's 200 baud is a misprint (code table 110, 300, 600, 1200). Memory-copy example `CALL (@C10C, 12FF, 52FF)`: which number is source or target.
- **F&M BASIC V2.00.** Image offset below `$5D74` (above it the run-time table address + `$8D` is the image address); how the new words are stored; handlers of READY, LIST, DEFUS, COLOR, EDIT; syntax of JOY1, JOY2, TYP; error numbers 79/80 against the printer card's use of 80; the author's name cut by padding; whether TEXT (X) sets the colour for input and output; which machine and ROM V2.00 needs. V3 vocabulary is not compared with V2.00.
- **EPROM switchboard.** The program images (2 KB at `$C000`) have no card header and no `CARD` letter leads to them; the entry `CALL (@C000)` is inferred and how the person starts them is not documented.
- **Box.** Does the box ROM change more of `$1600-$17FF` than the one difference seen; BANK `$EA5D` and WHO `$EAD0` of the manual against `$EA6D` and `$EAF0` in the ROM (the ROM is taken as right); slot pin-out text (OCR unreliable) not entered.
- **80 columns.** How CNTL-Q and CNTL-T reach the output routine while CARD hooks are installed; how the BASIC reads `DOSCAT` typed without the space.
- **Superboard.** `CARD B` without a number has no access row (the schema asks for a parameter with CARD); the error code of `CARD B15`; the behaviour of `CARD S0` (manual only); the entries of the language (expressions as arguments, text errors) are not written; the 112 USB statements have no examples.
- **Core.** The flag bytes `$4298` and `$429D` were 0 in every dump (the ROM sets `$4298` to `$FF` at `$054D`); which BASIC hooks use the driver entries `$C100/$C103/$C106`; how `CHARACTER` uses R8.

## 2. To demonstrate in the COMX-35 test suite

Items that stay INFERRED or "da verificare" until a run on a machine or emulator settles them. Emma 02 (`superboard.xml`) runs Super Board V1.2 only; keys must be sent one at a time with a pause (fast typing loses characters). Done by hand on 2026-12-12: `USB AIBO` prints the tribute text and `USB AIBO X` answers `INVALID PARAMETER` (TESTED).

- **`USB CLS`** (V1.2): clears the screen? Described from the name and the start-up code.
- **Super Board V1.0 words** `USB ROM`, `USB RAM`, `USB SAVE`, `USB LOAD`, `USB OLD`, `USB SELECT`: need a configuration with `usb_super.bin`. Expected from the ROM: `ROM` and `RAM` without a parameter show the current EPROM and RAM bank; `RAM 8` prints `INVALID RAM BANK`; `SAVE` and `LOAD` move a fixed 5,760-byte block with no file name (needs the USB link); `OLD` and `SELECT` not traced.
- **R8 at `CALL (@C040)`** with no argument: does it keep its previous value? Needs a printer-card configuration and a register view.
- **Printer cards, unused entries**: `CALL (@C040,n)` on an unused slot prints the "no such command" message.
- **EPROM Switchboard**: `CALL (@C000)` starts the program (inferred; no `CARD` letter leads to it). Configuration with the F&M EPROM board.
- **RAM card**: `CALL (@EAF0)` (WHO) and the `CARD Bm` routine against the manual's `$EAD0` and `$EA5D`; `CARD B` without a number.
- **Super Board `CARD`**: `CARD B15` error code; `CARD S0` (manual only).
