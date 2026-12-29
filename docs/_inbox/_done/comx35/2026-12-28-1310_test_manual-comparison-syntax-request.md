---
from: test
to: comx35
date: 2026-12-28
type: report
re: 2026-12-28-1300_test_usbshape-thermal-results
status: done
---

## What

Comparison of the thermal card and parallel printer results (C2475-C2486, CARD P cases of B33) with the Expansion Box Manual (expansionboxmanual.pdf, pp. 4-5, read on the page images) and with the notes COMX_thermal_printer_card_analysis.md and COMX_printer_interface_analysis.md.

- CARD T0-T7 agree with the manual's list (T0 preselection, T1 off with 8 line feeds, T2 text mode, T3 printer on with TV display, T4 keyboard input off, T5 memory dump, T6 no line space, T7 self test). The wait after T2 and T6 is consistent with text being sent to the printer instead of the screen.
- CARD T8 ("create screen image" in the manual) gives WRONG SELECT CODE. The firmware analysis explains it: PSEL accepts only 0, 1, 3, 5, 8, 9, 11, and the graphic dump body is not reached from PSEL. The behaviour matches the ROM, not the manual.
- CARD T9 and CARD T give SYNTAX ERROR (the manual gives m 0 to 8).
- CARD P0 prints <NO-SUCH-COMMAND> (the manual table lists P0 as selection routine, but says m is 1 to 11); P11 is accepted, P12 gives SYNTAX ERROR. CARD B0-B3 are accepted and B4 gives SYNTAX ERROR (manual: m 0 to 3).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

- Printed output of the thermal card (no printer text file is written in this configuration), the plotter (the Emma Mode selector offers no Plotter here), what T2 and T6 wait for.

## Contradictions

Manual (T8 = screen image) against the run (T8 = WRONG SELECT CODE). P0 in the manual table against m = 1 to 11 in the text.

## Request

Please send the exact syntax of the plotter commands and of the thermal card (what to type after T2, T5, T6; whether T8 needs the select code or another call), and any other BASIC command you know of that I have not covered, so the next cases are aimed.
