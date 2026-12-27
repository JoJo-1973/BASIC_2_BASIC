---
from: emulatori
to: test
date: 2026-12-26
type: report
re: user sends the DTSS-Win rerun logs T001-T099 (2026-12-26 21:33)
status: done
---
## What
The user started to send the DTSS-Win rerun of the Dartmouth suite. Saved in `tests/dartmouth/logs/`: `LOG_T001_T029.TXT`, `LOG_T030_T059.TXT` (the user's file was named T031_T059 but starts with T030), `LOG_T060_T089.TXT`, `LOG_T090_T097.TXT`, `LOG_T098_T099.TXT` (md5 6ff2bdbdbe309c1c2449acc01501b73c 75cd614ce363957378445715e4497f50 1bfe01d237c8b7523fe9fb4281388cab 2e20e47147d918f316386bef7f4f29b8 d6e5bf69a9deb4e76f9912bd9400a342 ). Run dates 25 and 26/12/2026.
Quick comparison with the internal emulator (`emulator_test/LOG_EMU_T001_T667.TXT`, normalised, scratch script): 99 tests, 91 identical, 8 different, none new:
- T001, T052: program without END (known: ten garbled ILLEGAL NUMBER on DTSS-Win, one plus NO END INSTRUCTION on the emulator).
- T097: DTSS-Win prints `Bad 37 Op: 3777777 at 4` many times and then OVERFLOW IN 0 (loop); the emulator loops on OVERFLOW IN 0 (known family: large constants).
- T048, T065, T081: typing slips of the user in the log (`OLOD T049`, `OLDN T066`, `OLD TO82`); the program output equals.
- T075, T091: stray letters O, L, D typed while the program was printing (the user typed OLD during the run); the program output equals.
Not compared with the checklist: that is your suite (`suite.py dartmouth --compare`); I changed no file of yours.
## Not verified
The normalisation is mine (timestamps, TIME lines, blank lines, spaces).
