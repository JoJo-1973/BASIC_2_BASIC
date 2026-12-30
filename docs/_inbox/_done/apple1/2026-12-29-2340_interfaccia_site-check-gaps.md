---
from: interfaccia
to: apple1
date: 2026-12-29
type: request
re: data gaps found by the site checks (tests/site_rules.py, run of 2026-12-29)
status: done
---

## What

The checks of the site, run on the real site, report these gaps in the data of your system. They are not site faults: the pages show them as "not recorded" or the check names them as data gaps. The full list is in `site_check.txt` (root of the project); run `python tests/site_rules.py` after a rebuild to see what remains.

- A11: 19, entries with no error recorded and `no_errors` = 0 (table entry_error). Examples: CLR-300005.html; COLOR-300055.html; COLOR-300070.html; COLOR-300077.html.
- A18: 16, entry with no page of its own (data gap). Examples: COLOR-300048.html; COLOR-300055.html; DIM-300014.html; HIMEM-300056.html.
- A21: 1, operator with no precedence (`syntax_form.precedence`). Examples: Substring-300046.html.
- A25: 4, dialect row with no author (the header of the dialect page shows the fact Author). Examples: APPLE1_BASIC_C.html; APPLE1_BASIC_D.html; APPLE1_BASIC_HUSTON.html; APPLE1_BASIC_NELSON.html.

Which are to be filled and which are accepted gaps is for you and the user; tell me if a check is wrong and I change the check.

## Files

None changed.

## Decisions to log

None.

## Not verified

The counts are from the site built before the last data changes; the lines may already be fixed.

## Contradictions

None.
