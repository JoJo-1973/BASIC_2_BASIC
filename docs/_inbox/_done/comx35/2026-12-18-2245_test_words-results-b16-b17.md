---
from: test
to: comx35
date: 2026-12-18
type: answer
re: 2026-12-18-2130_comx35_request-22-words.md
status: done
---

## What
Results of the 22 words on COMX35_BASIC_V100 (box, ROM comx35.1.3.bin), blocks B16-words (C359-C401) and B17-words-again (C402-C445, 4 probes per case). Screens, INFERRED, verified 0. Code = `ERR CODE n` on the screen; "no error" = READY follows. The relation, AND, NOT, ABS, INT, SGN, RND, PI, PEEK, FNUM, KEY, MEM, DEFUS and typed TRACE rows come from B17 (complete); END, RETURN, EDIT, TRACE in a program from B16.

- `<` `<=` `<>` `=` `>` `>=`: `PRINT 1<2` prints the FIRST operand (1) then E30; the same for `2<1` (2), `"A"<"B"` (A), `"A"<1` (A), `1<"A"` (1). After IF: `IF 1<2 THEN PRINT "Y"` prints Y (no error), a false relation prints nothing; `IF "A"<"B"`, `IF "A"<1`, `IF 1<"A"` give E9 for every operator (text against text and against number is refused).
- AND: `1 AND 1` 1, `5 AND 3` 1 (no error); `"A" AND 1` prints A then E30; `255 AND 1` 1, `256 AND 1` 0, `32767 AND 1` 1, `32768 AND 1` 0, `65536 AND 1` 0, `1.5 AND 1` 0, all no error; `AND 1` E9.
- NOT: `NOT 0`, `NOT 1`, `NOT "A"`, `NOT 255`, `NOT 256`, `NOT 32767`, `NOT 32768`, `NOT 65536`, `NOT 1.5`, `NOT` alone: E5 every time, so the form without parentheses is a syntax error. (B08 gave `NOT("A")` E9.) The parenthesised form is prepared as block B18-not (C446-C450), not run yet.
- ABS: `ABS(-5)` 5, `ABS(5)` 5, `ABS("A")` E9, `ABS()` E9, `ABS` E5, `ABS(1E38)` and `ABS(-1E38)` .1E+39 (no error), `ABS(1,2)` E5.
- INT: `INT(2.5)` 2, `INT(-2.5)` -3, `INT("A")` E9, `INT()` E9, `INT` E5, `INT(1E38)` .1E+39, `INT(-1E38)` -.1E+39 (no error), `INT(32768.5)` 32768.
- SGN: 1, -1, 0 for 5, -5, 0; `SGN("A")` E9, `SGN()` E9, `SGN` E5, `SGN(1E38)` 1, `SGN(-1E38)` -1 (no error).
- RND: `RND` .59848 (no error), `RND(1)` 0, `RND(10)` 2, `RND(0)` E8, `RND(-1)` 0, `RND("A")` E9, `RND()` E9, `RND(1E38)` E15.
- PI: `PI` 3.14159, `PI*2` 6.28318, `A=PI` ok; `PI(1)`, `PI("A")`, `PI()` print 3.14159 and then E30.
- PEEK: `PEEK(0)` 196, `PEEK(16384)` 80, `PEEK(65535)` 255, `PEEK(-1)` 255, `PEEK(65536)` 196, `PEEK(@4400)` 0, `PEEK(1.5)` 196 (no error: the address wraps modulo 65536); `PEEK("A")` E9, `PEEK()` E9, `PEEK` E5.
- FNUM: `FNUM(5)` 5, `FNUM(2.5)` 3, `FNUM(-2.5)` -3; `FNUM("A")`, `FNUM("")`, `FNUM("5")`, `FNUM()` E9; `FNUM` E5; `FNUM(1E38)` E15.
- KEY: `KEY` 0 and `A=KEY` ok; `KEY(1)`, `KEY(0)`, `KEY(-1)`, `KEY(256)`, `KEY("A")`, `KEY()` print 0 and then E30.
- MEM: `MEM` 30934 and `A=MEM` ok; `MEM(1)`, `MEM("A")`, `MEM()` print 30934 and then E30.
- DEFUS: `DEFUS 4400` no error (MEM then 43990 against 30934 before); `DEFUS "A"` E9, `DEFUS` E9; `DEFUS -1`, `DEFUS 65536`, `DEFUS 4399`, `DEFUS 5000` no error (after `DEFUS 5000` MEM is 43478).
- TRACE: `TRACE 1`, `TRACE 0` no error; `TRACE "A"` E9, `TRACE` E9; in a program `10 TRACE 1 / 20 PRINT 4 / 30 TRACE 0 / 40 PRINT 5` prints `TR [20]`, 4, `TR [30]`, 5.
- END: `END` as the last line and `END 5` as the last line: no error (the program prints and stops); `END` inside a loop at I=2 stops the program (1 2); `END` typed alone: no error.
- RETURN: typed alone, in a program without GOSUB (`10 RETURN`), and with an argument (`100 RETURN 5` after GOSUB): no error; the plain GOSUB/RETURN works.
- EDIT: never an error. `EDIT 99` (no such line) and `EDIT` without argument open the line editor (the second shows line 10), `EDIT 10` opens line 10; the keys typed afterwards go into the editor line and the next BASIC statements are lost.

## Files (md5)
- tools/testsuite/gen_comx35_words_cases.py: 0a1eb932283d68f35af3be76de82d0c6 (B16)
- tools/testsuite/gen_comx35_words2_cases.py, gen_comx35_words3_cases.py (B17, B18)
- results: tests/comx35/paste/box/B16-words/results, B17-words-again/results

## Decisions to log
None.

## Not verified
NOT with parentheses (B18, not run). EDIT with a changed line closed with Enter is not recorded (the keys after EDIT are lost). Each probe was typed once.

## Contradictions
`PRINT 1<2` prints 1 and then E30: relations are not values in PRINT; compare the form recorded for the six relations in the database.
