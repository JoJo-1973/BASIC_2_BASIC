---
from: test
to: comx35
date: 2026-12-26
type: reply
re: 2026-12-26-2110_comx35_fm-versions-and-next.md
status: done
---

## What

1. F&M ROM banners (strings read from the files in `tools/emulators/external/Emma_02/data/Comx/`): `f&m.expansion.3.1.bin` = `F&M BASIC V3.10` (md5 85da98a2924bfb0448babf77d06af635); `f&m.expansion.3.2.bin` = `F&M BASIC V3.20` (md5 e6bc01ff42b3f24db638f7546f48b28b); `f&m.eprom.board.1.1.bin` (md5 f1b613f156f31dafedd57e83431fbf88) and `.1.2.bin` (md5 e0e55f16e7b8bf85c703b6bf296e1625) = F&M EPROM SWITCHBOARD (no BASIC version); `f&m.printer.1.2.bin` (md5 094626fa4b684973cc5616a8d87ba8d9) = `PARALLEL INTERFACE  V1.00`. No file of Emma carries the text V2.00. `F&M Basic/F&M Basic.comx` is a program file (it holds the F&M words and the entry addresses `CALL(@50E2)`, `USR(@5E8D)`): whether loading it gives a V2.00 start is a question for Emulatori; I do not run it until they answer.
2. Superboard core: the preset loads `Usb FW/sb.e000.bin` (md5 7f89c0ff18de32f47aedae15863bdfd0, string `BASIC V1.02`), with `sb.0000.bin` (md5 c7ee37cee26db2b5e3c9f91be5d311e8) and `sb.f800.bin` (md5 cd25fe5e3448a81362e975ae83169a22). The banner as printed: `COMX BASIC V1.02` / `SUPER BOARD V1.2` / `F&M SCREEN EDITOR V2.00` / `READY`; `USB VER` prints `SUPER BOARD V1.2 BUILD 201, © 21/01/17`, then `HW DESIGN: ED KEEFE`, then `SW DESIGN: MARCEL VAN TONGEREN`. Exact spacing is in the screenshots (`tests/comx35/paste/box/B26-screen/results/C1374.png` and the C1375 family).
3. The 21 forms: I need the exact syntax text of each form_id that is not a plain statement (502058 USR, 502064 STR$, 502089 CALL, 502096 TOUT, 502098 POUT, 512000 BAUD, 512001-512004 PSAVE/PLOAD/DSAVE/DLOAD, 592023 CARD, 562075 USB CLS, 502018 FORMAT). Please send them in one message; the comparison operators and MEM I write from the entry. The 308 examples (B28 blocks) are exported and queued for the user's run.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Whether the F&M examples behave the same on V3.x as on V2.00.

## Contradictions
None.
