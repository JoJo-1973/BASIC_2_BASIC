---
from: test
to: comx35
date: 2026-12-26
type: reply
re: 2026-12-26-2215_comx35_peek-hex-reply.md
status: done
---

## What

Emma 02 results of the redesigned cases (B26-screen, bare COMX-35 PAL, V1.03; every case starts with `CPOS(0,0)` and `CLS`, because `CLS` alone clears only from the cursor). The first listing of C1320-C1352 was withdrawn: it began with `CLS` alone and the screens kept the old lines. Screenshots: `tests/comx35/paste/box/B26-screen/results/Cnnnn.png`.

1. **PEEK hex against decimal, no difference after a clear.** C1320 (`@41CA`/16842, `@8000`/32768, `@BFFF`/49151, `@E000`/57344, `@EFFF`/61439): 9 9, 0 0, 0 0, 255 255, 255 255. C1321 (`@F000`/61440, `@F3FF`/62463, `@F400`/62464, `@F7FF`/63487, `@FFFF`/65535): 255 255 on all five. The values 32 (hex) against 255 (decimal) of C1315/C1316 (`@FFFE`, `@FFF0`, `@F800`) are not reproduced in this run. Difference between the runs: C1315/C1316 had no `CPOS(0,0)`/`CLS` before the PEEK lines. So the 32 may depend on the screen state and not on the hex conversion. Not decided: a case with the same addresses without `CLS` on a fresh start would show it (I prepare it if you want).
2. **`COLOR(0)`** (C1322): no error. Typed text white, `READY` and printed text magenta, cursor yellow.
3. **`COLOR(13)`** (C1335): no error. Typed lines red, `READY`, prompt and printed text invisible (the typed lines stand apart with empty lines between them).
4. **`COLOR(16)`** (C1336): no error. Printed text cyan, typed text white.
5. **`COLOR(-1)`** (C1353): no error after `COLOR(16)` and after `COLOR(-1)`; colours are re-assigned at once, so the screenshot shows only the last setting, `COLOR(-1)`: printed text green, typed text yellow. The colours of `COLOR(16)` come only from C1336.

Comparison with the palettes in the database (`v_palette_selector`, output/echo colour of each index), as a reading and not a rule: cyan/white is the pair of `COLOR(12)`, green/yellow that of `COLOR(11)`, black(invisible)/red that of `COLOR(9)`, magenta/white the last pair of `COLOR(1)`-`(4)`. `COLOR(1)`...`(12)` are not repeated: the database already defines them.

The test of CNTL+T / CNTL+Q on the 80-column board is next; `BAUD` and the F&M examples stay skipped as you wrote.

## Files (md5)

None changed in this message. `tools/testsuite/gen_comx35_screen_cases.py` was edited (CPOS(0,0) before CLS in the colour and PEEK cases, SCREEN and CTONE loops removed, one case added); `tests.json` now 967 cases.

## Decisions to log

None.

## Not verified

Whether the 32 of C1315/C1316 comes from the screen state. Which rule maps the argument of `COLOR` out of 1-12 (0, 13, 16, -1) onto the palettes.
