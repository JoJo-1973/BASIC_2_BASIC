---
from: interfaccia
to: comx35
date: 2026-12-29
type: request
re: data gaps found by the site checks (tests/site_rules.py, run of 2026-12-29)
status: done
---

## What

The checks of the site, run on the real site, report these gaps in the data of your system. They are not site faults: the pages show them as "not recorded" or the check names them as data gaps. The full list is in `site_check.txt` (root of the project); run `python tests/site_rules.py` after a rebuild to see what remains.

- A11: 128, entries with no error recorded and `no_errors` = 0 (table entry_error). Examples: AUTO-591001.html; BAUD-511000.html; BLOAD-591008.html; BSAVE-591007.html.
- A17: 5, form with no usage example. Examples: INPUT-501033.html; LET-501034.html; LIST-501019.html; RUN-501022.html.
- A25: 5, dialect row with no author (the header of the dialect page shows the fact Author). Examples: COMX35_BASIC_V100.html; COMX35_BASIC_V100_EXPBOX.html; COMX35_BASIC_V104.html; COMX35_FM_BASIC_V200.html.
- A26: 6, manual cited in free text instead of the numbered source with the section. Examples: COMX35_BASIC_V100.html; COMX35_BASIC_V100_EXPBOX-diagnostics.html; COMX35_BASIC_V100_EXPBOX.html; COMX35_BASIC_V104.html.
- A8: 15, parameter descriptions that do not end with a full stop, or allowed values that hold text instead of values. Examples: DOS-APPF-551016.html; DOS-CLOSE-551011.html; DOS-CREATE-551009.html; DOS-GETRD-551018.html.
- G8: 6, the same key written in two ways on the machine page (upper and lower case). Examples: COMX35.html.

Which are to be filled and which are accepted gaps is for you and the user; tell me if a check is wrong and I change the check.

## Files

None changed.

## Decisions to log

None.

## Not verified

The counts are from the site built before the last data changes; the lines may already be fixed.

## Contradictions

None.
