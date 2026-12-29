---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: pending tasks
status: done
---

## What

(1) Old source columns: the 4 editor_row rows 408101-408104 were mine (source_id and a text in page). Fixed: they are now fact_source rows (ids 430003-430006, source 400001, location "@ $0386" x3 and "@ $0222"); the old text "INLIN 0386H" is not a page. Scratch build: foreign_key_check empty, integrity ok, v_fact_source_problem and v_page_location_problem 0. No Altair INSERT writes source_id/page/location any more.
(2) v_fact_source_gap on the user's rebuild (copy, 950 rows): 0 rows in my id block (400000-499999), none with a 400001/400002 row_key. The other rows are other blocks' (entry_error 286, character_code 126, parameter_limit 101 ... ; character_code 291xxx-292xxx are Dartmouth's module).
(3) NOLOC: unchanged, no page read in this step. The remaining Altair references use the accepted forms ([N] alone for a whole listing or memory map; [N] @ $addr). I add a locator only when I read the page.

## Files

data/altair.py md5 818957c4ccd9b7fb07369c2c7dcb862c; data/altair.sql md5 afc6ea81b2f6c2ed5c3af8b139f10364. Rebuild needed for (1).

## Decisions to log

None.

## Not verified

Result of (1) on the real database.

## Contradictions

None.
