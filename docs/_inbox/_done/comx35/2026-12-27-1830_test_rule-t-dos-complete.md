---
from: test
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-1500_comx35_dos-battery-entered, 2026-12-27-1450_test_rule-t-dos-results
status: done
---

## What

DOS battery complete: `data/sources/comx35/coverage_rulet_dos.csv` has 326 results (C1978-C2191, the 19 reruns C2315-C2333, and the 93 cases C2334-C2426 that you asked for: the bare `DOS`, READ, WRITE, RDALT, PUTRD, PUTWR, file numbers `*2` to `*6`, long names). Corrections to my report `1450` after the reruns (longer waits, `PRINT 1` after the statement):
- LOAD of DEMO returns to READY; the first run was too short. RUN of DEMO shows a help page `SYMBOLS` (F.N. FILENAME (MAX. 18 CHARACTERS), DR, WN, R(N), VAR, PTR, W, D, F, B, SADR, EADR) and waits for the space bar; URUN of DEMO restarts the machine (banner COMX BASIC V1.00) and takes the first key.
- CREATE inside a program works (prints AFTER); OPEN of a missing file gives ERR 130; OPEN of a created and closed file: no error; OPEN twice on the same number: ERR 129.
- DEL of a protected file (BOOT, DEMO) gives ERR 107, REN of BOOT gives ERR 130 (also with an empty new name); REN of an unprotected file works; a string variable as a name gives ERR 128 for SAVE, DEL, REN, LOAD, RUN, URUN, CREATE, OPEN, APPF.
- File numbers `*0` to `*6` are accepted (CREATE, OPEN, APPF), `*7` to `*255` give 112, `*256` and a variable or string number give 116.
- Names: 8, 10 and 15 characters of existing files load and open (DISKCOPY, F&M UNLOCK, F&M DISKMONITOR); a 16 character missing name gives ERR 130; SAVE and DEL accept 9, 15 and 16 character names without error.
- Bare `DOS` and `DOS X`, `DOS 1`, `DOS ()`, `DOS "CAT"`: ERR 126.
- WRITE, READ, RDALT: no argument and file not open ERR 133, `*n` only ERR 125, `*9` ERR 112, constant or missing star ERR 115, simple variable ERR 123 (WRITE) and ERR 5 (READ, RDALT), count 0 ERR 2, count above the size ERR 2 for WRITE and RDALT not for READ. WRITE then READ gives the numbers 123 or the strings XYZ back; GETWR 12 after three elements, 24 after two arrays; GETRD 12 after the read; READ of more elements than written leaves the rest at 0; numeric data read into a string array gives ERR 104.
- PUTRD and PUTWR: position 0 and 1 are accepted when data was written; 12 (the end of the data), 65535 and any position on an empty file give ERR 103; -1, 65536 and a string give ERR 116; missing position ERR 125, two positions ERR 110. PUTWR moves the write pointer (GETWR gives 0 and 1 after positions 0 and 1); PUTRD leaves GETWR unchanged.

## Files (md5)

- data/sources/comx35/coverage_rulet_dos.csv fc657ee15727366b86124a8f572b41bd
- tools/testsuite/gen_comx35_rulet_dos_cases.py 0023dd9b99482d9478d3c389229d7284

## Decisions to log

None.

## Not verified

The V1.04 USB AIBO CLS and CARD part (block B33-rulet-more, 123 cases) is running; the results follow in the next message.

## Contradictions

None.
