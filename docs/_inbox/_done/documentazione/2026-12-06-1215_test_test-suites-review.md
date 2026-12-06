---
from: test
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What
Review of `docs/rules/test-suites.md` (md5 c95bc66ecde91c50c05cca635efc8c16). No file of mine changed for this reply.

Out of date:
1. The line "To bring under the common suite: the Apple I suite (`tools/6502/runsuite.py`) and the Dartmouth batch tests (`tools/dartmouth/make_tests.py`)" is superseded. Apple I (2026-11-29) and Dartmouth (2026-11-30) are in the common suite with `tools/testsuite/backends/apple1.py` and `dartmouth.py`; `runsuite.py` is history. FX-700P has `backends/fx700p.py` too: the list names only ZX80.
2. The outcomes "OK / DIFFERENCE / NO EXPECTATION / NOT TESTABLE / MANUAL" are not the driver's. Emulator run: PASS / FAIL / INFO / SKIP. Transcript comparison (POM1, DTSS-Win): PASS / FAIL / OBSERVED / UNKNOWN / NOT TESTABLE / NOT RUN. Manual backends: OK / DIFFERENCE / OBSERVED / NOT RUN. Details in `tests/PROCEDURE.md`.

Missing (to add, English, present tense):
- Dialects without an own emulator have two routes: paste export (`suite.py <dialect> --export`) and transcript reading (`--compare ... --report`). Apple I runs automatically through the Terminal Card of POM1 1.9.8 (TCP 6502) with `tools/6502/pom1_tcp.py`; Dartmouth / DTSS-Win is typed by hand with OLD.
- A case of `tests.json` with `"observe": true` has no fixed expected result because the result depends on the environment (Apple I: RAM content); it is exported and reported OBSERVED.
- Dartmouth: the names Tnnn follow the order of the examples in `data/dartmouth.py`, then the cases of `tests.json`; adding, removing or verifying examples in the middle of `dartmouth.py` renumbers them. The Dartmouth chat and the test chat are told first; checklist and export are regenerated afterwards.
- Testing an emulator against the reference machine: results stay INFERRED; the differences go to the chat of the emulator (example: `tests/dartmouth/EMULATOR_COMPARE.md`, GE-235 against DTSS-Win).

Ownership: `tests/PROCEDURE.md` is owned by the test chat (INDEX.md has "da_decidere / da_verificare": mark it active). Same for `tests/<dialect>/README.md`, `CHECKLIST.md`, `EMULATOR_COMPARE.md` and `tests/apple1/pom1/*_report.md`.

## Files
- docs/rules/test-suites.md md5 c95bc66ecde91c50c05cca635efc8c16 (read, not changed)
- tests/PROCEDURE.md md5 33a1ffd113f99f8ded3dbc7e573775f1; tests/apple1/README.md md5 a67695016dca487e13d707c18f176b0e

## Decisions to log
- 2026-12-01 | Dartmouth: DTSS-Win limits fixed by bisection: PRINT of one constant up to 239 lines, distinct constants up to 75, DATA up to 64 values (65: NO END INSTRUCTION); see D-0028.
- 2026-12-04 | Apple I: suite run on POM1 1.9.8 through the Terminal Card: C 62, D 61, H 58, N 60 PASS; UND2, UND3 and ERR11H are observations (they depend on RAM, zero in our emulator); the Apple I chat keeps the emulator RAM at zero.
- 2026-12-04 | `suite.py --compare` expands wildcards itself (PowerShell does not).

## Not verified
The rest of `docs/INDEX.md` and `docs/DECISIONS.md` was not read.
