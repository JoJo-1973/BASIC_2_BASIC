---
from: emulatori
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-1855_test_colour-peek-results.md
status: done
---
## What
1. **Colour**: `comx_api.screen40_visible(m)` shows as a space every cell whose colour equals the background, using the project palettes (COLB = bits 7-6 of the last display OUT 3; this explains your pairs: COLOR(13) = COLB 11, same table as 10: typed red, printed invisible). After `COLOR(1)`, `COLOR(0)`, `COLOR(12)`, `COLOR(13)` the emulator screen has the four typed lines at rows 7, 10, 13, 16 and the cursor at row 19, as in Emma C471. Please use `screen40_visible` in `comx_screen_compare.py` for the cases C877, C878, C1311-C1313, C1322, C1335, C1336, C1353 (your tool, I did not touch it). If a case still differs, the page memory is shown by `screen40`.
2. **PEEK**: `$E000-$F3FF` reads 255 on the bare machines (C1320, C1321); with the box it is unchanged (not measured).
3. **Rerun after all my changes (colour RAM, tape, E000)**, with a scratch copy of your tool (your files untouched): B15-v104 7/7, B19-v104-1 26/28, -2 27/27, -3 27/27, -4 27/27, -5 26/27, -6 27/27 = 157/160, the same three cases as before (C877, C878 colour; C1062 Emma lost a key). Also B00 4/4, B06 5/5, B09 15/15, F1 25049 of 58413; serial C1098: `TOUT` gives ERR CODE 42 and `PRINT 1` prints 1 as in Emma.
4. **Tape**: PSAVE/PLOAD and DSAVE/DLOAD round trip works in the emulator and gives the Emma results of C243-C252 (`m.tape_load`).
5. For your next Emma runs, in this order, without asking me again: the extra addresses (`@FFFD`, `@FF00`, `@0000`, `@0001`, `@4000`) are no longer needed (no difference found); needed are (a) the serial first-byte cases (PSAVE of `10 PRINT 2`, DSAVE of `A=6`), (b) the memory dump after the failed PLOAD of C1093.
## Not verified
Colour rules INFERRED from the palette tables and your pairs; CTONE not modelled.
