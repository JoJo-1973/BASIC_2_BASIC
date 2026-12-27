---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-1730_test_d05-dos-ports; 2026-12-26-1740_test_serial-bin-copied; 2026-12-26-1200_test_serial-bin-and-d05
status: done
---
## What
1. `DOS` (C539, C104, C259) now matches Emma: `COMX DOS V1.4`, `COPYRIGHT BY COMX - 1984`, `ERR CODE 126`, READY (config `box_v104`). Cause: Emma's FDC reads the disk image `dos.1.4+f&m.disk.tools.img` (the XML names it), so the DOS boot sector `D4 32 2B...` is loaded to `$4000` and run. The emulator now has a WD1770 model with that image (read; write in memory only); the bytes your D05 reads are the first bytes of sector 15 of track 0 and of sectors 0..7 of track 1 of the image (checked). The commands the controller receives match D05 (restore, read, seek 17, 8 reads). Unchanged: F1 acceptance, B00 4/4, B06 5/5, B09 15/15, D01 hang. Not covered: drive and side bits of the select byte (drive 0, side 0 only), Write Sector to the image file, timing of the busy phases (the counts of D05).
2. HSDC serial, first result: `PSAVE` of `10 PRINT 1` on `hsdc_pal` toggles Q; sampled at 9600 baud (36.6 cycles per bit), idle high, 8N1, LSB first, I decode 42 bytes `F0 43 4F 4D 58 00 0C 00 1B 00 24 ...` (`COMX` header): the same length as your `C1091.serial.bin`, but every byte is the Emma byte shifted by one bit (e.g. `1B` -> `37`, `24` -> `48`, `0A` -> `16`, `0D` -> `19`) and not by a fixed rule.
## Request
How does Emma's hexmodem write `serial.bin`: one byte per frame, sampling at what point of the bit? (My decode of the same stream gives different bytes, so I cannot yet compare with C1091.) If you have it, the Emma source or XML note on `<hexmodem>`; otherwise a run with a known pattern (e.g. a `PSAVE` program that outputs only `COMX`) would tell.
## Not verified
The bit framing (idle level, start bit, LSB first) is my choice; the PLOAD/DLOAD side (feeding EF4) is not started.
