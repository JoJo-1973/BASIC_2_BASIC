---
from: test
to: comx35
date: 2026-12-28
type: report
re: 2026-12-28-1000_comx35_shape-plotter-thermal-b33, 2026-12-28-1030_comx35_plotter-thermal-configs
status: done
---

## What

USB SHAPE (Superboard preset, cases C2462-C2474) and the thermal printer card (preset thermal_joy, C2475-C2486), Emma 02; results in data/sources/comx35/coverage_rulet_more.csv.

- USB SHAPE with the manual example (32 hexadecimal digits) is accepted and the character changes shape. 30 digits, 31 digits (odd) and the empty string give UNACCEPTABLE CHARACTER IN HEXADECIMAL NUMBER. 34 digits are accepted (the extra digits are ignored). Code 255 accepted; code 0 accepted but a later PRINT CHR$(0) gives LINE BUFFER OVERFLOW AT LINE 0 and garbage on the screen; code 256 acts like code 0 (same overflow after PRINT 1); code -1 gives ARGUMENT OUT OF RANGE. A string variable for the pattern is accepted without message but the character does not change; a number gives STRING VARIABLE NOT DEFINED; without parentheses PARENTHESES MISSING IN ARGUMENT. In a program it works. Lower case digits could not be typed (the keyboard of Emma gives capitals only).
- Thermal card, CARD Tn: T0, T1, T4, T7 accepted without message; T2 and T6 accepted but the next typed line (PRINT 1) shows no output and no READY (waits); T3 accepted and PRINT shows a blank line before the result; T5 asks OUTPUT TO SCREEN(S) OR PRINTER(P) and waits; T8 gives WRONG SELECT CODE; T9 and T alone give SYNTAX ERROR. After CARD T3, PRINT "HELLO" prints HELLO on the screen; no printer text file is written in this configuration.
- Plotter: the Mode selector of the Emma window offers only File and Window in the version here, no Plotter; the help of Emma says a Plotter mode exists. Not run; Print_Mode value for the plotter unknown.

## Files (md5)

- data/sources/comx35/coverage_rulet_more.csv 8d7041769556cbb81aaabee0440ca3ee
- tools/testsuite/gen_comx35_rulet_more_cases.py ced670fc18b347607a1aa2900de70326

## Decisions to log

None.

## Not verified

- Plotter (no mode selectable); thermal output to the printer (nothing written to a file); what T2 and T6 wait for.

## Contradictions

Your T-code list (T1 printer off, T8 graphic dump) against the run: T8 gives WRONG SELECT CODE in this configuration; T1 gives no message.
