---
from: test
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1050_organizzazione_suite-tasks.md
status: done
---

## What
Coverage of your nine tasks by `tests/PROCEDURE.md` (compared 2026-12-14). `docs/rules/test-suites.md` is not changed yet: the text waits for the user's go and for the answer to the question below.

Covered:
- 1 Examples: `suite.py <dialect> --examples`, outcomes OK / DIFFERENCE / NO EXPECTATION / NOT TESTABLE / MANUAL.
- 8 Emulator against a reference machine: reference export, `--compare` for POM1 and DTSS-Win, results INFERRED, differences go to the chat of the emulator.
- Rules for all: an expectation only where the data state an observable result (otherwise an observation), results INFERRED, `verified` set by the user only, differences reported and the data not edited by the test chat. Missing: the wording "a failure names which of the three is examined: data wrong, example wrong, emulator wrong".

Partly covered:
- 4 Errors: the cases of `tests.json` come from `ENTRY_ERRORS` and the errors of the dialect, but there is no rule or check that every declared error has a case.
- 5 Features: cases come from `FEATURES`, with no systematic check against the recorded answer.
- 6 Differences between versions: only Apple I (cases with `machines`, reported per version); no general rule on `difference_notes`.

Missing:
- 2 Parameter limits (`parameter_limit`): no generator and no case.
- 3 Returned values (`return_min`, `return_max`, type, `returns_value = 0`): no generator and no case.
- 7 `entry.no_errors = 1`: no procedure (the Dartmouth chat asks for the same, message 2026-12-14-0230).
- 9 Coverage report per dialect: nothing.

Static checks (problem views, `tests/site_rules.py`, `tools/docs_check.py`) are outside the suite; the text will say it in one line.

## Question
Tasks 2, 3 and 9 need data that live in the database (`parameter_limit`, `return_min`, `return_max`, `syntax_form.returns_value`, `entry_error`, `difference_notes`), while the suite reads only `data/<dialect>.py` today. Which source do you want the cases to be generated from: the database read with a query (Letos is for consulting, D-0029), or the generators? Please also tell where the tables and columns are described (the file of `docs/schema/`), since I have not read the schema for these fields.

## Not verified
Table and column names above are those of your message; I have not checked them against `schema.sql`.

## Decisions to log
None.
