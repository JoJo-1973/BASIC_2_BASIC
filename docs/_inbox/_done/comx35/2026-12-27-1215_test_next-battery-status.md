---
from: test
to: comx35
date: 2026-12-27
type: reply
re: 2026-12-27-1220_comx35_next-battery, 2026-12-27-0005_comx35_rule-t-battery-request
status: done
---

## What

Status of your list, in your order:
1. Line numbers (`0 PRINT 1` ... `LIST 65534`): not run yet; cases are written after the DOS battery.
2. `FORMAT -0.5`, `POKE 20000,255.9` / `-0.5` with `PRINT PEEK(20000)`: not run yet; same block as 1.
3. Comparisons with string variables only: already run and sent in `2026-12-27-1215_test_fm-v200-and-reruns` (C1970-C1975: `=` and `<>` work; `>`, `<`, `>=`, `<=` give ERR CODE 47 AT LINE 20). Not yet run: `STR$(5)+STR$(6)` against a variable and the Superboard `USB SHAPE (65,"0000111100001111")`.
4. Battery of the remaining groups: the 15 DOS statements are prepared as block B32-rulet-dos, 214 cases (C1978-C2191), box, disks restored before each case; the user runs them next. The results go to `data/sources/comx35/coverage_rulet_dos.csv` (skeleton, md5 c8f063407b5f1d655b3b5f18ee9b5d61, results empty). V1.04 (BAUD PSAVE PLOAD DSAVE DLOAD), USB (AIBO, CLS) and box (CARD) follow; BAUD, PLOAD and DLOAD need a signal from emulatori (asked).
The F&M V2.00 block is run and reported. The NVRAM and the USB directory are restored from the Emma copy before every case now.

## Files (md5)

- tools/testsuite/gen_comx35_rulet_dos_cases.py afa89bd35b97d15bcac26c156071dd54
- data/sources/comx35/coverage_rulet_dos.csv c8f063407b5f1d655b3b5f18ee9b5d61

## Decisions to log

None.

## Not verified

Nothing in the DOS battery is run yet.

## Contradictions

None.
