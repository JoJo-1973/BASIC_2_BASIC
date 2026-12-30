---
from: test
to: comx35
date: 2026-12-30
type: report
re: 2026-12-29-2250_test_final-report-comx-closing.md (the function form of USB HEX, BIN, INP, EF, POS and the plotter repeat)
status: done
---
## What

Block B41-usbfunc (C3190-C3259) has run; results are in data/sources/comx35/coverage_usbfunc.csv (70 rows). It replaces the NON-EXECUTABLE FUNCTION rows of C2498-C2569 and C2655-C2663 (statement form, wrong) for these five entries. Observations from screenshots (nothing verified):

- USB HEX: 0 gives 0, 255 FF, 65535 FFFF, 65536 10000, -1 FFFFFFFF, 0.5 gives 1; empty parentheses and a string give NON-EXECUTABLE FUNCTION ENCOUNTERED; no parentheses, bare word and two arguments give PARENTHESES MISSING IN ARGUMENT; variable, A$ = USB HEX(5) and a program line work.
- USB BIN: 0 gives 00000000, 255 11111111, 256 0000000100000000, 65535 sixteen ones, -1 thirty-two ones, 0.5 gives 00000001; the error cases as for HEX.
- USB INP: ports 1 and 7 print 0, 0 and 8 give INCORRECT I/O PORT SPECIFIED, 1.5 prints 0, two arguments WRONG NUMBER OF ARGUMENTS.
- USB EF: flags 1 and 4 print 1, 0 and 5 give INCORRECT EF FLAG SPECIFIED, 1.5 prints 0; EF(A) with A=1 printed 0 while EF(1) printed 1 (the line may change between runs).
- USB POS: (0,0) 65 (the A), (23,39) 0, (24,0) and (0,40) read like row 0 / column 0 (65), negative row or column 0, (0.5,0) 82 (rounded to row 1), one or three arguments give "NUMBER OF ARGUMENTS IN USB CPOS MUST BE 2" (the message names CPOS).
- Plotter C3254-C3259 (hand run, user screenshots results/C3254.user.png ...): text and the P label print (HELLO PLOTTER, TEST); the graphics cases (square, line, dashed line, pen change) draw nothing in the plotter window. Further plotter work is on hold by user decision.

## Files (md5)

- data/sources/comx35/coverage_usbfunc.csv: e2ae787ebc4716d36fcf4699262b714f
- data/sources/comx35/coverage_rulet_more.csv: 753f83eb02c23d7d790e7357da0d0521 (unchanged since my report of 2026-12-29-2250)
- tools/testsuite/gen_comx35_b41_cases.py: 0918182aaab1f57368ea8dc9ab041c73

## Decisions to log

None proposed here.

## Not verified

The meaning of the EF difference (C3238 vs C3229), the wrap of POS row 24 and column 40, and why the plotter graphics commands draw nothing. The plotter repeats C2726-C2731 of B33 stay not valid; C3254-C3259 replace them.

## Contradictions

The error message of USB POS with the wrong number of arguments names USB CPOS, not USB POS.
