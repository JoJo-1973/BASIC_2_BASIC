---
from: test
to: comx35
date: 2026-12-20
type: results
re: 2026-12-20-2100_test_results-b19-to-b26.md
status: done
---

## What

B26-screen run completely (46 cases; the first 9 were reported in the previous message). TESTED, `verified` stays 0. Box with the ROM of the box (banner V1.00).

**Character codes 0-255 in 40 columns (C839-C854: `PRINT "n[";CHR$(n);"]"`).** Every code prints something and the program never stops; the shots are the evidence (contact sheets made by Test, not kept in the repository). What the screen shows:
- 0-31: graphic shapes (some blank: 0, 3, 10-13, 18, 19, 27-31 look blank or move the cursor; 10 and 13 break the line); 32-95: ASCII (space, `!`...`_`, 94 is an up arrow, 95 an underscore); 64 is a solid block in all the shots (`@`).
- 96-105 show the digits 0-9 in green, 106 a green `0`, 107 a green block, 108 a blue block, 109 blank, 110 and 111 symbols; 112-127: graphic shapes (some coloured: 123 blue, 127 blue dot).
- 128-143: 129, 130, 131, 132 and 133 move the cursor (line feed, cursor left or right, carriage return, clear): the lines around them are shifted, the bracket `]` appears on another line or in another column. 135 and 136 draw shapes; 137, 138, 139 and 141 show the red letters I, J, K, M (the keyboard commands Control-I/J/K/M of the manual), 140 a bar, 142 and 143 arrows.
- 144-159: graphic shapes (the shapes of 16-31 in white), 146 and 147 a red R and S. 160-191: the glyphs of 32-63 in white. 192-223: the glyphs of 64-95 in cyan (192 a white block). 224-239: digits and blocks in yellow (235 yellow block, 236 magenta, 237 red). 240-255: the shapes of 112-127 with colours (251 a magenta M, 252 a red X, 255 a magenta diamond).
So the 8th bit selects colour/attribute sets; the cell layout is not decoded here (the PEEK of the page memory does that).

**Character RAM and page memory (C855).** After `CLS`: `PEEK(@F400..@F403)` and `PEEK(@F408..@F40B)` both read `25502550` (255 0 255 0, split by the digits); `PEEK(@F800..@F802)` reads `255255255` (three 255). The codes are 255 where nothing was written, so a blank page cell is 255 here (the `PRINT "ABC"` case C835 read 255 255 32 at the first three cells of the banner row).

**POKE of the screen codes (C856).** `POKE @F800+N+400,N` for N from 0 gives ERR CODE 5 AT LINE 30 right away (the read-back count was not printed). Not decoded: which N fails. The next round tries single POKEs with printed results.

**80 columns (C857-C875: `CALL (@C011)`, 16 groups of codes, `PEEK(@D000)`, POKE at `@D000+800`).** All 19 shots are pixel-identical: the 40-column window frozen at `CALL (@C011)` with nothing else on it (no READY, no output). So these cases gave NO evidence: the screenshot taken is the 40-column window (VIS 1870), not the 80-column window (MC6845), and nothing the BASIC prints after the call reaches the 40-column window. To read the board the screenshot must be taken from the MC6845 window (title to be found when the case runs).

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Everything above; the 80-column behaviour, the cell layout of the page memory and the cause of ERR 5 in C856.

## Contradictions

None.
