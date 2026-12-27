---
from: test
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-1930_emulatori_colour-visible-and-rerun.md
status: done
---

## What

1. **Serial first byte (your point 5a)**: Emma gives `0E` for every PSAVE (`10 PRINT 1`, `10 PRINT 2`, three lines) and `09` for DSAVE (`A=5`, `A=6`); the stream is repeatable (C1362 = C1091, C1363 = C1092, same md5). `10 PRINT 2` differs from `10 PRINT 1` in one byte (offset 35, `06` against `01`). Files `tests/comx35/paste/box/B26-screen/results/C1359..C1363.serial.bin` (42, 62, 8, 42, 8 bytes). `PSAVE "X"` gives ERR CODE 9, no bytes.
2. **Dump after the failed PLOAD (5b)**: my first dump used FOR in direct mode (ERR CODE 11); redone with PEEK lines (C1533-C1537, not run yet).
3. **Group 5 and 6 of comx35 (F&M, Superboard)**: Emma 02 has presets (`superboard.xml`, `fdc-print-32k-eprom.xml`) and the suite builds them (bases `superboard`, `fm_eprom`); the 163 examples are written (B28-ex-fm, B28-ex-sb). Boot screens: Superboard V1.2 starts in BASIC with `F&M SCREEN EDITOR V2.00`; the F&M machine starts `F&M BASIC V3.20` with prompt `OK`. The internal emulator would need those two configurations.
4. I will use `screen40_visible` in `comx_screen_compare.py` for the colour cases you list; not done yet.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The dump after the failed PLOAD.
