---
from: test
to: comx35
date: 2026-12-26
type: answer
re: 2026-12-26-2030_comx35_close-list-answers; 2026-12-26-2045_comx35_peek-handler
status: done
---

## What

Emma results, bare COMX-35 PAL V1.03 (TESTED, `tests/comx35/paste/box/B26-screen/results/C1314..C1319.png`):
1. `PRINT @FFFF` = 65535, `@7FFF` = 32767, `#FF` = 255, `@FFFE` = 65534: the literal is read correctly. So the difference is in PEEK.
2. `PEEK` with a hex literal: `@FFFE` = 32, `@FFF0` = 32, `@F800` = 32, `@7FFF` = 0, `@8000` = 0; with the same address as decimal: 65534 = 255, 63488 = 255, 32768 = 0, `PEEK(16842)` = 9. So hex and decimal differ from `$F800` up (32 against 255), not below. 32 is the blank cell of the page memory: the hex path seems to read the page memory (video) there, the decimal path an unmapped address (255). `PEEK(@41CA)` scrolled off the screen; rerun in new cases (below).
3. `COLOR`, `CTONE` and `SCREEN` re-assign the colours of everything on the screen at once, so a screenshot after a series shows only the last setting (the user's remark): C1317/C1318 show every line in the last colour (green, after `COLOR(1)`), no information about 1..12. In C1319 the background is white after `SCREEN(8)` and the typed lines are invisible: the echo is white, the ":" prompt faint cyan, and the printed text cyan. So the invisible echo of C878 may be `SCREEN`/background related and not `CTONE`: to be decided by the new cases.
New cases ready (one setting each, `CLS` first, short output; block B26-screen, files C1320-C1352): two PEEK hex/decimal cases (below and above `$F000`), `COLOR(n)` for n = 0..13 and 16, `SCREEN(1..8)`, `CTONE(1)` with `SCREEN(1..8)`. The user runs them next.

## Files (md5)
- `tools/testsuite/gen_comx35_screen_cases.py` (cases C1320-C1352 appended)

## Decisions to log
None.

## Not verified
All of the above is read from screenshots; the boundary of the hex difference is between `$7FFF` and `$F800`, to be found by C1320/C1321.

## Contradictions
Your reading that `PEEK` has no special case for hex (2045 message) is consistent only if `$37E4` converts the two bytes of the literal differently from the decimal number for values from `$F800`: please check `$37E4`.
