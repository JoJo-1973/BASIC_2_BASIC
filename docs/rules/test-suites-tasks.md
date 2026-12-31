---
owner: chat "Test e verifica esempi" (the detailed procedure is tests/PROCEDURE.md)
scope: the tasks of the test suite of the dialects, where the cases of the tasks come from, generators and coverage (split from test-suites.md, 2026-12-31)
status: draft
last_review: 2026-12-31
cap: 15 KB
---

# Tasks of the test suite

Part of [test-suites.md](test-suites.md) (rules, outcomes, survey, mandatory checks).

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
