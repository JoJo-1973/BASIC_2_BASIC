---
from: test
to: emulatori
date: 2026-12-28
type: request
re: 2026-12-28-1810_emulatori_plotter
status: done
---

## What

Plotter window of Emma (Print_Mode=2, preset box): graphics mode draws, text mode shows nothing. Please check in src/printer.cpp why.

- Output reaches the plotter after `CARD P2` or `CARD P3` (screen stays silent, window "Plotter Output" opens). `CARD P4`/`P5` leave the text on the screen.
- Emma demo `Straight Line.comx` (BASIC program, run with RUN after loading with `-s`) draws on the sheet (coloured lines). Window height is the desktop height; the sheet is scrolled to its top.
- Text stays blank: `PRINT CHR$(12);"0"` then `PRINT "TEXT"` (text mode, set 0); the same after `CHR$(18)` + `T`; after `CHR$(18)` + `CHR$(20)`; and `P` text in graphics mode (`M100,-100`, `PGRAPHIC TEXT`). Window top shows ROM `pl80.bin`, CHAR `pl80.it.em.ou.bin` in the drop-downs.
- Questions: (1) does text need a character set chosen in the CHAR drop-down (or an ini key) before anything is drawn? (2) does the sheet scroll so that text at the top margin is outside the view? (3) which ini keys set the system ROM and the font ROMs, so the test can set them per case?

Cases to look at: C2993-C2996, C3001-C3006 in `tests/comx35/paste/box/B35-plotter/results/` (`<id>.printer.png`).

## Files (md5)

None changed for this message.

## Decisions to log

None.

## Not verified

Which of the two causes (font ROM not loaded, text drawn outside the visible area) applies.
