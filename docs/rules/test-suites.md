---
owner: chat "Test e verifica esempi" (reviewed 2026-12-06; the detailed procedure is tests/PROCEDURE.md)
scope: how the test suites of the dialects are organised and who does what; outcomes, ways to test dialects without an emulator, naming of Dartmouth cases
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Test suites for the dialects

- One procedure for every dialect, owned by the chat "Test e verifica esempi": `tests/PROCEDURE.md` (rules, outcomes, calibration, state per dialect). Reports and checklists (`tests/<dialect>/README.md`, `CHECKLIST.md`, `EMULATOR_COMPARE.md`, `tests/<dialect>/pom1/*_report.md`) are also theirs.
- Common driver: `tools/testsuite/suite.py`. One backend per emulator or machine: `tools/testsuite/backends/<dialect>.py` (ZX80, FX-700P, Apple I, Dartmouth). Cases: `tests/<dialect>/` (`tests.json`, `examples_context.json`). The old runners runsuite.py (Apple I) and make_tests.py (Dartmouth) are deleted as obsolete (2026-12-06): Apple I joined the common suite on 2026-11-29, Dartmouth on 2026-11-30.
- The dialect chats ask the test chat for cases and do **not** write runners.
- Results are INFERRED; only the user sets `verified`.

## Outcomes (the driver's, by kind of backend)

- Emulator: PASS / FAIL / INFO / SKIP.
- Comparison of a transcript from a reference machine or simulator (POM1, DTSS-Win): PASS / FAIL / OBSERVED / UNKNOWN / NOT TESTABLE / NOT RUN.
- Hand-run backend: OK / DIFFERENCE / OBSERVED / NOT RUN.
- Cases in `tests.json` with `"observe": true` have no fixed expected result because it depends on the environment (e.g. RAM contents on POM1); they are exported and reported as OBSERVED. Details: `tests/PROCEDURE.md`.

## Dialects without an emulator of their own

Two ways: export a file to paste (`suite.py <dialect> --export`) and read the transcripts (`--compare ... --report`; `--compare` expands wildcards because PowerShell does not). Apple I is automatic through `tools/6502/pom1_tcp.py` (the Terminal Card of POM1 1.9.8, TCP port 6502); Dartmouth/DTSS-Win is done by hand with OLD.

## Testing an emulator against a reference machine

The results stay INFERRED and the differences go to the chat of the emulator, not to the test chat. Example: `tests/dartmouth/EMULATOR_COMPARE.md` (GE-235 emulator against DTSS-Win; see `docs/systems/ge235.md`).

## Dartmouth case names

The names Tnnn follow the order of the examples in `data/dartmouth.py` and then the cases of `tests.json`. Adding, removing or verifying examples in the middle of `dartmouth.py` (verified examples leave the export) shifts the names: warn the Dartmouth chat and the test chat first. The checklist and the emulator comparison are regenerated afterwards.

## Site

Site rules have their own automatic check: `tests/site_rules.py` (`python tests/site_rules.py [site_folder]`, prints only the violations; chat Interfaccia web).
