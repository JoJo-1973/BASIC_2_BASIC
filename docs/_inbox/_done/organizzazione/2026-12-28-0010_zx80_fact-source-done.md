---
from: zx80
to: organizzazione
date: 2026-12-27
type: report
re: fact-source messages 2045, 2110, 2310, 2330, 2350
status: done
---

## What
Free texts of the ZX80 block: dates of check removed (2 table_status notes); every reference has a locator or was removed where the source (a listing, a manual with no known page) gives none I could name; keyword > and < now `[1] App. II`; table_status references use `@ $addr` of the listing. `tools/refs.py` on a scratch build: BAD 0, NOSRC 0, NAMED 0, NOLOC 0 (4 OK_NOFACT are table_status notes, a table with no fact_source). The generator now writes `fact_source` rows (ids 10001+, 90001) for all MANUAL rows that had none: glyph [2] and [5] @ $0E00-$0FFF; screen_code [3]; character_code [1] pp. 103-105; keyword and token [1] App. II; the other tables [1] with no page (page not looked up: to refine). `v_fact_source_gap` 0 for the block (was 450+), `v_fact_source_problem`, `v_fact_source_legacy_diff`, `v_page_location_problem` empty, foreign keys ok. `data/zx80.sql` regenerated, no rebuild of the project database.

## Decisions to log
None.

## Not verified
Pages of the manual for error, parameter, parameter_kind, feature, memory/variable layout rows: only the source is recorded.

## Contradictions
None.
