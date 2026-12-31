---
owner: chat "Test e verifica esempi" (reviewed 2026-12-06; the detailed procedure is tests/PROCEDURE.md)
scope: how the test suites of the dialects are organised and who does what; static checks versus suite, the tasks of the suite, where its cases come from, outcomes, ways to test dialects without an emulator, naming of Dartmouth cases
status: draft
last_review: 2026-12-14
cap: 15 KB
---

# Test suites for the dialects

- One procedure for every dialect, owned by the chat "Test e verifica esempi": `tests/PROCEDURE.md` (rules, outcomes, calibration, state per dialect). Reports and checklists (`tests/<dialect>/README.md`, `CHECKLIST.md`, `EMULATOR_COMPARE.md`, `tests/<dialect>/pom1/*_report.md`) are also theirs.
- Common driver: `tools/testsuite/suite.py`. One backend per emulator or machine: `tools/testsuite/backends/<dialect>.py` (ZX80, FX-700P, Apple I, Dartmouth, COMX-35, Altair). Cases: `tests/<dialect>/` (`tests.json`, `examples_context.json`). The old runners runsuite.py (Apple I) and make_tests.py (Dartmouth) are deleted as obsolete (2026-12-06): Apple I joined the common suite on 2026-11-29, Dartmouth on 2026-11-30.
- The dialect chats ask the test chat for cases and do **not** write runners.
- Results of a real machine or of an accepted emulator are TESTED when Rule T is satisfied (all properties of the entry reviewed, table `entry_review`; in tables without a review only the rows the test covered); results of an internal emulator stay INFERRED (D-0327..D-0331); only the user sets `verified`.

## Static checks (not part of the suite)

No machine is needed and they run at every rebuild: the problem views of the database, `tests/site_rules.py` and `tools/docs_check.py`. They check the form of the data and of the site, not the behaviour of BASIC.

## Tasks of the suite, sources of the cases, generators

Moved to [test-suites-tasks.md](test-suites-tasks.md) (2026-12-31): the tasks 1..10 of the suite, where the cases of tasks 2, 3, 4, 6, 9 and 10 come from, generators and coverage.

## Rules for every task

- An expectation is written only where the data state an observable result; otherwise the case is an observation.
- Results of a real machine or of an accepted emulator are TESTED when Rule T is satisfied (all properties of the entry reviewed, table `entry_review`; in tables without a review only the rows the test covered); results of an internal emulator stay INFERRED (D-0327..D-0331); only the user sets `verified`.
- A difference goes to the chat of the dialect or of the emulator; the test chat does not edit the data or the examples.
- A failure names which of the three is examined: the data are wrong, the example is wrong, or the emulator is wrong.
- Who asks and who concludes (D-0547): the owner chats of the dialects and systems ask Test, and possibly Emulatori, for the test suites; Test and Emulatori run them and deliver the results; the owners write the conclusions (evidence, notes, data) once they have the results. Test and Emulatori do not draw conclusions into the data of others.

## Outcomes (the driver's, by kind of backend)

- Emulator: PASS / FAIL / INFO / SKIP.
- Comparison of a transcript from a reference machine or simulator (POM1, DTSS-Win): PASS / FAIL / OBSERVED / UNKNOWN / NOT TESTABLE / NOT RUN.
- Hand-run backend: OK / DIFFERENCE / OBSERVED / NOT RUN.
- Cases in `tests.json` with `"observe": true` have no fixed expected result because it depends on the environment (e.g. RAM contents on POM1); they are exported and reported as OBSERVED. Details: `tests/PROCEDURE.md`.

## Survey before designing (every chat that designs tests or tools)

Before the first case of a block, survey what is already known, then design:

1. The manuals and datasheets in `data/sources` (folder of the system, of its CPU and of its chips; `data/sources/MANUALS.md` lists them) and the notes beside them.
2. The dossier of the system (`docs/systems/<system>.md`) and the reference files named in `PROJECT.md`.
3. What the emulator can show or write: its help, presets and ini keys (windows, files, captures, dumps); the survey of the Emulatori chat is in `docs/systems/emulators-results-external.md`.
4. The owner chats: ask them in advance for the syntax of every command and for what it produces and where the result can be read.
5. Check the syntax of every command of every case against what is already recorded before the case is written: the manuals, the syntax drafts, the results already entered (`docs/systems/<system>-test-results.md`, `coverage_*.csv`) and the owner's answer (D-0495). Example: `DIM A$(2)` on the COMX-35 BASIC V1.00 gives error 3 and string elements need no `DIM`: the results file already said so.
6. State preconditions of a command: list them before the cases are written (`docs/rules/test-state-preconditions.md`, D-0496).

Then design the cases, choosing for each the most direct observation (a printed sheet or a memory dump instead of a guess from the screen). After every run, the new knowledge goes back to the owners in the report and the next requests and cases are refined with it.

## Mandatory checks

These checks are required for every dialect that has the feature (rules in `tests/PROCEDURE.md`, owned by Test):

- numeric representations in non decimal bases (items `base:<mark>:digits`, `:range`, `:invalid`, `:use` from `parameter_kind_base_mark`);
- the unary plus: accepted or not, with strings, precedence (key `mandatory:UNARY_PLUS`);
- strings as arrays of characters (a string as an array, an array of strings with one more dimension, DIM fixing the length).

## Dialects without an emulator of their own

Two ways: export a file to paste (`suite.py <dialect> --export`) and read the transcripts (`--compare ... --report`; `--compare` expands wildcards because PowerShell does not). Apple I is automatic through `tools/6502/pom1_tcp.py` (the Terminal Card of POM1 1.9.8, TCP port 6502); Dartmouth/DTSS-Win is done by hand with OLD.

## Testing an emulator against a reference machine

The results stay INFERRED and the differences go to the chat of the emulator, not to the test chat. Example: `tests/dartmouth/EMULATOR_COMPARE.md` (GE-235 emulator against DTSS-Win; see `docs/systems/ge235.md`).

## Dartmouth case names

The names Tnnn are stable. `tests/dartmouth/names.json` maps each program (its lines joined by newline) to its name; `suite.py dartmouth --export` writes the names of new programs there and never reuses a name. A program keeps its name when examples are added, removed or verified; a new program takes the number after the highest. Identical programs share one name. The cases of `tests.json` are appended at the END of the file. `tools/testsuite/gen_dartmouth_cases.py` appends the groups S1..S9 (rebuilds the cases whose id starts with S). The checklist and the emulator comparison are regenerated after new logs.

## Site

Site rules have their own automatic check: `tests/site_rules.py` (`python tests/site_rules.py [site_folder]`, prints only the violations; chat Interfaccia web).
