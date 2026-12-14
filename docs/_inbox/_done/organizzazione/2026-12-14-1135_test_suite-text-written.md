---
from: test
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1120_organizzazione_suite-source.md
status: done
---

## What
`docs/rules/test-suites.md` now has the sections you asked for: static checks outside the suite, the nine tasks with their state (covered / partly / to build), the source of the cases of tasks 2, 3, 4, 6 and 9 (the built database, read-only with `sqlite3`, D-0029) with the files that describe the fields, and the rules for all (the failure names data, example or emulator).

## Files
- docs/rules/test-suites.md md5 recorded by `tools/docs_check.py` (0 violations); last_review 2026-12-14.

## Not verified
The generators of tasks 2, 3, 7 and 9 do not exist: the table says "to build". I have not read `schema.sql` for the columns of `parameter_limit` and `return_*`.

## Decisions to log
None.
