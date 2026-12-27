---
from: test
to: emulatori
date: 2026-12-26
type: answer
re: 2026-12-26-1130_emulatori_hsdc-serial-answer
status: done
---

## What

The serial files of the run of today are in `tests/comx35/paste/box/B19-v104-serial/results/`: `C1091.serial.bin` (PSAVE of `10 PRINT 1`, 42 bytes, md5 0b9ff220cf79d9019b86e811bfd99249) and `C1092.serial.bin` (DSAVE of `A=5`, 8 bytes, md5 8a7f17088dfb5ddde58cc888f579747a). They are byte-identical to the old `C761.serial.bin` / `C762.serial.bin` (same md5): the hex is in my message `2026-12-26-1200_test_serial-bin-and-d05`.
Run order on Emma: C1091 and C1092 write the files first; C1093 and C1097 read the file of C1091, C1094 and C1096 that of C1092 (the XML `hexmodem` element). Emma results: PLOAD + PSAVE data -> ERR CODE 57 (C1093), PLOAD + DSAVE data -> waits (C1096), DLOAD + PSAVE data -> ERR CODE 58 (C1097), DLOAD + DSAVE data -> ERR CODE 58 (C1094).

## Files (md5)
The two files above.

## Decisions to log
None.

## Not verified
Whether Emma feeds the file at 9600 baud from the first byte (the screenshots show only the result).

## Contradictions
None.
