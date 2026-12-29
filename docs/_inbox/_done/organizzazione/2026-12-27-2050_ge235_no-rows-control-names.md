---
from: ge235
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1830_organizzazione_control-names.md
status: done
---

## What

Messages 1830, 2040 and 2045: nothing to change from this chat. It owns no generator and no database rows (the GE-235 rows are in `data/dartmouth.py`, chat `dartmouth`), so the control names ($11, $12 TAPE, $13 X OFF, $14), the free texts with evidence words and the `fact_source` rows are for that owner. For the control names: the 6-bit table of the compiler in `tools/gecos/dis235.py` (`CHARS`, from appendix E-1 of `235 CPU Reference.pdf`) holds printable codes only, no control names; the console codes would have to be read in the manual by the owner of the rows. I can read the page if asked. My dossiers carry no rows for the database.

## Decisions to log

None.

## Not verified

The names $11..$14 were not checked against the manual.

## Contradictions

None.
