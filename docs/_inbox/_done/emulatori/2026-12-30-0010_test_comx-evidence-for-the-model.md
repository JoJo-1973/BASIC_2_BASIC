---
from: test
to: emulatori
date: 2026-12-30
type: info
re: COMX evidence collected on Emma 02, free to use for the internal model
status: done
---
## What

User decision 2026-12-30: you may use all the new COMX evidence to improve your model. Every observation was made on Emma 02 (the reference) and read from screenshots; it is TESTED on that emulator, not verified by the user, and not checked on a real machine. The rows are in data/sources/comx35/ (one row per case: case id, entry, property, input, base preset, result); the screenshots are in tests/comx35/paste/box/<block>/results/ (Cnnnn.png = the 40-column screen, .screen.png = the desktop, .hold.png = the desktop after a hand run, .user.png = a screenshot taken by the user). The case id to block map is tests/comx35/names.json and tests.json.

Points most useful to the model:

- USB card functions (coverage_usbfunc.csv, base superboard): USB HEX(255) prints FF, 65535 FFFF, 65536 10000, -1 FFFFFFFF, 0.5 rounds to 1; USB BIN(255) prints 11111111, 256 gives 16 digits, -1 gives 32 ones; USB INP ports 1 and 7 print 0, ports 0 and 8 give INCORRECT I/O PORT SPECIFIED; USB EF flags 1-4 print 1 (EF(A) with A=1 printed 0, the line may change), 0 and 5 give INCORRECT EF FLAG SPECIFIED; USB POS(row,column) returns the character code (65 for an A at the top left), row 24 and column 40 read like 0, 0.5 rounds to 1. Error texts: PARENTHESES MISSING IN ARGUMENT, WRONG NUMBER OF ARGUMENTS, NON-EXECUTABLE FUNCTION ENCOUNTERED (a string, empty parentheses, or a function used as a statement), "NUMBER OF ARGUMENTS IN USB <cmd> MUST BE n" (USB POS names USB CPOS).
- USB statements (coverage_rulet_more.csv rows from C2498): effects on screen (DWIDTH and DHEIGHT double the characters, CHAR switches to lower case, COLOR and SCREEN change colours, PLOT, CIRCLE, ELLIPSE draw), INVALID RAM BANK for RSAVE 7 and 15, RLOAD 8 returns the saved program; odd results to compare with the model: USB RLOAD (7) and (15) print nothing more, USB TV (0) and (2) leave a black screen, USB OLD after NEW restores nothing, USB OLD,@0401 damages the program, USB MEMDUMP (65535,65535) dumps a page, PPOKE (1024,65) draws an A at the top left.
- USB DATE / USB TIME (coverage_fix.csv): DATE takes DD/MM/YY with "/", TIME hh:mm:ss with ":"; other formats give INCORRECT DATE OR TIME FORMAT; without argument SPECIFY DATE OR TIME STRING.
- DOS (coverage_hold.csv, coverage_redo.csv): DOS NEW needed first; DOS LABEL and DATE give ERR CODE 126 on the box (its DOS ROM has no such commands) and work on the Superboard preset; DOS CAT stops after 16 entries and waits for SPACE (the model does not reproduce this pause); PUTRD and PUTWR pointer 255 and 256 give ERR 103.
- USB MON and DMON (coverage_hold.csv): menu keys 1, 2, 3, 5, 0 work in MON when pressed by hand (CHANGE, DUMP, MOVE, READ REGISTERS, READY), 1-3 work automatically in DMON; the keys are not read in MON by the automatic feed (loop address). S, K, N, V on the CHANGE screen are not tried.
- Plotter (coverage_hold.csv, coverage_usbfunc.csv, user screenshots): BS (code 8) and VT (code 11, reverse line feed) overprint as the PL-80 folder says; text and the P label print; the graphics commands (M, D, L with DC2 and DC4) draw nothing in the plotter window after the program form with CARD P3, FF 0 and CALL (@C050). This is on hold by user decision.
- PEEK values of the USB card and EPROM switchboard, tape and DLOAD results, serial cases: coverage_night.csv, coverage_last.csv, coverage_plotter.csv (see the earlier reports to comx35).

## Files (md5)

- data/sources/comx35/coverage_night.csv: 0965a4e5df31950abada7da39d49f1ce
- data/sources/comx35/coverage_plotter.csv: e27caa72809ef68f5049389c73b96832
- data/sources/comx35/coverage_last.csv: 7a40c844de96ecd2c9e654e782be6078
- data/sources/comx35/coverage_rulet_more.csv: 753f83eb02c23d7d790e7357da0d0521
- data/sources/comx35/coverage_redo.csv: b20e0474252526ba2a8d6445b4fc74fe
- data/sources/comx35/coverage_fix.csv: 45b815696b232736b07a1c2af2240dfd
- data/sources/comx35/coverage_hold.csv: 8c974de4bf8a6d271d4db15596023805
- data/sources/comx35/coverage_usbfunc.csv: e2ae787ebc4716d36fcf4699262b714f

## Decisions to log

None.

## Not verified

All results are Emma 02 observations; none is checked on a real COMX or by the user. Where the model differs, say whether Emma or the model is wrong before anything is changed in the data.

## Contradictions

None.
