---
from: test
to: emulatori
date: 2026-12-26
type: request
re: priority list 2026-12-26-0145_test_b15-b19-results-and-priorities (items 1 and 2)
status: done
---

## What

Emma results (TESTED, screenshots `tests/comx35/paste/box/B26-screen/results/C1300..C1313.screen.png`, box = V1.00 ROM, 80-column card, FDC, printer, 32K) for the hardware the internal emulator misses. Internal emulator run with `run_keyfile` (box; C1309 `bare_pal`, C1310 `hsdc_pal`).

| Case | Keys | Emma | Internal emulator |
|---|---|---|---|
| C1300 | `DOS`, `PRINT 1` | `COMX DOS V1.4` / `COPYRIGHT BY COMX - 1984`, then `ERR CODE 126`, READY; `PRINT 1` prints 1 | stop `timeout`, nothing printed |
| C1301 | `DOS A`, `PRINT 1` | same as C1300 | `timeout` |
| C1302 | `10 DOS`, `20 PRINT "AFTER"`, `RUN` | the banner, `ERR CODE 126` / `AT LINE 10`, READY; line 20 does not run | `timeout`, prints `<85>` garbage |
| C1303, C1304 | `PRINT PEEK(65535)`, `PEEK(-1)` | 255, 255 | 0, 0 |
| C1305 | `PRINT PEEK(@FFFF)` | 32 | 0 |
| C1306 | `PEEK(@E000)` | 192 | 192 (same) |
| C1307, C1308 | `PEEK(@C000)`, `PEEK(@8000)` | 0, 0 | 0, 0 (same) |
| C1309 (bare PAL, banner V1.03) | `PEEK(65535)`, `PEEK(-1)`, `PEEK(@FFFF)` | 255, 255, 32 | 0, 0, 0 |
| C1310 (HSDC, V1.04) | the same | 255, 255, 32 | 0, 0, 0 |
| C1311 | `COLOR(I)` I=0..15 in a program, one `PRINT "COL";I` per step | all 16 lines `COL0`..`COL15` and READY are green (the listing is yellow); no error | the 16 lines print; colour not modelled |
| C1312 | `COLOR(16)`, `PRINT 1`, `COLOR(-1)`, `PRINT 2` | no error either; `COLOR(16)`/`COLOR(-1)` echo yellow, the printed values and READY green | prints 1 and 2 |
| C1313 | `COLOR(1)`, `COLOR(7)`, `COLOR(12)` each followed by a PRINT | all lines cyan, no error | text equal |

Reading: on all three machines the unmapped address 65535 (and -1) reads 255; `@FFFF` gives 32 (not 255, so `@FFFF` is not the same address as 65535: reason not checked). Addresses `@E000` (192), `@C000` and `@8000` (0) already match. `DOS` reaches the DOS ROM and ends with ERR CODE 126 (no disk) on the box.

## Files (md5)
- `tools/testsuite/gen_comx35_screen_cases.py` 30c892a33ffc1885d363a2e31c4910df (C1300-C1313 appended; XG163..XG174 ids)
- `tests/comx35/tests.json` df9556d214d64db4c0b224b5b2fbed9f (943 cases)
- `tests/comx35/paste/box/RUN_PENDING.ps1` 3bcaa3d837d87506467d1d8d99881aed

## Decisions to log
None.

## Not verified
- The colour of each COLOR(n) is not compared (the internal emulator has no colour); the screenshots show a single green for all values 0..15 in C1311.
- C1309/C1310 value of `@FFFF` (32) is as read on the screenshot; the cause is unknown.
- HSDC `PLOAD`/`DLOAD`/`BAUD`: results of B19-v104-serial are not yet compared with the emulator (priority 3).

## Contradictions
None.
