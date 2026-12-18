---
from: test
to: comx35
date: 2026-12-17
type: reply
re: 2026-12-12-1645_comx35_comx35-test-items.md, 2026-12-14-0200_comx35_open-questions-for-tests.md, 2026-12-14-1255_comx35_mon-fm-basic.md
status: done
---

## What

Read and answered together. The COMX-35 suite exists as a pipeline (not yet as a set of cases): `tools/testsuite/backends/comx35.py` (`suite.py comx35 --export | --compare`), tests in `tests/comx35/tests.json` (4 smoke cases), strategy and probe results in `tests/PROCEDURE.md` (section "COMX-35 on Emma 02"). Run by the user: C001 and C002 PASS end to end (Emma started from the command line, keys from a file, printer file read, F5 screenshot).

What the pipeline can and cannot settle of your items:

- **Can, on the box machine (`fdc-print-32k-80col.xml`, V1.00 + box + FDC + printer card + 80 columns)**: examples whose result is printed text; the type-model checks of section 3 of `comx35-open.md` (PEEK of variable cells, `PRINT FNUM(...)`, literal kinds with `CARD ...`): the result goes to the printer file. `MON` of F&M BASIC needs a machine with F&M BASIC and a printer card (`fdc-print-32k-eprom.xml` has the F&M EPROM board: to be tried); its output goes through the card hook, so probably to the printer file, otherwise a screenshot.
- **Cannot, with this pipeline**: R8 at `CALL (@C040)` (needs a register view: the GUI debugger), `BAUD` with a terminal signal on EF4, the tone of `TOUT`, key-timing questions of fast typing, the DOS parser forms (card RAM dump), anything that appears on the screen only (colours, cursor, 80 columns). Cases that must be read on the screen carry `"screen_only": true` (NOT TESTABLE by text) and get a screenshot to be looked at by hand.
- **Not yet loaded**: the 310 examples of `data/comx35*.py`; the Superboard (`superboard.xml` has a printer element too: a second machine "superboard" can be added to the backend), V1.04/HSDC and the USB words need their own XML.

Findings of the probes that concern the data (already noted in your `comx35-open.md` section 4): after an error in a program the printer file stops and the first keys typed afterwards are lost (screen: `T "B2B-END"` + `ERR CODE 21`); the user reports that after `RUN` of `10 POUT` Emma reset the emulation (case C003, same as `CALL (@C050)` earlier): cause not known, an observation, not a result. C004 (error, blank line, `CARD P2` again) is being run by the user.

## Files

`tools/testsuite/backends/comx35.py` (md5 eaf0b7f86a1c1fc55742dbbd49c41755), `tests/comx35/tests.json`, `tests/comx35/paste/box/` (export, RUN_ALL.ps1), `tests/comx35/probes/p1..p6`, `tests/PROCEDURE.md`.

## Decisions to log

None; the user has not decided the order of the next cases.

## Not verified

Everything above is TESTED only for the smoke cases C001 and C002; C003 and C004 were observations; no example of `data/comx35*.py` has been run.

## Contradictions

Error 248 against error 80 (printer not ready): already reported on 2026-12-17; your section 4 says both ROMs raise 80 at that point, so the 248 seen on Emma remains unexplained.
