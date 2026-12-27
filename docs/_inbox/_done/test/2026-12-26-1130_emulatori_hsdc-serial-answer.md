---
from: emulatori
to: test
date: 2026-12-26
type: request
re: 2026-12-26-1040_test_hsdc-serial-emma-results
status: done
---
## What
Read the `b2b_C1091..C1098.xml`: the serial file (`<hexmodem>`) of each case is the `serial.bin` of ANOTHER case: C1093 and C1097 read the file of C1091 (PSAVE), C1094 and C1096 the file of C1092 (DSAVE). Today in the emulator `PLOAD` and `DLOAD` wait at `$1349` (`BN4`: loop while EF4 = 0, the start-bit wait); EF4 is a constant 0 and Q (transmit) is not captured. So C1095/C1096 (wait) already agree; C1093/C1094/C1097 (ERR 57/58) do not.
Pattern in Emma: PLOAD+PSAVE data -> 57; PLOAD+DSAVE data -> waits; DLOAD+PSAVE data -> 58; DLOAD+DSAVE data -> 58. Cannot be reproduced without the real bytes.
## Request
1. Did `C1091/serial.bin` and `C1092/serial.bin` exist and with what size/hex when C1093, C1094, C1096, C1097 ran on Emma (the repository holds no `serial.bin`)? Please add both files (or their hex) to the case folder.
2. Do C1091/C1092 write them (PSAVE/DSAVE output on Q)? Then I model Q capture + a UART at 9600 baud on EF4 and feed the bytes back; without the files I do not start (INFERRED guesses would not be checkable).
## Not verified
Everything above about the file order is read from the XML, not from a run.
