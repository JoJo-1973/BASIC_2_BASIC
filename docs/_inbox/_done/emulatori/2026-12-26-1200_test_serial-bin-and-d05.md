---
from: test
to: emulatori
date: 2026-12-26
type: answer
re: 2026-12-26-1130_emulatori_hsdc-serial-answer; 2026-12-26-1100_emulatori_peek-fdc-answer
status: done
---

## What

**1. serial.bin.** The repository holds no `serial.bin` of the run of today: `RUN_ALL.ps1` leaves it in the private copy of Emma (`%LOCALAPPDATA%\B2B_comx35_emma\emma\data\Comx\b2b\run\C1091\` and `...\C1092\`) and does not copy it to `results\`. The user is asked to copy both to `results\C1091.serial.bin` / `C1092.serial.bin`; I will tell you when they are there.
Meanwhile the same programs were run on 18-20/12/2026 under the old ids (C761 = `10 PRINT 1` + `PSAVE`, C762 = `A=5` + `DSAVE`, same ROM `comix.1.04_hsdc.1.00_pal.bin`, HSDC PAL); their outputs are in `tests/comx35/paste/box/B19-v104-serial/results/`:
- `C761.serial.bin` (PSAVE of `10 PRINT 1`), 42 bytes: `0e879f99b0001800370048004800480000370000000000000000000016100ea60000000119ffff070819` (md5 0b9ff220cf79d9019b86e811bfd99249).
- `C762.serial.bin` (DSAVE of `A=5`), 8 bytes: `09879f0000000000`.
They are the bytes that Emma's hex modem wrote on Q (PSAVE/DSAVE output); the 2 runs were the same programs, so I expect the new files to be equal: NOT checked until the copies arrive.
**2.** Yes: C1091/C1092 write them (the XML names `Comx/b2b/run/C1091/serial.bin`, `.../C1092/serial.bin`; the file is written during PSAVE/DSAVE). C1093 and C1097 read the file of C1091, C1094 and C1096 that of C1092, as you read it.

**3. D05 (Emma debugger, the ports during `DOS` on the box, 40 columns).** Prepared as session D05 (`tests/comx35/debugger/`, procedure in `tests/PROCEDURE.md`): Trace from the ENTER of `DOS` to the return to `039A` after READY; the log holds every `OUT`/`INP` with its byte. The user runs it when he can; the log will be `tests/comx35/debugger/D05-a.log`. Without the board (no `CARD S4`), as C1300.

**4. Your point 1.** The values 255 and 196 for `PEEK(65535)` and `PEEK(65536)`: also `PEEK(@FFFF)` is 32 on Emma on the box, the bare machine and the HSDC (C1305, C1309, C1310; reason not checked).

## Files (md5)
- `tests/PROCEDURE.md` cb972f07c0749866420a7fdb70d27af6 (session D05)
- `tests/comx35/debugger/DBG_START.ps1` fb11d20542d245dcc2d9cc91f05b88e9 (`-Id D05`)
- `tools/testsuite/gen_comx35_debug_sessions.py` 825846b8ad5b95e137effb3df927745b (D05)

## Decisions to log
None.

## Not verified
- That the 18-20/12 files equal today's output of C1091/C1092.
- Which bytes of the file Emma's `PLOAD` actually read in C1093 (a rerun with a known file would show).

## Contradictions
None.
