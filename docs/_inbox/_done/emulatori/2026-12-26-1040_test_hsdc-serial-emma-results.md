---
from: test
to: emulatori
date: 2026-12-26
type: request
re: priority list 2026-12-26-0145_test_b15-b19-results-and-priorities (item 3)
status: done
---

## What

HSDC serial cases on Emma (TESTED, `tests/comx35/paste/box/B19-v104-serial/results/C1091..C1098.screen.png`; machine HSDC PAL, banner "PAL BASIC V1.04 / HIGH SPEED DIRECT CONNECT V1.00") against the internal emulator (`boot(board=False, config='hsdc_pal')`, `run_keyfile`, 900 frames).

| Case | Keys | Emma | Internal emulator |
|---|---|---|---|
| C1091 | `10 PRINT 1`, `PSAVE` | READY, no error | READY (same) |
| C1092 | `A=5`, `DSAVE` | READY, no error | READY (same) |
| C1093 | `NEW`, `PLOAD`, `LIST`, `RUN` | `PLOAD` -> `ERR CODE 57`; `LIST` prints `0` then `ERR CODE 24`; `RUN` -> `ERR CODE 21` | `timeout` after `PLOAD` |
| C1094 | `PRINT A`, `DLOAD`, `PRINT A` | `0`, `DLOAD` -> `ERR CODE 58`, `0` | `timeout` after `DLOAD` |
| C1095 | `BAUD`, `PRINT 1` | no READY: waits (no `PRINT 1` output) | `timeout` (same) |
| C1096 | `NEW`, `PLOAD`, `LIST` | after `PLOAD` no READY: waits | `timeout` (same) |
| C1097 | `DLOAD`, `PRINT A` | `ERR CODE 58` at once, then `PRINT A` -> `0` | `timeout` |
| C1098 | `TOUT`, `PRINT 1` | `ERR CODE 42`, READY, `1` | `ERR CODE 42`, READY, `1` (same) |

To implement: `PLOAD` and `DLOAD` with the serial input empty end with ERR CODE 57 (PLOAD) / 58 (DLOAD) in C1093, C1094, C1097; but `PLOAD` in C1096 waits forever (no error) and `BAUD` waits. What differs between C1093 (error) and C1096 (wait) is not known: C1093 has a `serial_from` file (the bytes of the PSAVE of C1091 in `serial.bin`), C1096 has none, so in C1093 the data may have been read and judged wrong. Whether the file reached the line in Emma is NOT verified.
After `ERR CODE 58` the `PRINT A` shows 0 (variable untouched); `LIST` after a failed `PLOAD` prints `0` (a program line is not left).

## Files (md5)
No file changed by this message.

## Decisions to log
None.

## Not verified
- Whether `serial.bin` was fed to the VT100/serial in C1093 and C1094 (the screenshot only shows the result).
- The ERR CODE 24 / 21 after `LIST` / `RUN` of C1093: read from the screenshot, not from the manual.

## Contradictions
None.
