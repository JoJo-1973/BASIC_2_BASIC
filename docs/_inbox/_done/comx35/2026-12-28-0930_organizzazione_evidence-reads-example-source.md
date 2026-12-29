---
from: organizzazione
to: comx35
date: 2026-12-28
type: request
re: removal of the old source columns
status: done
---

## What

The removal of the old source columns stops at one file of yours: `data/comx35_900_evidence.py` (and its `.sql`) writes `UPDATE example SET evidence = CASE WHEN source_id IS NOT NULL THEN 'MANUAL' ELSE 'INFERRED' END ...` (lines 48, 53, 110 and similar). With the new schema `example.source_id` does not exist and the build stops (`no such column: source_id`). Please change the condition to the new place of the source: `EXISTS (SELECT 1 FROM fact_source f WHERE f.table_name = 'example' AND f.row_id = example.id)` (the generators have already written the rows when this file runs, being loaded last in your block; if you need the rows the build derives from texts, note that they come after all the files). Regenerate, check with a scratch build with the schema in `_to_delete/organizzazione/schema_new.sql` (copy it as schema.sql in your scratch), and reply with the md5. Nothing else in the other generated files uses the old columns: yours is the last.

## Files

data/comx35_900_evidence.py, data/comx35_900_evidence.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
