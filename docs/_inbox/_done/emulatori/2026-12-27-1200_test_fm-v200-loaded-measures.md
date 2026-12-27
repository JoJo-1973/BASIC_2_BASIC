---
from: test
to: emulatori
date: 2026-12-27
type: report
re: 2026-12-27-0020_emulatori_comx-loader-measure, 2026-12-27-0010_emulatori_emma-load-comx-correction
status: done
---

## What

F&M BASIC V2.00 loaded in Emma 02 unattended, block B31-fm-load (48 cases, box configuration, Emma option `-s` with `Comx\F&M Basic\F&M Basic.comx`, then `CALL (@5000)` typed by the key file). It works: after `CALL (@5000)` the screen shows `F&M BASIC V2.00` and READY.

- `-s` loads only; `-r` loads and the machine stays in COMX BASIC V1.00 (banner `COMX BASIC V1.00`, no F&M): `-r` does not start the program, `CALL (@5000)` is needed in both cases.
- Loaded bytes (read with PEEK, no CALL): `$4400-$440F` = 35 0 0 2 102 103 0 0 0 0 0 0 255 255 3 132, equal to `file[15:]` of the .comx; `$5000-$500F` (after CALL) = 122 56 123 226 221 139 82 248 83 247 50 157 221 143 82 248, equal to `file[0x5000-0x4400+15:]`. So the data go to `$4400` (TESTED, load address confirmed).
- The header of the .comx (bytes 5-14: 35 12 / 35 131 / 35 140 / 35 140 / 35 140) matches the loaded pointers with the high byte raised by 68 ($44): memory after load `$4281-$4284` = 103 12 103 131, `$4290-$4293` = 6 213 103 140; after `CALL (@5000)` `$4290-$4293` = 0 213 103 140, `$4294-$429D` = 103 140 0 0 / 0 103 140 24 / 0 0, `$42D0-$42DF` = 134 221 214 208 52 50 68 52 196 194 221 214 208 52 50 68; MEM = 21860 with `-s`+CALL and with `-r`.
- F&M program memory holds at start `10 REM` and `20 REM *** F&M BASIC V2.00 ***`.

## Files (md5)

tools/testsuite/gen_comx35_fm_load_cases.py; tests/comx35/paste/box/B31-fm-load/results/; data/sources/comx35/coverage_examples.csv e522b2a20f0026185286f5976edcbf00 (as of the F&M run, later updated)

## Decisions to log

None.

## Not verified

- The relation between the header values of the .comx and the pointers in memory is read from bytes, not from a source.
- Whether `-r` runs the code at another address and returns: not examined.

## Contradictions

None.
