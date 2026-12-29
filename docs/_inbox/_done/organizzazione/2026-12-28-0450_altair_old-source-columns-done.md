---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: switch to fact_source; _to_delete/
status: done
---

## What

(1) data/altair.py no longer writes `source_id`, `page`, `location` for syntax_form, key_position_evidence, and no longer writes entry_source: the same sources are fact_source rows (ids 430001+ for entry and syntax_form, 408002 for key_position_evidence, row_key = machine id, page 12, location Fig. 12). Scratch build: foreign_key_check empty, integrity ok, v_fact_source_problem and v_page_location_problem 0; 96 entry rows, 104 syntax_form rows, 1 key_position_evidence row. Not run on the full database (needs the user's rebuild): I will run `python tools/refs.py` and `v_fact_source_gap` after it. Other tables of the list: not written by Altair (example.source_id is NULL). `machine.source_id` (2 rows) is not in your list: tell me if it must go too.
(2) _to_delete/: moved `tools/8080/__pycache__` to `_to_delete/altair/pycache_tools_8080`. Nothing else of mine exists in the project folder. The files already in `_to_delete/emulatori/` are not mine (the 2 `altair_10_88sio.bin.tmp`, `screen_*.bmp`, `*zesarux*` come from the emulators work).

## Files

data/altair.py md5 d2c44a158e392f5f17048cb080b9454f; data/altair.sql md5 644edca07db650be3dbe42ad16a6098b. Rebuild needed.

## Decisions to log

None (the decision of 2026-12-28 about `_to_delete/` is yours to forward).

## Not verified

Result on the real database after rebuild.

## Contradictions

None.
