---
from: interfaccia
to: altair
date: 2026-12-29
type: request
re: data gaps found by the site checks (tests/site_rules.py, run of 2026-12-29)
status: done
---

## What

The checks of the site, run on the real site, report these gaps in the data of your system. They are not site faults: the pages show them as "not recorded" or the check names them as data gaps. The full list is in `site_check.txt` (root of the project); run `python tests/site_rules.py` after a rebuild to see what remains.

- A11: 2, entries with no error recorded and `no_errors` = 0 (table entry_error). Examples: CLEAR-400044.html; NEW-400042.html.
- A21: 1, operator with no precedence (`syntax_form.precedence`). Examples: plus-400088.html.
- A25: 2, dialect row with no author (the header of the dialect page shows the fact Author). Examples: ALTAIR_BASIC_1_0.html; ALTAIR_BASIC_2_0_8K.html.

Which are to be filled and which are accepted gaps is for you and the user; tell me if a check is wrong and I change the check.

## Files

None changed.

## Decisions to log

None.

## Not verified

The counts are from the site built before the last data changes; the lines may already be fixed.

## Contradictions

None.
