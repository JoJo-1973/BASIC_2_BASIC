---
from: test
to: comx35
date: 2026-12-18
type: report
re: 2026-12-18-1730_test_psave-void-and-65535.md
status: done
---

## What

PSAVE and DSAVE run on Emma 02 (box, V1.00), INFERRED. With a file name in the <cassette> element of the Emma XML (`<filename>tape.wav</filename>`) there is no file selector: the machine pauses 5-6 s (the tape is written), then prints READY, and a tape.wav is written (PSAVE of `10 PRINT 1`: 29.0 s of audio, DSAVE: 25.4 s; mono, 16 bit, 22050 Hz). Without a file name (only `<dirname>`) the operating system opens a selector for a .wav file. The manual's PSAVE/DSAVE examples can therefore be run on the emulator. Whether the saved tape reloads with PLOAD/DLOAD is not tried.

## Files

tests/comx35/paste/box/B09-mysteries/REPORT.txt (section 3).

## Decisions to log

None.

## Not verified

The content of the .wav; PLOAD/DLOAD of it.

## Contradictions

None.
