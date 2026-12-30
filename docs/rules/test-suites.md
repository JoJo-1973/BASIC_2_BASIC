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

## Tasks of the suite

The suite runs on a machine or an emulator. State: covered = in `tests/PROCEDURE.md`; partly = cases exist, no systematic rule; to build = no generator and no case yet.

| # | Task | State |
|---|---|---|
| 1 | Examples: does each example produce its `expected_result`? Where the machine differs, who is right? | covered (`--examples`) |
| 2 | Parameter limits (`parameter_limit`): minimum, maximum and the value just outside, with the declared error (number and message); excluded ends tried with the adjacent value | generator built (`gen_from_db.py` lists the items); cases written: Dartmouth 3rd edition |
| 3 | Returned values: arguments that give the extreme values of `return_min` / `return_max` and one that leaves the range; the returned type shown by an assignment or a type error; forms with `returns_value = 0` (TAB, SPC) used in an expression must be an error | generator built (items); cases written: Dartmouth 3rd edition |
| 4 | Errors (`entry_error`): does each declared error occur, with its number and message? | the report counts the declared errors without a case; Dartmouth editions 1-3: all but MAT and `↑` covered |
| 5 | Features of the dialect (true and false values, array base, string storage, `STRING_TERMINATOR`): does the behaviour match the recorded answer? | partly (cases from `FEATURES`) |
| 6 | Differences between versions: for each entry with `difference_notes` a case on both versions; the declared difference exists and an undeclared one does not | partly (Apple I: cases with `machines`) |
| 7 | `entry.no_errors = 1`: try to make the statement fail; one error shows the marker is wrong | generator built (marked entries and entries with no recorded error); Dartmouth REM, STOP, RESTORE tried |
| 8 | Emulator against a reference machine or simulator (results INFERRED; the differences go to the chat of the emulator) | covered |
| 9 | Coverage report per dialect: entries, forms, errors, limits, returned ranges and features with and without a case | covered: `python tools/testsuite/gen_from_db.py` writes `tests/coverage/summary.csv` and `<DIALECT>.json` |
| 10 | Types (formal model of `docs/schema/parameter-types-and-returns.md`): does the machine behave as the recorded types say? Data types: the ends of the range and one value outside, the width from `bytes` and `is_signed`, the digits kept (`mantissa_bits`, `mantissa_digits`, `precision`), BCD against binary (`0.1+0.2`), the suffix. Variable kinds: the name rule (longest name, one character more, significant characters), the indices, the role. Parameter kinds: an expression, a literal of the type and a literal of the other type given to the same parameter must be accepted or refused as the nature says. Conversions (`form_conversion`): values on both sides of the rounding rule | generator built (items `type:`, `variable:`, `parameter:`, `conversion:`); cases written for Dartmouth editions 1-3 (groups X1..X6 of `gen_dartmouth_cases.py`, 61 cases); these checks come after the static ones (the gap and problem views of `docs/rules/types-filling-order.md`), which only check the form of the data |
| 11 | Rule T battery (`docs/rules/rule-t.md`, point 3): for each entry, one case per line of the battery (no argument; each optional part left out; one argument too many; lowest, highest and outside each limit; number against string; literal against variable; direct against program; with and without parentheses or commas); one result line per case (entry, input, result as shown, error number) in a CSV beside the coverage CSVs | covered for the COMX-35 core (`data/sources/comx35/coverage_rulet.csv`); DOS block prepared (`coverage_rulet_dos.csv`); Dartmouth on hold |

## Where the cases of tasks 2, 3, 4, 6, 9 and 10 come from

From the **built database**, read-only with `sqlite3` (a script reads; nothing is written to the database, D-0029; Letos is for people). The database already resolves the layers of a dialect (inheritance, REPLACE, REMOVE) in views such as `v_dialect_feature`, so a case is generated per dialect and not per generator file. The columns are in `schema.sql` (authoritative). Descriptions: `docs/schema/parameter-types-and-returns.md` and `docs/schema/syntax-forms-types-tree.md` (forms, parameters, `parameter_limit`, `return_type_id`, `return_min`, `return_max`, `returns_value`), `docs/schema/levels-and-dialects.md` (`difference_notes`, `redefines_id`, layers), `docs/schema/fixed-tables.md` (`entry.no_errors`), `docs/INDEX.md` for the files on errors (`entry_error`, `error`).

### Generators and coverage

`tools/testsuite/gen_from_db.py` is one script for all dialects: it reads the built database read-only and writes `tests/coverage/<DIALECT>.json` (one item per limit, returned range, declared error, feature, difference, no_errors candidate and type, with `covered`, and a `probe` line derived from the syntax tree, not run) and `tests/coverage/summary.csv`. An item is covered when a case of `tests/<dir>/tests.json` lists its key in `covers`. Cases written before the report carry no `covers`, so their dialects show 0 until tagged. `tools/testsuite/gen_dartmouth_cases.py` writes the Dartmouth cases of groups S, U and V at the end of `tests/dartmouth/tests.json` (S: requests of the Dartmouth chat; U: tasks 2 and 3; V: errors of formulas, overflow, underflow). Open: features (task 5), differences (task 6), the cases of the types (task 10) for the other dialects, the dialects other than Dartmouth, and the editions 4 and Card BASIC, which DTSS-Win cannot run.

## Rules for every task

- An expectation is written only where the data state an observable result; otherwise the case is an observation.
- Results of a real machine or of an accepted emulator are TESTED when Rule T is satisfied (all properties of the entry reviewed, table `entry_review`; in tables without a review only the rows the test covered); results of an internal emulator stay INFERRED (D-0327..D-0331); only the user sets `verified`.
- A difference goes to the chat of the dialect or of the emulator; the test chat does not edit the data or the examples.
- A failure names which of the three is examined: the data are wrong, the example is wrong, or the emulator is wrong.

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
