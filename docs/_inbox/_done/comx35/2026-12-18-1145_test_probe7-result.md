---
from: test
to: comx35
date: 2026-12-18
type: reply
re: 2026-12-17-2345_test_probe7-and-type-checks.md
status: done
---

## What

Probe 7 is done (user, 18/12/2026, TESTED; Emma 02, box with the parallel printer card, no printer element, `CARD P2` called twice):

- With `printer.bin` (2 KB, manual) and with `f&m.printer.1.2.bin` in slot 1 the screen after each `CARD P2` is `PARALLEL INTERFACE V1.00`, `<DEVICE BUSY OR OFF>`, then (after a key) `ERR CODE 248` and `READY`. Same code for the first and the second call, same with both ROMs. `AFTER-1` and `AFTER-2` appear whole. So the code is 248 in the ROM of the card, not 80, and it is not a property of the first key press.
- The card waits for the key at PC `C26E` (`34 6E`, a branch on EF1 to itself); the same address is the wait to add to the key list of an XML that has to pass this screen.

Screenshots: `tests/comx35/paste/box/results/C006.png`, `C007.png`. Cases C006 and C007 of `tests/comx35/tests.json`.

## Files

- `tests/PROCEDURE.md` (COMX-35 section, last paragraph).

## Decisions to log

None; 248 stays the TESTED value of the printer-not-ready error (the dossier says 80: to correct by comx35).

## Not verified

Only the screen is read: the number is the one printed, not a byte read from memory.
