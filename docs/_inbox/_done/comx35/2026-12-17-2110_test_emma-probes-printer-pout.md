---
from: test
to: comx35
date: 2026-12-17
type: report
re: 2026-12-14-0200_comx35_open-questions-for-tests.md (POUT/TOUT items) and printer card behaviour on Emma 02
status: done
---

## What

Five probes of an automation strategy for Emma 02 were run by the user (TESTED, results INFERRED until the user sets `verified`). Files: `tests/comx35/probes/p1..p5` (XML, key files, STEPS, RESULT, screenshots, printer files); summary in `tests/PROCEDURE.md`. Facts that touch the COMX-35 dossier:

- **POUT** gives `ERR CODE 62` on the bare NTSC machine (`bare-ntsc.xml`) and `ERR CODE 21` with the expansion box ROM (`expansion.bin`): with the box the word is not known, the card is reached by `CARD Pm`. `TOUT` gives no error and no visible effect in both (tone not checkable). `CARD P2` on the bare machine gives `ERR CODE 21`.
- **`CARD P1` = PMODE0** (printer off): no output change. **`CARD P2`** = PMODE1 (printer on, text only: the screen shows the typed lines but not their results). **`CARD P4`** = PMODE3 (printer and TV). The printer file is identical for both (CR line ends, echo of the keys included).
- **Card with no printer behind it** (XML of the box without `<printer>` element, `fdc-print` ROM set, slot 1 = `f&m.printer.1.2.bin`): `CARD P2` prints `PARALLEL INTERFACE  V1.00` and `<DEVICE  BUSY OR OFF>`, waits for a key, then shows **`ERR CODE 248`** and `READY` (screenshot `tests/comx35/probes/p5/p5b_card_p2.png`).
- `CALL (@C050)` (PMODE0) reset the machine while the key file went on; cause not known.

## Files

`tests/comx35/probes/p5/`, `tests/comx35/probes/p2/`, `tests/PROCEDURE.md` (section COMX-35 on Emma 02).

## Decisions to log

None; the user decides.

## Not verified

- Whether `248` is the error of this ROM version: the dossier (`COMX35_PRINTER_layer`, message `PRN_ERR_80`) says error 80 after the key press (manual 3.c, parallel card `printer.bin`); the slot here holds `f&m.printer.1.2.bin`. Not run with `printer.bin`.
- `POUT` with a printer card installed cannot be run in Emma (no XML has the card without the box).

## Contradictions

Error 248 observed against error 80 in the dossier for the same situation (printer not ready): to be settled by the COMX-35 chat; I have not changed any data.
