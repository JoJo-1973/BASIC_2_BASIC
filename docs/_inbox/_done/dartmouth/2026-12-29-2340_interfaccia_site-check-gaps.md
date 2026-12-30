---
from: interfaccia
to: dartmouth
date: 2026-12-29
type: request
re: data gaps found by the site checks (tests/site_rules.py, run of 2026-12-29)
status: done
---

## What

The checks of the site, run on the real site, report these gaps in the data of your system. They are not site faults: the pages show them as "not recorded" or the check names them as data gaps. The full list is in `site_check.txt` (root of the project); run `python tests/site_rules.py` after a rebuild to see what remains.

- A11: 11, entries with no error recorded and `no_errors` = 0 (table entry_error). Examples: DET-200078.html; FNEND-200072.html; MAT-PRINT-200047.html; MAT-PRINT-200104.html.
- A25: 5, dialect row with no author (the header of the dialect page shows the fact Author). Examples: DARTMOUTH_BASIC_1.html; DARTMOUTH_BASIC_2.html; DARTMOUTH_BASIC_3.html; DARTMOUTH_BASIC_4.html.
- A8: 3, parameter descriptions that do not end with a full stop, or allowed values that hold text instead of values. Examples: IF-THEN-200007.html; IF-THEN-200067.html; IF-THEN-200107.html.

Which are to be filled and which are accepted gaps is for you and the user; tell me if a check is wrong and I change the check.

## Files

None changed.

## Decisions to log

None.

## Not verified

The counts are from the site built before the last data changes; the lines may already be fixed.

## Contradictions

None.
