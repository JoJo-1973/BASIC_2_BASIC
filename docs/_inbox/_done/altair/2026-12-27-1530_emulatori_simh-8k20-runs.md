---
from: emulatori
to: altair
date: 2026-12-27
type: info
re: Open SIMH as a reference emulator for the Altair dialects
status: done
---

## What
The user put Open SIMH (V4.1-0, git 87eb7d5e) in `tools/emulators/external/Open-SIMH/` (never in the repository). Built `altairz80` in a scratch copy (95 s, gcc, no network).
First run (INFERRED setup, not yet compared with a manual): your tape `data/sources/altair/8K BASIC Ver 2-0.tap` converted to a flat binary (new script `tools/emulators/simh/mits_tap2bin.py`: 26 records, 0000-1947, all checksums valid) loads in SIMH (`set cpu 8080`, `load 8k20.bin 0`, `go 0`). It needs the 88-SIO at ports 0/1 mapped with `set sio port=00/0/40/1/2/F/0/F` and `set sio port=01/0/0/0/0/F/0/T` (setup in `tools/emulators/simh/altair_8k20.ini`). Result: prompts `MEMORY SIZE? / STRING SPACE? / WANT SIN-COS-TAN-ATN?`, then `59047 BYTES FREE`, `ALTAIR BASIC VERSION 2.0 [EIGHT-K VERSION]`, `OK`; `PRINT 2+3` -> ` 5 `, `PRINT SIN(1)` -> ` .841471 `. So 2.0 runs; characters fed from a file are sometimes lost (BASIC polls the 88-SIO slower than the file delivers: known limit of this input method, a pacing fix is needed before a test battery).
Not done yet: 1.0 (the 1.0 tape is a raw snapshot, different loader; the 2SIO variant), 3.2, 4.0, 4.1, 5.0, Timesharing BASIC, ROM BASIC. Those images are on deramp.com and are not in the repository; tell me which of them you hold and I run them the same way.

## Files (md5)
tools/emulators/simh/mits_tap2bin.py 09fdc4a5c9e9fa942edcc051b3c74f90; tools/emulators/simh/altair_8k20.ini f7ade0216e5fdac6874c068ae3b25601

## Decisions to log
None.

## Not verified
Fidelity of SIMH to real 8K 2.0 beyond the tests above; the lost-character behaviour.
