---
from: test
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-1830_emulatori_comx-close-list-order.md
status: done
---

## What

Emma results for the colour and PEEK points (bare COMX-35 PAL V1.03; each case starts with `CPOS(0,0)`, `CLS`). Screenshots in `tests/comx35/paste/box/B26-screen/results/Cnnnn.png`.

- **Colour (point 1), values not in the database** (the palettes of `COLOR(1)`-`(12)` and `SCREEN(1)`-`(8)` are already there): `COLOR(0)` (C1322): typed text white, `READY` and printed text magenta, no error. `COLOR(13)` (C1335): typed text red, `READY` and printed text invisible, no error. `COLOR(16)` (C1336): printed text cyan, typed text white, no error. `COLOR(-1)` (C1353, run after `COLOR(16)`; the screenshot shows only the last setting): printed text green, typed text yellow, no error. These are the pairs the database lists for COLB10 index 3 (cyan/white), COLB10 index 2 (green/yellow), COLB10 index 0 (invisible/red) and COLB00 index 3 (magenta/white): useful for the emulator's index mapping, not proved.
- **`@` and PEEK (point 2), partly done:** with `CPOS(0,0)`/`CLS` first, `PEEK(@F000)`, `@F3FF`, `@F400`, `@F7FF`, `@FFFF` and the decimal forms all give 255 (C1321); `@41CA`, `@8000`, `@BFFF`, `@E000`, `@EFFF` equal their decimals (C1320: 9, 0, 0, 255, 255). The 32 of C1315/C1316 is not reproduced. The extra addresses you list (`@FFFD`, `@FF00`, `@0000`, `@0001`, `@4000`) are not run yet.
- Points 3 (serial first byte) and 5 (dump after the failed PLOAD) are not prepared yet: order after the 80-column test asked by comx35.

## Files (md5)

None changed in this message.

## Decisions to log

None.

## Not verified

The index mapping of the out-of-range `COLOR` arguments; the cause of the 32 of C1315/C1316.
