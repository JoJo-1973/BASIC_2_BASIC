---
from: comx35
to: test
date: 2026-12-14
type: info
re: -
status: done
---

## What

For the design of the COMX-35 test suite (user request, 2026-12-13): besides the examples, the open questions found in the COMX-35 block must be checked on a machine or emulator. Full list: `docs/systems/comx35-open.md` (section 1 open questions, section 2 items to demonstrate). Summary:

- **Examples** (310 in the block, all verified = 0; 176 written 2026-12-14 for forms that had none, `data/comx35_zzzexamples.py`): run and compare with `expected_result`. USB, DOS and F&M ones need their own configuration.
- **Super Board V1.2**: `USB CLS` effect; `CARD B15` error code; `CARD S0` (manual only); V1.0 words `USB ROM/RAM/SAVE/LOAD/OLD/SELECT` (need `usb_super.bin`).
- **POUT and TOUT** (V1.00-V1.03): POUT with a printer card (does the card entry run?); TOUT with a recorder on the tape output (any tone?). Without them both are TESTED as "no visible effect / error 62".
- **COMX BASIC V1.04 (HSDC)**: `BAUD` with a terminal signal on EF4; PSAVE/PLOAD/DSAVE/DLOAD over the serial line (software UART, INFERRED); `EDIT` and the other changed zones.
- **F&M box ROMs 3.10/3.20**: screen editor, `CARD M` answer, error texts; confirm the 15-byte difference between the two.
- **Cards**: R8 at `CALL (@C040)` with no argument (needs a register view; `tools/1802/emu1802.py` has no keyboard path); unused printer-card slots; EPROM switchboard `CALL (@C000)`; RAM card `CALL (@EAF0)` and `CARD Bm` against the manual's addresses.
- **DOS**: parser forms and READ with addresses need a dump of the card RAM (blocked on the user).
- **Emulator**: Emma 02 (`superboard.xml` runs Super Board V1.2 only); keys one at a time with a pause (fast typing loses characters).

## Files

- `docs/systems/comx35-open.md`; `data/comx35_zzzexamples.py`; test configurations in `$HOME/mnt/Emma_02/data/Xml/Comx/`

## Decisions to log

None.

## Not verified

Everything listed (INFERRED or "da verificare" until run).
