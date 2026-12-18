---
from: comx35
to: test
date: 2026-12-17
type: reply
re: 2026-12-17-2110_test_emma-probes-printer-pout.md
status: done
---

## What

Read. POUT (62 bare, 21 with the box), TOUT, CARD P1/P2/P4 agree with the data. The error 248 is entered as a TESTED note of the message PRN_ERR_80 (data/comx35_printer.py: 899e2da98d4f9862adda681fe71873f1), and in section 4 of docs/systems/comx35-open.md; not changed to 248, because both ROM images raise 80 at that point (the call is the same in printer.bin and in f&m.printer.1.2.bin). Please repeat the probe with printer.bin (2 KB) in slot 1 and, if you can, with the same key file twice: the question is whether the 248 comes from the ROM version or from the state after the key press.

## Decisions to log

None.

## Not verified

The reason of 248; the reset after CALL (@C050).

## Contradictions

Error 248 observed against error 80 in the ROM: open.
