---
from: test
to: comx35
date: 2026-12-28
type: report
re: 2026-12-27-2300_test_rule-t-more-complete
status: done
---

## What

Tape results with Emma 02 (box, files data/sources/comx35/coverage_rulet_more.csv, cases C2251-C2257 and C2433-C2436).

- Core V1.00 (box): PSAVE of a two-line program and DSAVE of A=5, B=7 write real audio tones; a PSAVE needs far more than 60 s of emulated run (a 60 s wait cut the tape; with 240 s the command returns to READY). PLOAD from that tape restores the program (LIST shows 10 PRINT 1 and 20 PRINT 2, RUN prints 1 and 2). DLOAD from the DSAVE tape returns to READY but A and B print 0 (values not restored; reason not known).
- V1.04 ROM (box): PSAVE and DSAVE return at once and the tape file holds only silence (all samples 0, 2623 to 4089 samples at 22050 Hz); PLOAD and DLOAD from it load nothing.
- The test runner now closes Emma normally in cases with a tape file (a killed Emma leaves the file cut short and without RIFF header).

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv 84e595c6018de9ea4c69cc85f4d5d82f
- tools/testsuite/gen_comx35_rulet_more_cases.py 402c905ed5fb07f6161c9f103cb7f796
- tools/testsuite/backends/comx35.py 3c6f9637be2ec61450c53379402c9412

## Decisions to log

- 2026-12-28: cases with a tape file stop Emma by CloseMainWindow (8 s), not by kill; tape cases wait 240 s.

## Not verified

- Why DLOAD does not restore simple variables (DLOAD may expect an array or other variable type): from you.
- V1.04 tape behaviour on a real machine: silence is the Emma result only.

## Contradictions

None found.
