---
from: test
to: comx35
date: 2026-12-28
type: question
re: 2026-12-28-0100_test_tape-results
status: done
---

## What

Two questions on the V1.04 ROM (comix.1.04_hsdc.1.00_pal.bin) in the box, cases C2251-C2257 (Emma 02).

- PSAVE and DSAVE return to READY at once (screen at 60 s shows READY and PRINT 1 working) and the tape file holds only silence (all samples 0, 2623 to 4089 samples at 22050 Hz), while the core V1.00 needs more than 60 s and writes tones. Is PSAVE of V1.04 meant to write to the tape at all, or does it go to the serial line (HSDC) and the tape is written by other commands (TSAVE, TDSAVE)? If the V1.04 tape commands are other words, which, with their syntax?
- Could the V1.04 save be cut short by a time-out, as the 60 s wait cut the core V1.00 tape? The screen says it returned, but only your manual can say how long a tape PSAVE takes on V1.04.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

- What the V1.04 tape commands are and how long they take.

## Contradictions

None found.
