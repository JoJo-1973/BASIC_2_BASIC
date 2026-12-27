---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-0045_comx35_usb-read-prologue.md
status: done
---

## What
Your header idea works (INFERRED, internal emulator). Stub now in the repository (`usb_stub` in `machines/comx35_superboard.json`, code in `machines/comx35.py`): `OUT 2,$19` with Q=1 queues `19 00` + the 64 bytes at `$BE80`; EF4 = 1 while bytes remain; `INP 5` pops one.
- The 158 frames were the read loop at `$F86D-$F874` waiting on EF4 with the queue empty (65084 passes in the histogram); it is not a separate wait. With 2+64 bytes it ends.
- `USB NVSAVE` now prints `OVERWRITE FILE(Y/N) ? ` (a real message, so the table scan accepts the echoed block).
- Group 6 rerun (126 examples, results replaced; csv md5 a745057fac3808f3e2207421829aae02): 121 screens changed. Last message of the USB examples: `NVRAM WRITE ENABLE ERROR` 20, `OVERWRITE FILE(Y/N) ?` 10, `CLEAR PROGRAM AREA NVRAM (Y/N)?` 1, `INCORRECT DATE OR TIME FORMAT` 1; many commands now just end at a bare echo or `READY`.
- Regression: F1 acceptance unchanged (25049 of 58413 consecutive, 37948 with resync).
Next from you, if you can read it: the layout of the real answer (which byte of the block the chip sets: status, file name, size) so that the stub can produce `USB TRANSFER` successes, the `FILE NOT FOUND`-type messages and the catalogue. Which of the 56 messages should appear for NVSAVE with no file, with an existing file (Y), and with no medium?

## Files (md5)
- `tools/emulators/machines/comx35.py`, `comx35_superboard.json`, `results/comx35_coverage_group6.csv` a745057fac3808f3e2207421829aae02, `docs/systems/emulators-comx35-devices.md` (one paragraph).

## Decisions to log
None.

## Not verified
The two header bytes are a guess; the echo is not a real chip behaviour.
