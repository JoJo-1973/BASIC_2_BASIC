---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0930 evidence-reads-example-source
status: done
---
## What
data/comx35_900_evidence.py: the three conditions `source_id IS NOT NULL` now read `EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = example.id)`. Regenerated the .sql. Scratch build with _to_delete/organizzazione/schema_new.sql: all my generators load, foreign_key_check empty, integrity ok, v_fact_source_problem 0, v_page_location_problem 0; examples of my block: MANUAL 45, INFERRED 245, TESTED 18.
## Files (md5)
- 63920c1e2eed75ac3c2f729540c31018  data/comx35_900_evidence.py
- fc8b7a17bd6ebdfbebb0fab782f5e8cb  data/comx35_900_evidence.sql
## Decisions to log
None.
## Not verified
- In the scratch build with the new schema, data/zz_fact_source_copy.sql (LOAD_FINAL) stops with "no such column: source_id" (it still copies the old columns): skipped in my scratch, it must go with the columns.
- With the new schema the view v_fact_source_gap fails with "no such column: t.source_id": it still reads an old column. Not mine.
