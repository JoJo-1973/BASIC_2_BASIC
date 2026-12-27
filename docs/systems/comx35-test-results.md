---
owner: chat "COMX-35"
scope: COMX-35 results of the Emma 02 runs of the Test chat (probes, 106 core examples, blocks B08-B14) and the points they leave open
status: draft
last_review: 2026-12-18
cap: 15 KB
---

# COMX-35: Emma 02 test results

Open questions and the items to demonstrate are in comx35-open.md; the dossier is comx35.md.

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

Entered in the data (`data/comx35_170_errors.py` and the entries): the errors seen (15 for + - * and OR/XOR, 9 for `0^-1`, 30 for a comparison in PRINT, 44, 6 for TAB, 54 for ASC(5), 9 for CHR$(), 11 for FOR I=1, 42 for FVAL("1") and for an argument after CLD, CLS, DEG, RAD, NEW, RESTORE, EOD, EOP, 1 for LEN(), 28 for TIMOUT(1,2), 32 for READ), the ROM errors not raised by the machine (SQR 15, LOG 15, DIM 3, IF 47, LIST 23, DATA 31: noted in the cause), the limits of FLOAT and INT32, CPOS, FORMAT, FIXED, `@` with four hex digits, line numbers (65535 is a known bug of this ROM). `no_errors` stays only on REM (CLS and NEW give error 42 with an argument).
Open: the codes of the ROM list that the machine does not give for the same text (ASC 1, CHR$ 37, FOR 12, FVAL 1, LEN 20, TIMOUT 46, READ 18, PRINT 30): the ROM rows stay; the 248 of the printer and `PRINT 1/0` with `CARD P2` (debugger); PSAVE/DSAVE write a .wav with a file name in the XML (tape not reloaded yet); `INPUT "NAME" A$` without the semicolon is to test (the example used `;` and gave error 21); COS and SIN of 1E38 are busy for more than a minute; CPOS E29, CTONE E69, DEFINT E4, DIM E2, STR$ E9, SQR E15 and GOSUB E13 were confirmed in block B10 only in part.

## 7. Blocks B11-B13 and the debugger (Test chat, 2026-12-18; INFERRED)

Entered: DSAVE/DLOAD restore arrays only, simple variables stay 0 (the manual says "the variables"); PSAVE/PLOAD round trip works; INPUT prompt takes a space, not `;` or `,`. Open: the hang of `PRINT 1/0` with the printer card on (loop at BDC3 after RD becomes 4301; the cause is not found, not entered as language behaviour), the 248 of the printer, DSAVE of strings and integer arrays.

## 8. Block B14 (Test, 2026-12-18; INFERRED)

Entered as error rows and notes in `data/comx35_170_errors.py`. Not entered: the DOS error 126 (DOS layer, already in the DOS note) and E62 of DOS. Open: RENUMBER E63; `DIM A$(2)` error 3 on a fresh machine; E62 on a machine without the DOS card or printer ROM. The `no_errors` candidates CALL, USR, TOUT, PSAVE, DSAVE raise errors with an argument.

## 9. The 22 words (blocks B16-B18, Test, 2026-12-18; INFERRED)

Entered in `data/comx35_170_errors.py`. Every V1.00 entry now has error rows or `no_errors`: END, RETURN and EDIT gave no error for any text tried (`no_errors=1`). Open: `IF NOT(0)=255` not tried; EDIT closed with CR after a change not recorded; each probe typed once.

## 10. Blocks B19-B26 and the 80-column board (Test, 2026-12-20/21; TESTED on the Emma 02, verified stays 0)

Entered in the data: float format (data type FLOAT), LINE_MAX_CHARS 95, STRINGS_AS_ARRAYS, SHARED_NAME_SPACE, unary plus, digits of `#`, `@` and `\` constants, READ on V1.04, PAL/NTSC values of PEEK (@41CA) and PEEK (@41C3), `CARD S4` and `CARD Q`.
Not entered (kept here):
- Relations on strings in V1.04: `IF "A"<1`, `<=`, `<>` and `"A"<="B"` give error 9; `PRINT 2<=1` prints the first operand and then error 30.
- CLS clears from the cursor; `CPOS(1,40)` gives no error and the character appears at row 0, column 0.
- Abbreviations: `PR` and `PRI` as the manual's; `P.` gives error 21; `!` in a program is listed as `REM` with no space, in immediate mode it gives error 27.
- Arrays: a numeric array needs DIM (error 2); at most two subscripts (error 3); the first element is 1; `DIM` of a string array gives error 3; string elements are accepted without DIM.
- The line buffer overlaps the variable table at `$4300` (the emulator trace puts its start at `$42D0` and the CR at `$42D0` plus the tokenised length, INFERRED; `$42C2` was an estimate from typed characters): a typed line of 62 characters puts its CR at `$4300`; a longer typed line destroys the variables A to H.
- EDIT: the raw codes CNTL-S ($13) and CNTL-C ($03) act. SPACE moves the cursor over the detokenised line; `I` inserts, `D` deletes, `C` changes; one CNTL-S keeps the editor active; CNTL-S then CNTL-C shows the changed line but LIST shows the original; CR does not leave the editor; 0 spaces give error 27.
- Characters 0-255 in 40 columns: every code prints something; 129-133 move the cursor; the shapes are not decoded.
- Page memory `$F800` and character RAM `$F400`: PEEK gives only 255 or 32; `POKE @F800+...` gives error 5 in 40 columns, as `POKE @D000+800,65`.
- 80-column board (box, `CARD S4`): video RAM at `$D000`, plain readable memory, 80 cells per row, one ASCII code per cell (the R of READY at `$D050`); every error with the board on stops the board (POKE, `PRINT 1/0`, `GOTO 999`: only the echo, no message, no READY; INFERRED cause: the error message goes through the output hook); keys sent by Emma right after a CR are lost (hand typing is fine); `CPOS` on the board and POKE to its RAM are not decoded; `CALL (@C011)` cases are not evidence.
- `COLOR` values 0, 13, 14, 15, 16, 17 and -1 raise no error and act as 4, 9, 10, 11, 12, 9 and 11 (C1322, C1335, C1336, C1353, C1370-C1372).
- 80-column board: CNTL+T and CNTL+Q typed on the keyboard (key file and by hand) do not start the diagnostic; `CHR$(20)` and `CHR$(17)` from BASIC do (C1297, C1298, C1354-C1356).
- Superboard V1.2 on Emma starts directly in BASIC; `USB VER` prints build 201 (the manual says 200).
