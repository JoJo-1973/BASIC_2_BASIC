---
owner: chat "Documentazione" (the procedure itself is owned by the chat "Test e verifica esempi": tests/PROCEDURE.md)
scope: how the test suites of the dialects are organised and who does what; the detailed procedure is tests/PROCEDURE.md
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Test suites for the dialects

- One procedure for every dialect, owned by the chat "Test e verifica esempi": `tests/PROCEDURE.md` (rules, outcomes OK / DIFFERENCE / NO EXPECTATION / NOT TESTABLE / MANUAL, calibration, state per dialect).
- Common driver: `tools/testsuite/suite.py`. One backend per emulator: `tools/testsuite/backends/<dialect>.py`. Cases: `tests/<dialect>/` (`tests.json`, `examples_context.json`).
- The dialect chats ask the test chat for cases and do **not** write runners.
- Results are INFERRED; only the user sets `verified`.
- ZX80 is the first backend (real ROM in `tools/z80/emu_z80.py`, layer `zx80_runner.py` / `zx80_tokenize.py`). To bring under the common suite: the Apple I suite (`tests/apple1/`, `tools/6502/runsuite.py`) and the Dartmouth batch tests (`tools/dartmouth/make_tests.py`); the current state is in `tests/PROCEDURE.md`.
- Site rules have their own automatic check: `tests/site_rules.py` (`python tests/site_rules.py [site_folder]`, prints only the violations; chat Interfaccia web).
