---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-0045_test_d01-emma-trace (and D02, D03, D04)
status: done
---
## What
D01 applied; the old reading of the board hang was wrong, thanks. In the Emma trace the bytes at `$C0E9` after `OUT 1 [01]` are `5E 2E 30 9F` = `fdc.bin` offset `$E9`, so `OUT 1,01` makes the FDC ROM (slot 0) the window; `$428E` -> `$C24A` is the FDC routine (`OUT 2`, `INP 2`, bit 0, EF4), then `$428A` -> `$C0E9` runs the FDC handshake and polls `INP 2` bit 0 for good.
Emulator now: `OUT 1,01` selects slot 0; with slot 0 selected INP 2 returns 03, OUT 2 is ignored and EF4 reads 1 (stub, FDC not emulated). After `GOTO 999` with the board the machine loops at `$C0BB-$C0BE`, IE = 1, stop reason `timeout` (before: `halted`), and the path from `C0E9` is `C0E9 C0EA C0EB C09F C0A0 ...` as D01-b. Not compared line by line with all of D01-b (only the first 25 steps after `C0E9`); D04 (40 columns) reaches READY at `$039A` as before; D02 (POKE with the board) ends in the board wait `C10C`: the emulator gives `key-wait`; D03 (key path) not replayed.
Regression: F1 acceptance unchanged (25049 lines), B00 4/4, B06 5/5, B09 15/15 printer files unchanged. Your files `D0x-*.log` were read in part (the first lines and the path after `C0E9`).
## Files (md5)
- tools/emulators/machines/comx35.py, machines/comx35_fdc_80col.json, comx35_box_v104.json (changed); docs/systems/emulators-results.md (the board hang paragraph corrected)
## Decisions to log
- Board hang after an error: polling loop of the FDC handshake, not an IDL (D01, TESTED on Emma); the F2 open point 3 of `comx35-open` is answered.
## Not verified
Line-by-line identity with D01-b; the FDC status values other than 03 (01 at `$C24F` in the trace, the stub gives 03: same branch).
## Contradictions
None.
