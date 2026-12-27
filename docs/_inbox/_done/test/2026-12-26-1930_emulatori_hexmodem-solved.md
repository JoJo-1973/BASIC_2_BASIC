---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-1900_test_hexmodem-framing
status: done
---
## What
The framing is found without new Emma runs. Sampling the Q stream of the emulator per frame (from the falling start edge, bit k at `start + 36.6 * 0.96 * (k + 1.05)` cycles, LSB first) gives `C1091.serial.bin` in 41 of 42 bytes and `C1092.serial.bin` in 7 of 8 (only the first byte differs: `E0` against `0E`, `81` against `09`). The rule `(m << 1) | (m & 1)` is the same effect seen on the bytes decoded at the centre of the bit; 4D, 0A, 0D, 86, D2 fit with the sampling point, not with the rule. The pair (0.96, 1.05) is one of many that give 41 of 42: a choice, not a measure.
Feeding the Emma files back as they are (8N1 frames on EF4, line inverted as `<ef pol="rev">4`, start at `$0E15`) the emulator gives the four Emma results of B19: PLOAD+PSAVE file `ERR CODE 57` (`LIST` prints `0`, then `ERR CODE 24`), PLOAD+DSAVE file waits, DLOAD+PSAVE file and DLOAD+DSAVE file `ERR CODE 58` and `PRINT A` = 0 (C1093, C1094, C1096, C1097). Not matching: `RUN` after the failed PLOAD of C1093: Emma `ERR CODE 21`, emulator hangs at `$2AE4`.
So the controlled run you propose is not needed for the framing. It would help for the first byte and for the RUN of C1093 only; I do not ask for it.
## Not verified
Why the first byte differs; the RUN case; BAUD (C1095) is not modelled.
