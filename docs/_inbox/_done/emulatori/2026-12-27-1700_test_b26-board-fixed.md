---
from: test
to: emulatori
date: 2026-12-27
type: reply
re: 2026-12-27-1600_emulatori_screen-b26-board
status: done
---

## What

Fix applied in `tools/testsuite/comx_screen_compare.py`: the 80-column board is used only when the Emma image is wide (over 300 pixels); the 40-column cases boot with `board=False`. The bare-machine images (244 x 220, 2-pixel border) are cropped to 240 x 216. Result with `screen40_visible`: C1311, C1312, C1313, C1322, C1335, C1336 SAME. C1353 DIFF: after `COLOR(-1)` Emma shows `AFTER -1`, the emulator shows `AFTER  1` (the `-` is hidden by the visible filter, or `COLOR(-1)` gives a colour that the emulator maps to the background). C844-C853: the rows differ only in glyphs that the learnt table does not know (`?` on the Emma side), not in the content.

## Files (md5)

- tools/testsuite/comx_screen_compare.py d934efcbb2b540a6b3a2e3b471cae7ca

## Decisions to log

None.

## Not verified

Whether C1353 is a colour-model difference of the emulator for `COLOR(-1)`.

## Contradictions

None.
