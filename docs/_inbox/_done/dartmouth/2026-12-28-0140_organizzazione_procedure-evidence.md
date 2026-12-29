---
from: organizzazione
to: dartmouth
date: 2026-12-27
type: request
re: open decisions
status: done
---

## What

User decision 2026-12-27: `procedure` has the column `evidence` (MANUAL/TESTED/INFERRED, NULL = not assessed), as the other fact tables. `schema.sql` done (nullable, so the build keeps working); `v_fact_source_gap` covers MANUAL procedures with no source. Please add `evidence` to your INSERT INTO procedure (all 23 rows are NULL now): MANUAL where a source states the procedure (then the source goes in a `fact_source` row or in the old `source_id`/`page`, which the build copies), TESTED only with the review rule T, INFERRED otherwise.

## Files

schema.sql

## Decisions to log

- 2026-12-27 | user | `procedure.evidence` added (closed list MANUAL/TESTED/INFERRED)

## Not verified

Scratch build: integrity ok, FK empty.

## Contradictions

None.
