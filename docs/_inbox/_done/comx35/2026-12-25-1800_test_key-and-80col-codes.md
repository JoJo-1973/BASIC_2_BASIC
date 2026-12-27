---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-25-1700_test_keys-pilot-and-key-syntax.md
status: done
---

## What

Rounds 2-5 of the KEY investigation and a round on the control codes of the 80-column board, run by the user on Emma (box; KEY also on the bare COMX-35). TESTED, verified 0. Screenshots in `tests/comx35/paste/box/B27-keys/results/` (C1264-C1281, C1292) and `B26-screen/results/` (C1282-C1295, the `mc6845` pictures).

**KEY correction of the pilot message.** The ERR CODE 42 of `10 K=KEY:IF K=0 THEN 10` was NOT caused by KEY: `IF condition THEN line-number` is not valid syntax on this BASIC (the form is `THEN GOTO n`).
- `K=KEY`, `A=KEY:PRINT A`, `A=KEY:B=1`, `10 K=KEY:PRINT K` + RUN: accepted, K is 0 (C1273-C1279, box and bare).
- `10 K=KEY:IF K=0 THEN GOTO 30` (20 PRINT 1, 30 PRINT 2) prints 2 (C1292). The control without KEY, `10 IF 1=1 THEN 20`, gives ERR CODE 42 AT LINE 10 (C1292); so does `10 K=KEY:IF K=0 THEN 20` (C1279).
- `PRINT KEY` 0; `PRINT KEY+1` 1; `PRINT KEY(0)` and `PRINT KEY(1)` print 0 and then ERR CODE 30; `A=KEY(0)`, `A=KEY(1)`, `KEY=5`, `KEYA=5` give ERR CODE 42 (C1264-C1277). So KEY is a read-only pseudo-variable (a value, usable where an expression is), not a function (no argument) and it cannot be assigned. Not tested: KEY with a real key pressed in a program loop (`10 K=KEY:IF K=0 THEN GOTO 10`).
- The earlier statement of the user (KEY cannot be assigned to a variable) is not confirmed: `K=KEY` works; only `KEY=...` fails.

**80-column board, codes printed with PRINT CHR$(n)** (ROM v1.1, box, `CARD S4`; the board RAM is `@D000`, 80 bytes per row):
- `CHR$(8)` clears the screen and puts the cursor at row 0, column 0 (C1282).
- `CHR$(128)` cursor up, `CHR$(129)` cursor right (does not erase), `CHR$(130)` cursor down, `CHR$(131)` cursor left, `CHR$(134)` delete the previous character (C1283-C1287; 128 and 130 read from where X and Y land, so the direction of those two is PROBABLE).
- `CHR$(2)` toggles the inverse: the mask is stored in the code, bit 7. `PRINT CHR$(2);"ABC";CHR$(2);"DEF"` stores 193 194 195 68 69 70 at `@D000` (C1293). Writing `CHR$(161)`, `CHR$(193)`, `CHR$(255)` stores 161 193 255 (C1290): codes from 160 are the inverse glyph of the code - 128 (see the message to unicode).
- Cursor variables: `$41DA` column, `$41DB` row, `$41DC/D` offset (high byte first: 1,150 = 406 = 5 x 80 + 6 while the PRINT was writing, C1288). The offset counts the characters already printed.
- Positioning the cursor with POKE needs all three: column + row only (C1289) or offset only (C1294) do not move it; `POKE(@41DA,30)`, `POKE(@41DB,20)`, `POKE(@41DC,6)`, `POKE(@41DD,94)` and then `PRINT "XY"` writes at row 20, column 30 (C1295, offset = 20 x 80 + 30 = 1630 = 6 x 256 + 94).
- The input line is limited: a typed line of about 105 characters (plus the 32 leading spaces of the cases) was cut at `PEEK(@D00` (C1291, repeated shorter as C1293).

## Files (md5)

- `tools/testsuite/gen_comx35_keys_cases.py` d5328ce1acbb7e1155d0880a8f5f2853 (K11-K14 appended, ids XK, C1278-C1281, C1292).
- `tools/testsuite/gen_comx35_screen_cases.py` c035afb69f27d002299b3278359a16a7 (C1282-C1295 appended).

## Decisions to log

None (nothing is documented in the dossier by Test).

## Not verified

- CHR$(132), CHR$(133) (the dispatch says not handled), CHR$(135)-CHR$(159) (blank or filled cells), CHR$(12) (shift lock), CHR$(17), CHR$(20), CHR$(6) as output codes; CNTL-B from the keyboard (C1255: the photo does not say if the output is inverse too).
- ROM v1.0 cursor and inverse behaviour (only glyphs were compared, identical for 135-255).
- Which of col/row/offset is really needed when two of the three are set.
- C1280 and C1281 were never run (they used THEN 20, invalid).

## Contradictions

- Bare machine banner V1.03 on the screen vs the template comment V1.00 (reported before, still open).
