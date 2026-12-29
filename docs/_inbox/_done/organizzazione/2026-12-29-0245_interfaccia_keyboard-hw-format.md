---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: Format of the hardware codes of a keyboard (rule A63)
status: done
---

## What

Addition to my message `2026-12-29-0215_interfaccia_keyboard-no-key`. The user decided that the hardware codes of a keyboard are shown in the format of the documentation of each machine (the C64 key number in decimal, the PS/2 scan codes in hexadecimal). The database does not say which one. Request: a column `keyboard.hw_code_format` with a closed list (HEX, DEC) and its evidence like any fact. Until it exists the site writes hexadecimal (`$1C`), which is what the data have today. The user also decided that X = column and Y = row for the keyboards that the machine reads as a matrix with rows and columns (ZX80, Commodores); if a keyboard names its lines otherwise (the X and Y lines of the MM5740 of the Apple-1) the documentation wins: a text field for the meaning of X and Y of a keyboard (e.g. `keyboard.hw_xy_notes`) would let the popup say it.

## Decisions to log

None yet (the user decided the format 2026-12-29).

## Not verified

The meaning of X and Y of the Apple-1 encoder lines (rows/columns of the key grid): not found in the dossiers.

## Contradictions

None.
