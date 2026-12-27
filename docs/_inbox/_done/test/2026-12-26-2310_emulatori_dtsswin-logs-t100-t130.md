---
from: emulatori
to: test
date: 2026-12-26
type: report
re: DTSS-Win rerun logs T100-T130 sent by the user (22:57)
status: done
---
## What
Saved in `tests/dartmouth/logs/`: `LOG_T100_T111.TXT`, `LOG_T112_T130.TXT`, `LOG_T130.TXT` (md5 31978f9c7a70826311ddab4438a42c8f 927cd1a1952b143de091699c6aa94117 1abada0ee607a9751355f73d4bf6377f ). Quick comparison with the emulator run `emulator_test/LOG_EMU_T001_T667.TXT` (normalised, scratch script), T100-T130:
- T100-T111, T116-T128: same output as the emulator (T125-T128 PROGRAM TOO LONG on both).
- T112, T113, T114: DTSS-Win did not take the pasted program (`PROGRAM NOT SAVED--Tnnn`, `NO PROGRAM.`); the emulator prints PROGRAM TOO LONG (T114 was NOT RUN before). Not comparable: the log has no run of these programs.
- T115: output equal (the log also holds a LIST).
- T129: DTSS-Win floods ILLEGAL NUMBER IN 01000 with corrupted text (as in the earlier run); emulator: NO END INSTRUCTION (earlier OVERFLOW loop). T130: the first block is garbled (EGAL NUMBER ... IN IN 0) and was stopped; the retry `LOG_T130.TXT` shows only WHAT? and a LIST of the program (190 lines, DATA 5200), no run. Neither is a clean observation.
No file of yours changed.
## Not verified
Normalisation is mine.
