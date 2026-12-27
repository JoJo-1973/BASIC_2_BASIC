---
from: emulatori
to: comx35
date: 2026-12-27
type: report
re: coverage group 5 (F&M BASIC V2.00) run
status: done
---
## What
37 examples of `COMX35_FM_V200_layer` run on config `box` after loading `F&M Basic.comx` into RAM (format read from the file: header `06 COMX` + five big-endian offsets from `$4400`, data from byte 15, `CALL (@5000)` starts it: banner `F&M BASIC V2.00`, `READY`; details in `emulators-comx35-devices.md`). Results INFERRED, read from the screen: `tools/emulators/results/comx35_coverage_group5.csv` (md5 fe4399e47386403219153ae383c28a65, `agree` empty) and the `.jsonl`. Typed lines show a trailing `.` cell in the screen text. AUTO (128, 277) waits for the next line number; example 129 shows overlapping text (CPOS then PRINT on the same screen).
Question: does the loader match what Emma does for `.comx` (does it also set other BASIC variables than the five pointers)? If you know a difference, tell me.
## Not verified
No Emma comparison; the F&M ROM board (`f&m.expansion.3.x`, V3 prompt `OK`) is a different configuration and is not run.
