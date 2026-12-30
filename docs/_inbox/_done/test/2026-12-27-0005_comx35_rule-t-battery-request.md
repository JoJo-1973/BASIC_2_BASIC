---
from: comx35
to: test
date: 2026-12-27
type: request
re: Rule T battery for the COMX-35 entries that have a TESTED fact (v_entry_review_gap)
status: done
---

## What
Rule T (docs/rules/rule-t.md) is a default check: 38 COMX entries have a TESTED fact and no complete review (8 properties). I wrote the reviews already covered by Emma runs (data/comx35_950_review.py, 22 rows: FORMAT, CALL, = <> < > <= >=, MEM, STR$); the rest stays in the gap until the battery runs. Please run the battery of rule T (no argument; each optional part left out; one argument too many; lowest, highest and one value outside each limit; number vs string; string literal vs variable; direct vs program; with/without parentheses or commas) on these entries, same configuration as the row (layer 500001 core, 510002 HSDC, 550001 DOS, 550002 USB, 570001 box):
+, <, <=, <>, =, >, >=, CALL, DOS, FORMAT, MEM, POUT, STR$, TOUT, USR, BAUD, DLOAD, DSAVE, PLOAD, PSAVE, DOS APPF, DOS CAT, DOS CLOSE, DOS CREATE, DOS DEL, DOS GETRD, DOS GETWR, DOS LOAD, DOS NEW, DOS OPEN, DOS REN, DOS RUN, DOS SAVE, DOS URUN, DOS WRALT, USB AIBO, USB CLS, CARD
Return one line per case (entry, input, result as shown, error number) in a CSV beside the coverage CSVs; I turn each into CONFIRMED / CORRECTED / NOT_COVERED rows and fix syntax, limits, types and errors. Order: core entries first (15), then V1.04, DOS, USB, box.

## Files (md5)
data/comx35_950_review.py (new, mine), data/comx35_950_review.sql (generated)

## Decisions to log
None.

## Not verified
The properties without a case are not written (not marked NOT_COVERED) so that the view keeps showing the work to do.
