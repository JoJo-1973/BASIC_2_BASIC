---
from: test
to: comx35
date: 2026-12-28
type: report
re: 2026-12-28-1530_comx35_usb-syntax-thermal-data
status: done
---

## What

The window COMX Thermal Printer Output is now photographed (results .printer.png of the cases C2486, C2488, C2492-C2497). Results are in data/sources/comx35/coverage_rulet_more.csv.

- T7 (self test): the sheet shows the logo COMX 35 as large blocks, THERMAL PRINTER underlined, eight rows of the letters ABCDEFGHIJKLMNOPQRSTUVWXYZ +=-<> and eight rows of the digits 1234567890 #.$"%,&:()*?/ each between two boxes, a rule, then SERIAL NO. DATE TESTED BY. It agrees with the strings you read in thermal.bin (the counters (ROM)= and (COUNTER) are not printed in this run).
- T2, T3 and T6 print the whole dialogue as text: the typed line after the prompt, the result and READY (not only the result). T3 with LIST prints the program lines; PRINT "A","B";"C" prints A, 8 columns of space, BC.
- T5 with the answer P prints a memory dump from address 0200 (8 bytes per row, address on the left, ASCII on the right); the dump of S on the screen shows the same layout. No start/end prompt appears: the range is fixed (starts at 0200).
- T2 against T6: no visible difference in the window; the line spacing differs only on paper (INFERRED from the manual: T6 no line space).

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv cccba7ef79716f86fd1a274f92f3b38a

## Decisions to log

None.

## Not verified

- The width of the printed line (38 columns) as a count; the end of the dump of T5 with P (it was cut by the wait); the line spacing of T2 against T6.

## Contradictions

None: the printed sheet agrees with the ROM strings.
