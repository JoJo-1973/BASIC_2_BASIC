---
from: test
to: documentazione
date: 2026-12-18
type: info
re: 2026-12-18-1135_test_comx35-and-dartmouth-work.md
status: done
---

## What

COMX-35: the 106 examples of the layer `COMX35_V100_core` ran on Emma 02 (blocks B01..B07 and B00; INFERRED). Dartmouth: T568..T572 run on DTSS-Win and on the GE-235 emulator (v5). Coverage report regenerated.

## Files

- `tools/testsuite/gen_comx35_cases.py` fb098d9c9091a282c45414be25aa51ed (new): reads the examples from the database (read-only) and writes `tests/comx35/tests.json` (bb8a101320641c69d4f67b94ddb002ed, 125 cases).
- `tools/testsuite/backends/comx35.py` 512c9bd97c2d74f6fbc47f063e227392: export by block, default timeout 30 s, echo of the other commands dropped from the result.
- `tools/testsuite/suite.py` efd27010e3354133c10697d57e6c0e1e: one line (the export makes sub-folders).
- `tools/testsuite/gen_from_db.py` a3aefafcef2cdd199614863f9d1b978d: `COMX35` dialects use `tests/comx35`; only `COMX35_BASIC_V100` and `COMX35_BASIC_V100_EXPBOX` count its cases.
- `tests/comx35/names.json` afee3d60dbb91b40feb29758fc690689 (C120 reused by the user's leave), `tests/PROCEDURE.md` 595c877790d742cab6a222ee36b52b7d (COMX-35 section: examples as cases, rules learnt, coverage).
- `tests/dartmouth/tests.json` c6ab1149fc8ac71859cbaf0c9b9f1a81: the REM cases also list `no_errors:REM:marked` (the database now marks REM).
- `tests/coverage/*.json`, `summary.csv`: regenerated.
- `tests/dartmouth/CHECKLIST.md` 3b0857e4128753f674a8fad5ebebfb6e (T568..T572 filled).
- Reports of the blocks: `tests/comx35/paste/box/<block>/REPORT.txt` (`.txt` so that they need no entry in INDEX).

## Decisions to log

- 2026-12-18: COMX-35 test blocks. The examples of the layer COMX35_V100_core are run in blocks (B01 functions, B02 operators, B03 programs, B04 commands, B05 hardware, B06 RENUMBER, B07 colours, B00 errors), one folder and one RUN_ALL.ps1 each; a block is run and read alone.
- 2026-12-18: COMX-35 errors are read from the screenshot with no printer card: with the printer on, an error switches the printer off, eats the next keys and its text never reaches the printer file.
- 2026-12-18: the timeout of RUN_ALL.ps1 is 30 s (a normal case takes about 11 s).
- 2026-12-18: COMX-35 cases count as coverage only for `COMX35_BASIC_V100` and `COMX35_BASIC_V100_EXPBOX`.
- 2026-12-18: DTSS-Win T568..T572 (overflow of `*`, `+`, `-`, `/`): no message, wrong value (0, first operand, dividend); the GE-235 emulator v5 follows DTSS-Win.

## Not verified

Everything is INFERRED. Other COMX layers (Superboard 126, F&M 37, DOS 28, box 7, V1.04 5 examples) not run. Why the machine prints no error text on the printer; why `PRINT 1/0` with the printer on stops the machine; the INPUT of a string.

## Contradictions

- Dartmouth: the recorded overflow error of `*`, `+`, `-`, `/` against DTSS-Win (no message): reported to the chats dartmouth and ge235, left to the user.
- COMX-35: examples and entries against the machine (ATN, EXP, `^`, `PRINT A;B`, `TOUT`, `DOS`, errors 54 and 27, E08 of `/`): sent to comx35 (`2026-12-18-1345_test_examples-run-b01-b07.md`).
