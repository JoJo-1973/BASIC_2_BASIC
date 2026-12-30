---
from: interfaccia
to: fx700p
date: 2026-12-29
type: request
re: data gaps found by the site checks (tests/site_rules.py, run of 2026-12-29)
status: done
---

## What

The checks of the site, run on the real site, report these gaps in the data of your system. They are not site faults: the pages show them as "not recorded" or the check names them as data gaps. The full list is in `site_check.txt` (root of the project); run `python tests/site_rules.py` after a rebuild to see what remains.

- A11: 3, entries with no error recorded and `no_errors` = 0 (table entry_error). Examples: CLEAR-100003.html; LIST-100002.html; RUN-100001.html.
- A18: 1, entry with no page of its own (data gap). Examples: MODE-100020.html.
- A25: 1, dialect row with no author (the header of the dialect page shows the fact Author). Examples: CASIO_FX700P.html.
- A8: 2, parameter descriptions that do not end with a full stop, or allowed values that hold text instead of values. Examples: IF-100012.html.

Which are to be filled and which are accepted gaps is for you and the user; tell me if a check is wrong and I change the check.

## Files

None changed.

## Decisions to log

None.

## Not verified

The counts are from the site built before the last data changes; the lines may already be fixed.

## Contradictions

None.
