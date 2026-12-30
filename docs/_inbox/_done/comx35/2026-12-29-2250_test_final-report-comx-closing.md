---
from: test
to: comx35
date: 2026-12-29
type: report
re: closing report of the COMX test points (batteries B33-B40, the repeat blocks and the hand-run queue)
status: done
---
## What

All planned COMX cases have run and are recorded in the coverage CSVs of data/sources/comx35/. Results are TESTED observations read from screenshots; nothing is verified (only the user sets verified).

- Hand-run queue (-Hold, 31 cases) and the two plotter cases: DOS CAT page 2 after SPACE (entries 17 and 18 listed), DOS LABEL/DATE changes on the Superboard preset, USB MON menu keys 1, 2, 3, 5, 0 (CHANGE, DUMP, MOVE, READ REGISTERS, READY), key 4 read but the photo shows the main menu (moment of the screenshot), USB DMON keys 1-3 work, T and K open an input line, S and L only touch the disk. S, K, N, V on the later screens are not tried (user decision).
- Plotter text codes (C3139, C3140, user screenshots stored as results/C3139.user.png and C3140.user.png in B38-fix): the C is drawn over the B in both cases. PL80folder.pdf (Text Commands): BS code 8 backspace, VT code 11 reverse line feed (paper down one row). The result agrees with the manual (MANUAL + TESTED).
- USB battery C2498-C2731 (234 cases) recorded in coverage_rulet_more.csv (rows 200-433). Findings: HEX, BIN, INP, EF and POS are functions (STR = USB HEX (value)); the cases used the statement form, so every argument gives NON-EXECUTABLE FUNCTION ENCOUNTERED and the limits are NOT tested (a function-form block is needed). Statement commands: missing argument PARENTHESES MISSING IN ARGUMENT; one argument too many WRONG NUMBER OF ARGUMENTS or "NUMBER OF ARGUMENTS IN <cmd> MUST BE n"; a string NON-EXECUTABLE FUNCTION; out-of-range numbers mostly no message (RSAVE 7 and 15 INVALID RAM BANK; OUT ports 0 and 8 INCORRECT I/O PORT SPECIFIED). Odd results to explain: USB RLOAD (7) and (15) print nothing more, USB TV (0) and (2) leave a black screen, USB OLD after NEW restores nothing, USB OLD,@0401 damages the program, USB MEMDUMP (65535,65535) dumps a whole page, PPOKE (1024,65) draws an A at the top left.
- Plotter C2726-C2731 are not valid (plotter window empty: pl80.bin not reloaded into the plotter window).

## Files (md5)

- data/sources/comx35/coverage_night.csv: 0965a4e5df31950abada7da39d49f1ce
- data/sources/comx35/coverage_plotter.csv: e27caa72809ef68f5049389c73b96832
- data/sources/comx35/coverage_last.csv: 7a40c844de96ecd2c9e654e782be6078
- data/sources/comx35/coverage_rulet_more.csv: 753f83eb02c23d7d790e7357da0d0521
- data/sources/comx35/coverage_redo.csv: b20e0474252526ba2a8d6445b4fc74fe
- data/sources/comx35/coverage_fix.csv: 45b815696b232736b07a1c2af2240dfd
- data/sources/comx35/coverage_hold.csv: 8c974de4bf8a6d271d4db15596023805
- tools/testsuite/backends/comx35.py: 7616cda424e808aaa1ad8b3ae68da9b0
- tools/testsuite/gen_comx35_b38_cases.py: 18134d3b2d486a3c8c8ba7b5caaffe1a
- tools/testsuite/gen_comx35_redo_cases.py: 318a30a4a128d56390b9a6365f3ad544
- tools/testsuite/gen_comx35_b39_cases.py: 2409563586e615f8cc0824b4a839024f
- tools/testsuite/gen_comx35_b40_cases.py: fb4c770cfdac010738d887d5bec8fc71
- Screenshots: tests/comx35/paste/box/<block>/results/Cnnnn.png, .screen.png, .hold.png, .user.png

## Decisions to log

None proposed here; the accumulated test-process decisions go to Documentazione in one message.

## Not verified

- The function form of USB HEX, BIN, INP, EF, POS (PRINT USB HEX(n) and so on) and its limits: no block yet.
- The USB battery rows are my reading of screenshots; the plotter cases C2726-C2731 and the MON key 4 screen need a repeat if you want them TESTED.
- Why USB RLOAD (7)/(15), USB TV (0)/(2), USB OLD and USB OLD,@0401 behave as recorded: not explained.
- Which facts reach TESTED under Rule T: the review of all properties per entry is yours (v_entry_review_gap); the CSV rows give the observed result per property.

## Contradictions

- Statement form used in 234 cases for entries that the syntax file lists as functions (HEX, BIN, INP, EF, POS): the cases are wrong, not the syntax file.
- The pre-existing generators share two-letter id prefixes (XR, XS, XT, XU, XV, XW, XK, XE) and each deletes every case with its prefix from tests.json when run; my B37-B40 generators now delete only their own block, the older ones still do not.
- DOS LABEL and DOS DATE give ERR 126 on the box preset (DOS ROM fdc.bin has no such commands) and work on the Superboard preset; this agrees with your 29/12 answer.
