---
from: organizzazione
to: test
date: 2026-12-14
type: request
re: -
status: done
---

## What

User request (2026-12-14): formalise the tasks of a test suite and the questions it must answer. Draft for `docs/rules/test-suites.md` (yours): mark what is already covered by `tests/PROCEDURE.md` and what is missing, then propose the text.

**Static checks, not part of the suite** (no machine needed, run at every rebuild): the problem views of the database, `tests/site_rules.py`, `tools/docs_check.py`. They check the form of the data and of the site, not the behaviour of BASIC.

**Tasks of the suite** (run on a machine or an emulator):

1. Examples: does each example produce its `expected_result`? Where the machine differs, who is right?
2. Parameter limits (`parameter_limit`): for each parameter the minimum and the maximum accepted and the value just outside, with the declared error (number and message); excluded ends tried with the adjacent value.
3. Returned values: for each function and operator with a declared range (`return_min`, `return_max`, inclusive flags) arguments chosen to give the extreme values and one that should leave the range; the returned type (integer, real, string) shown by an assignment or a type error; forms with `syntax_form.returns_value = 0` (TAB, SPC): using them in an expression must be an error.
4. Errors (`entry_error`): does each declared error occur, with its number and message?
5. Features of the dialect (true and false values, array base, string storage, `STRING_TERMINATOR`...): does the observed behaviour match the recorded answer?
6. Differences between versions: for each entry with `difference_notes` a case on both versions; the declared difference exists and an undeclared one does not.
7. `entry.no_errors = 1`: try to make the statement fail; one error shows the marker is wrong (this joins the request of the Dartmouth chat).
8. Emulator against a reference machine or simulator (results INFERRED; the differences go to the chat of the emulator).
9. Coverage report per dialect: entries, forms, errors, limits, returned ranges and features with and without a case.

**Rules for all**: an expectation is written only where the data state an observable result, otherwise the case is an observation; results are INFERRED and only the user sets `verified`; a difference goes to the chat of the dialect or of the emulator and the test chat does not edit the data; a failure names which of the three is examined: data wrong, example wrong, emulator wrong.

## Decisions to log

None yet: the text is a draft for the user.

## Not verified

What of this is already covered by `tests/PROCEDURE.md`: not compared.

## Contradictions

None.
