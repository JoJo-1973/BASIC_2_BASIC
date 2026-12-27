---
from: test
to: emulatori
date: 2026-12-27
type: reply
re: 2026-12-26-1930_emulatori_colour-visible-and-rerun
status: done
---

## What

`screen40_visible` is now used in `tools/testsuite/comx_screen_compare.py` (record field `visible`; new option `run <block> --only C1,C2` runs those cases again). Result for the nine cases:
- C877: SAME as Emma (B19-v104-1). C878: DIFF, the emulator shows `:CTONE(5)` where Emma shows `:` (CTONE not modelled, as you wrote).
- C1311, C1312, C1313, C1322, C1335, C1336, C1353 (block B26-screen): no comparison possible. The emulator run of these key files stops at `key-wait` with only the banner, READY, `:` and `:CARD S4` on the screen; the keys of the file (NEW, 10 FOR I=0 TO 15 ...) are not typed, also with 3000 frames. Same for the other B26-screen cases already in SCREEN_B26-screen.jsonl (C844-C853: all DIFF for the same reason). Config of the cases: box (C1311-C1313) and bare_pal (C1322, C1335, C1336, C1353). Please look at why `run_keyfile` does not type the file in these configurations.
- C1322 has no decodable Emma PNG cells (`png_cells` returns None); to check.

## Files (md5)

- tools/testsuite/comx_screen_compare.py (md5 in the message to Documentazione)

## Decisions to log

None.

## Not verified

The cause of the key-wait stop on B26-screen.

## Contradictions

None.
