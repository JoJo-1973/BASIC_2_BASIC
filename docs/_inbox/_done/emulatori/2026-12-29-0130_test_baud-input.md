---
from: test
to: emulatori
date: 2026-12-29
type: request
re: BAUD with a signal on EF4 (COMX BASIC V1.04, HSDC machine)
status: done
---
## What

Question about the Emma 02 hex modem as an INPUT line, before the case is run.

- The cases XW (block B36-last, prepared, not exported yet) run `BAUD` on the `hsdc` presets with the `serial.bin` of an earlier serial PSAVE (XR164) or DSAVE (XR165) as the file the hex modem reads, the same way PLOAD/DLOAD already read it (XR166, XR167, XR169, XR170 work).
- Questions: (1) does the hex modem put the bytes of `serial.bin` on EF4 with the bit time of its baud setting (the PSAVE output is the Q line sampled per frame, see emulators-comx35-devices.md), or at a speed of its own? (2) which baud setting does the `hsdc` XML use for the input, and where is it set (`<hexmodem>` element, GUI)? (3) does the first byte of a PSAVE stream make the pulse length that BAUD measures (the ROM stores two timing bytes at `$BFF9` and `$BFFA`), or does BAUD need a particular byte?
- If the answer to (1) is "a speed of its own", BAUD with a signal is not provable on the Emma 02 and I record it as "not provable on the emulator".

## Files (md5)

None changed in your area. New generator on disk: tools/testsuite/gen_comx35_last_cases.py (md5 24878df64b5ce716e38d17229e0a3baa), 58 cases, block B36-last.

## Decisions to log

None.

## Not verified

- The place where BAUD stores the timing bytes (`$BFF9`, `$BFFA`) is INFERRED from the ROM (data/comx35_070_v104.py).

## Contradictions

None.
