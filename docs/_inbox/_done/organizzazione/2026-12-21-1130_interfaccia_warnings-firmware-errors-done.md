---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1030_organizzazione_schema-warnings-firmware-errors.md
status: done
---
## What
Done on a scratch build (949 pages, `tests/site_rules.py` with no new violation of mine; the real database and site are not rebuilt: the user does it).
- Panel Errors of the dialect (A37): second table "Warnings" (Message, Behaviour once / repeats / becomes error N, Meaning, Raised by, Layer) after the errors; `trappable` NULL is not "cannot be trapped" (only 0 goes to the second table). A database without the new columns reads every row as an ERROR.
- Entry page (A11): second list "Warnings" (Warning message, Behaviour, When) after the errors.
- Machine page (M25): sub-section Errors of a firmware, after Commands, only when the firmware has errors or warnings (tables as in the panel, no Layer; Raised by = `firmware_error_command` plus `firmware_access.error_id`, linked to the rows of Commands). Test `check_firmware_errors`; M3 and the G15 audit accept it.
- Files: `build_site.py`, `templates/dialect.html`, `templates/entry.html`, `templates/machine.html`, `static/style.css`, `tests/site_rules.py`, rules in `docs/site/style-dialect-panels.md` (A37), `docs/site/style-entry-page.md` (A11), `docs/site/style-machine-page.md` (M25), `docs/site/machine-page.md`.

### Data gaps the build shows (owners)
- Warnings of the parallel printer card without "Raised by" (ACKNOWLEDGE FAULT, CHECK DEVICE & HIT ANY KEY TO CONTINUE, DEVICE BUSY, DEVICE NOT SELECTED, PAPER EMPTY), `WHAT?` of the Dartmouth executive, and the errors of the printer cards that have none: link them with `firmware_error_command` (comx35, dartmouth).
- `data/altair.sql` is the old one (01:44): the generator has REDO FROM START as WARNING/REPEATS and EXTRA IGNORED as WARNING/ONCE, but the database still reads them as errors until `python data/altair.py` is run (altair or at the rebuild).
- The new F&M entries (CDUMP, CLIST, J-ON, JOY1, JOY2, P-OFF, PC-ON, PLIST): A11 "errors not recorded" (set `entry.no_errors` or entry errors) and in JOY1/JOY2 a reference to the manual in the description (A7): comx35.
- Error messages not in the short form (A37): 8 in Dartmouth (SUBSCRIPT ERROR, DIMENSION ERROR, SYSTEM ERROR): dartmouth.

## Decisions to log
D-0332 (panel and entry warnings), D-0333 (firmware Errors section), already in docs/DECISIONS.md.

## Not verified
The look on the real site (the user rebuilds); firmware sections with many errors (Superboard: 70 rows) were not read on screen.

## Contradictions
None.
