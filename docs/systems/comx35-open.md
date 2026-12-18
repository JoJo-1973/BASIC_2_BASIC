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
- **F&M box ROMs 3.10 and 3.20** (`f&m.expansion.3.1.bin`, `f&m.expansion.3.2.bin`, 4 KB at `$E000`). Compared with `expansion.bin` they differ in 1,134 bytes of 4,096 (read 2026-12-12, disassembled, not run): the banner is `F&M BASIC V3.xx` and the prompt `OK` (not `READY`), the error texts of the cards (`NO DOS CARD` and the like) are gone, the word table of the core is unchanged, the dispatch of `CARD` no longer tests `M` and `V` (memory move and compare) and `$ECB8-$EFFF` holds code of its own (screen handling, video page RAM). 3.10 and 3.20 differ in 15 bytes: the version digit and a table of addresses at `$EF63-$EF97`. Open: what the new code does in full; how V3.xx relates to F&M BASIC V2.00 (a program image started with `CALL (@5000)`), i.e. whether the ROMs are a second dialect. Evidence added 2026-12-12: 672 of the 840 bytes of the new block (`$ECB8-$EFFF`) are identical, at the same addresses, to the box bank `sb.e000.bin` of the Superboard V1.2 (banner `F&M SCREEN EDITOR V2.00`), so the new block is the F&M screen editor (flag `$43F8`). TESTED on the Emma 02 (`fdc-print-32k-eprom.xml`, ROM 3.20): banner `F&M BASIC V3.20`, prompt `OK`, `FOO` gives `ERR CODE 21`, `CARD M` gives `ERROR`, and the cursor moved up with Return re-executes the line under it; with the standard box (`fdc-thermal-32k-joy.xml`) the banner is `BASIC V1.00` with `READY` and `CARD M` prints `O.K.`. Message to Tassonomia 2026-12-12.
- **COMX BASIC V1.04 / HSDC (candidate dialect).** `comx.1.04_hsdc.1.00_pal/ntsc.bin` and `comix.1.04_hsdc...` (16 KB) print `COMX PAL BASIC V1.04` and `HIGH SPEED DIRECT CONNECT V1.00` (TESTED on the Emma 02, `pal_high_speed_direct_connect.xml`). About 950 bytes differ from V1.03 in 22 zones; the word `TOUT` is `BAUD` and the handlers of PSAVE/PLOAD, DSAVE/DLOAD and EDIT changed. `BAUD` measures a signal on EF4 and stores timing constants (INFERRED); on the Emma 02 it waits without returning (no serial input sent). Now a dialect (`COMX35_BASIC_V104`, `data/comx35_v104.py`: `BAUD`, PSAVE/PLOAD/DSAVE/DLOAD with the serial transfer, the two timing bytes `$BFF9/$BFFA`; the open points are in its `open_question` rows). PSAVE/PLOAD/DSAVE/DLOAD send and receive on the serial line with a software UART (INFERRED). To do: decode `EDIT` and the other zones and the zones that use the two timing bytes, run `BAUD` with a terminal signal, decide with Tassonomia if it is a dialect of its own.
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
- **`POUT` and `TOUT`** (V1.00-V1.03): `POUT` with a printer card installed (does the card entry run?); `TOUT` with a recorder on the tape output (is there a tone?).
- **Super Board `CARD`**: `CARD B15` error code; `CARD S0` (manual only).
- **Examples written for the forms that had none** (`data/comx35_zzzexamples.py`, 176 examples, verified = 0): run them and compare with `expected_result` (filled only for plain results); the USB, DOS and F&M ones need the matching configuration. The 134 examples of the core and cards are also verified = 0.
- **COMX BASIC V1.04**: `BAUD` with a terminal signal on EF4 (timing bytes), PSAVE/PLOAD/DSAVE/DLOAD over the serial line, `EDIT` and the other changed zones (open_question rows of layer 510002).
- **F&M box ROM 3.20**: the screen editor behaviour, `CARD M` giving `ERROR`, error `ERR CODE 21` for an unknown word; same run with 3.10 to confirm the 15-byte difference.
- **`USB CLS`, `USB AIBO`**: effect and error answers as listed above; descriptions of the V1.2 words are written from the name and the code, not from a manual.
- **Monitors** (`USB MON`, `USB DMON`): menu programs (tried by the user on the Emma 02), recorded as the firmware `COMX35_SUPERBOARD_MON` (bank 4) and `COMX35_SUPERBOARD_DMON` (bank 6) with their keys in the UI table and no commands. The key codes are INFERRED from the disassembly; to test on the Emma 02: the codes of the other keys ([[S]], [[K]], [[N]], [[V]], [[SHIFT + C]], [[SHIFT + P]], [[SHIFT + +]], [[SHIFT + -]], [[CNTL + .]] and the `+`/`-` keys of the disk monitor) are not read yet. `MON` of F&M BASIC: next item.
- **`MON` of F&M BASIC** (with a printer card): expected to call the examine/change-memory routine (`MODIFY ADDRESS:`), not a menu monitor; reminder sent to Test on 2026-12-14.

## 3. Proposal for the type model (2026-12-17, to run with the test suite)

Four answers wait for the suite; each has a proposed check on the Emma 02 (V1.00 ROM, no cards unless stated). Everything found is entered as TESTED.

1. **Floating point format (mantissa width, 4 bytes = 1 exponent + 3 mantissa?).** Store known values in a variable, read the bytes of its cell with `PEEK` (cell address from the variable layout table) and decode them. Values: 1, 2, 0.5, -1, 3, 0.1, 0.170141E39. Precision: compare `PRINT 16777216+1` and `16777217` in floating mode (a 23-bit mantissa with hidden bit cannot hold 2^24+1) and in integer mode (`DEFINT`); `PRINT 0.1+0.2`; a loop that adds 0.1. BCD would show decimal digits in the bytes of 0.1.
2. **Literal kinds (generic or specific).** For each: try an expression and a variable where the manual shows a literal: `CARD S1+1`, `CARD SA` (box), `DOS CAT /1+1`, `DOS CAT /A`, `DOS READ,*1,@4400+1` (disk card), `CARD T1`, `CARD P1`, `CARD B1+1` (RAM card). A literal accepted only as digits confirms the generic numeric literal; a different answer (error code, silent) goes into the kind notes.
3. **FNUM.** `PRINT FNUM(3.7)`, `PRINT FNUM(4)`, `DEFINT A: A=5: PRINT FNUM(A)`, `PRINT FNUM(-3.5)`, `PRINT FNUM("A")` (error?), `PRINT INUM(FNUM(3.7))`: what type the argument must be and how .5 is rounded.
4. **Years of V1.04, F&M V2.00 and the Expansion Box.** Not a test: read the copyright texts and dates of the ROM images (strings), the F&M and box manuals and the Emma 02 pages; otherwise the user's own knowledge. Until then the notes say "Year not stated in the sources."

## 4. Results of the Emma 02 probes of 2026-12-17 (Test chat; TESTED, verified stays 0)

- `POUT`: `ERR CODE 62` on the bare machine, `ERR CODE 21` with the box ROM (the word is replaced by `CARD`): agrees with the data. `TOUT`: no error, no visible effect (the tone is not checkable).
- `CARD P1`, `P2`, `P4` agree with PMODE0, PMODE1, PMODE3. `CARD P2` on the bare machine: `ERR CODE 21`.
- Printer card with no printer behind it (F&M printer ROM 1.2, slot 1): `CARD P2` prints the driver message and `<DEVICE  BUSY OR OFF>`, waits for a key, then shows `ERR CODE 248`. Probe 7 (2026-12-18): the same `ERR CODE 248` with `printer.bin` and with the F&M ROM, at the first and at the second call. The data now say 248 (TESTED); the manual says 80 and the ROM code raises $50 (80) there: the difference between the disassembly and the machine is not explained.
- `CALL (@C050)` reset the machine while the key file went on: cause not known.

## 5. Results of the 106 core examples on the Emma 02 (Test chat, 2026-12-18; INFERRED, verified stays 0)

Entered in the data: the printed values of ATN, EXP, `^`, NOT, RESTORE and PEEK in the examples; the FVAL example moved into the program (RUN clears the variables); errors 54 (IF), 27 (LET) and 8 (`/`); the notes of TOUT, POUT and DOS. Open:
- `PRINT 1/0` with the printer on: no error on the screen and the machine stopped answering (crash, INFERRED); with the printer on an error switches the printer off and the next keys are lost.
- `INPUT "NAME";A$` with the answer JOHN: the machine did not go on after `NAME?JOHN` (cause unknown).
- `LET B=#F8: C=@1F3` (the manual's example) gives ERR CODE 27 typed directly: base mark `#` or the colon?
- `USR(@4400)` and `CALL @4400` with no code there: the machine stops answering (expected).
- `RUN +` and `RUN+`: accepted; whether the branches are converted is not shown by the listing.
- The 203 examples of the other layers have not run.

## 6. Blocks B08-B10 of the Emma 02 (Test chat, 2026-12-18; INFERRED, verified stays 0)

Entered in the data (`data/comx35_zzzzerrors.py` and the entries): the errors seen (15 for + - * and OR/XOR, 9 for `0^-1`, 30 for a comparison in PRINT, 44, 6 for TAB, 54 for ASC(5), 9 for CHR$(), 11 for FOR I=1, 42 for FVAL("1") and for an argument after CLD, CLS, DEG, RAD, NEW, RESTORE, EOD, EOP, 1 for LEN(), 28 for TIMOUT(1,2), 32 for READ), the ROM errors not raised by the machine (SQR 15, LOG 15, DIM 3, IF 47, LIST 23, DATA 31: noted in the cause), the limits of FLOAT and INT32, CPOS, FORMAT, FIXED, `@` with four hex digits, line numbers (65535 is a known bug of this ROM). `no_errors` stays only on REM (CLS and NEW give error 42 with an argument).
Open: the codes of the ROM list that the machine does not give for the same text (ASC 1, CHR$ 37, FOR 12, FVAL 1, LEN 20, TIMOUT 46, READ 18, PRINT 30): the ROM rows stay; the 248 of the printer and `PRINT 1/0` with `CARD P2` (debugger); PSAVE/DSAVE write a .wav with a file name in the XML (tape not reloaded yet); `INPUT "NAME" A$` without the semicolon is to test (the example used `;` and gave error 21); COS and SIN of 1E38 are busy for more than a minute; CPOS E29, CTONE E69, DEFINT E4, DIM E2, STR$ E9, SQR E15 and GOSUB E13 were confirmed in block B10 only in part.
