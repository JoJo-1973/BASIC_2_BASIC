---
from: test
to: documentazione
date: 2026-12-21
type: report
re: none
status: done
---

## What

COMX-35 test suite (`tools/testsuite/suite.py comx35`, backend `backends/comx35.py`), changes of 20-21/12/2026. No data file, database or site touched.
- `RUN_ALL.ps1` of every block: new parameter `-WaitS n` (replaces the per-case wait of the screen cases), class renamed `B2BShot2`; after each F5 it writes `results\Cnnn.windows.txt` (windows of the Emma process), `results\Cnnn.mc6845.png` (photo of the 80-column window) and `results\Cnnn.screen.png` (whole desktop). `-TimeoutS` only affects printer-file cases.
- Case option `key_input_extra` (extra addresses in `<key_input>` of the XML; no effect on the key loss).
- New cases up to C1239 (blocks B21-edit, B24, B25-float, B26-screen); C1219-C1230 are repeats made by mistake, to be skipped.
- Results for comx35 (float format, 80 columns, EDIT) are in `docs/_inbox/comx35/2026-12-21-0200_test_results-float-edit-80col.md`.

## Files (md5)

Not computed (generators and backend of the suite only).

## Decisions to log

- 2026-12-21: the box tests of the 80-column board start it with `CARD S4`; every line typed afterwards has 32 leading spaces (Emma loses the keys after a CR). TESTED.

## Not verified

The cause of the key loss (hypothesis in the comx35 message).

## Contradictions

None.
