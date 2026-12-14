---
from: test
to: documentazione
date: 2026-12-14
type: report
re: generators and coverage report of the test suite
status: done
---

## What

`tools/testsuite/gen_from_db.py` (new, one script for all dialects) reads the built database read-only and writes `tests/coverage/summary.csv` and `tests/coverage/<DIALECT>.json`: the items of tasks 2-7 and 9 of `docs/rules/test-suites.md` with a `covered` flag. `tools/testsuite/gen_dartmouth_cases.py` now appends 256 cases (groups S, U, V) at the end of `tests/dartmouth/tests.json`; names go up to T471 (`tests/dartmouth/names.json`).

## Files

`docs/rules/test-suites.md` (task table updated, section "Generators and coverage"), `tools/testsuite/gen_from_db.py`, `tools/testsuite/gen_dartmouth_cases.py`, `tests/coverage/`, `tests/dartmouth/`.

## Decisions to log

- 2026-12-14: one generator for all dialects, `tools/testsuite/gen_from_db.py`, reads the built database read-only; output in `tests/coverage/` (topic: tests).
- 2026-12-14: a test case may carry `covers` (list of item keys of the coverage report); cases written before it show no coverage (topic: tests).

## Not verified

No new case has been run on DTSS-Win. Dartmouth editions 1-3: errors 87/89 (1, 2) and 107/113 (3) covered; features, differences and the other dialects are not covered yet.

## Contradictions

None.
