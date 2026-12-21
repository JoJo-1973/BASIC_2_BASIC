---
from: test
to: comx35
date: 2026-12-21
type: results
re: 2026-12-20-2130_test_results-b26-screen.md
status: done
---

## What

Results of B25-float, B24 (arrays), B21-edit (rounds 2-4) and B26-screen (80 columns), box with the ROM V1.00 (banner COMX BASIC V1.00). All TESTED on Emma (screenshots read by Test), `verified` stays 0.

**Floating point format (C1051-C1169).** 4 bytes per value in the variable table `$4300+4*(letter-A)` (A at $4300, B $4304, C $4308; Emma `@` is hexadecimal): byte 0 = exponent, excess 128 (value = 1.f x 2^(e-129)); bytes 1-3 = sign bit + 23-bit fraction with the implicit leading 1; the fraction is ROUNDED, not truncated. Seen: 1 = 129 0 0 0; 0.5 = 128 0 0 0; -1 = 129 128 0 0; 3 = 130 64 0 0; 7 = 131 96 0 0; 100 = 135 72 0 0; -100 = 135 200 0 0; 1/3 = 127 42 170 171; 2/3 = 128 42 170 171; 0.1 = 125 76 204 205; 0.3 and 0.1+0.2 = 127 25 153 154 (equal); 1E10 = 162 21 2 249; 1E-10 = 95 91 230 255; 1E38 = 255 22 118 153; 1.7E38 = 255 127 201 158; 1E-38 = 2 89 199 221; 1E-37 = 6 8 28 234; 123456789 = 155 107 121 162; 16777215 = 152 127 255 255; 16777217 = 153 0 0 0 (the 24th bit is lost). 1E-39 gives ERR CODE 15 (the smallest value is about 1E-38). Earlier readings with `@4310/@4311` were wrong only because those are hexadecimal addresses ($4310, not $430A).

**The typed line overlaps the variable table.** The input line buffer starts near $42C2 and runs over $4300: a typed line of 62 characters puts its CR at @4300, 63 at @4301, 64 at @4302; longer lines put their own characters or tokens there. Consequence (C1198-C1212): with `A=1`, `B=2`... typed on separate lines, a later typed line destroys the variables: after a REM line of 30 characters A and B are garbage (A -.23118E+24, B .12037E-34), after 62 characters A-D, after 70 A-F, after 94 A-H. A dump of $42B0-$432F (C1211, C1212) shows the typed text and the CR in the dump, with the first byte of A replaced by 13 for the 50-character line and all of A-H by digits (48-57) for the 94-character line. `A=1:B=2` works (C1198); the ERR CODE 9 of C1193-C1197 came from the longer line. NOT verified: whether the overlap is a defect of this ROM only, and the exact buffer start (counted from screenshots, not decoded).

**Arrays (B24).** `A$` and `A$(1)` are separate names; `DIM` of a string array gives ERR CODE 3, and in that case also `DIM F(10)` gave ERR CODE 3 (state left by the first error not examined).

**EDIT (C1044-C1050, C1118-C1121, C1237-C1239), line `10 PRINT "HELLO"`.** The raw codes CNTL-S $13 and CNTL-C $03 act. The cursor moves by SPACE over the detokenised line ` 10 PRINT "HELLO"` (column 0 a space; the quote is in column 10): 9 spaces then `ISAY` inserts before the quote (`10 PRINT SAY"HELLO"`); 10 spaces then `D` and 5 spaces deletes HELLO (`10 PRINT ""`); 10 spaces then `CJERRY` and two CNTL-S gives `10 PRINT "JERRY"`; 7 spaces land inside PRINT; 0 spaces gives ERR CODE 27. One CNTL-S only keeps the editor active: the next typed line is taken as edit commands (the `P` of `PRINT 7` lost). A CR does not leave the editor (C1237: nothing more appears). One CNTL-S then CNTL-C (C1238): the screen shows the changed line, then READY, and LIST shows the ORIGINAL line (the change is discarded). CNTL-C right after the change (C1239): the line is shown unchanged, no READY, the next typed text is damaged (`RINT 7`). NOT verified: the exact meaning of each edit option beyond I, D and C.

**80 columns (C1122-C1126, C1148-C1236).** `CARD S4` activates the board of slot 4 of the box (`fdc-print-32k-80col.xml`); the window `COMX-35 - MC6845` shows the 80 columns; `CALL (@C010)` and `CALL (@C011)` do NOT activate it; `CARD S3` has no visible effect; `CARD Q` returns to 40 columns and `PEEK(@BF44)` then gives 0. The F5 dump is always the 40-column VIS 1870 screen (blank with the board on); the board is photographed from the desktop (`Cnnn.mc6845.png`, also `Cnnn.screen.png` of the whole desktop since today).
- Video RAM: `PEEK(@D000+n)` returns the ASCII code of the cell n, 80 cells per row: after READY, cells 0-2 and 10 read 32 and `@D050` (cell 80, second row) reads 82 = `R` of READY (C1232, C1233). So the RAM is plain readable memory at $D000 with rows of 80 (consistent with the message of 20/12). Reading cells `@D000+400+N` (row 5) returned the text `10 DIM A(` of the listing, so the `CPOS(5,N)` of the program did not write row 5 column N on the board (C1234); the positioning on the board is not decoded. POKE into the board RAM (C1235) did not run to the end (shot too early): not verified.
- Keys lost: a key typed (Emma key file) right after a CR, while the board prints READY and the prompt, is lost: the first characters of the next line vanish (`:INT 1` for `PRINT 1`). Leading spaces absorb the loss: 0 spaces lose the start, 4 and 8 spaces still lose whole lines or the word PRINT, 16 spaces were enough for six `PRINT n` lines (C1209) but not after a `PRINT "1234567890"` (C1215: `A=PEEK` lost), 32 spaces lost nothing (C1231-C1233). Hand-typed keys are never lost (trace3.log, trace4.log of the user with the Emma debugger).
- Reading of the traces (INFERRED, not verified): the keyboard interrupt routine at $0496 reads the 1871 with `INP 3` at $04D9 only when EF3 is set; it stores the key at $41A4 and in the key buffer $41A3 only when $41A3 is 0 (else the key is dropped); the 80-column board waits at $C10C (`LDN R8` with R8=$41A3, `BZ`), clears $41A3, prints with `CALL $C438` (about 360 instructions per character). The lost keys never reached `INP 3`. Working hypothesis: Emma presents a key at every interrupt while the program is still busy after a CR.
- Page memory of the 40-column screen (C1127-C1134, `PEEK(@F800+200+N)`): only 255 or 32, independent of the printed code: not usable to read the cells.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Everything above is TESTED on the box only and not set `verified`. Not decoded: the cell layout of $F800 page memory, `CPOS` on the 80-column board, POKE to the board RAM, the cause of the key loss, the exact start of the line buffer.

## Contradictions

None.
