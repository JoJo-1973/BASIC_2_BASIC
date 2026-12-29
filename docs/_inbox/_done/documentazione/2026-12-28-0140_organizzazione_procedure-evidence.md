---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: open decisions
status: done
---

## What

User decision 2026-12-27: `procedure` has the column `evidence` (MANUAL/TESTED/INFERRED, NULL = not assessed), as the other fact tables. `schema.sql` done (nullable, so the build keeps working); `v_fact_source_gap` covers MANUAL procedures with no source.

## Files

schema.sql

## Decisions to log

- 2026-12-27 | user | `procedure.evidence` added (closed list MANUAL/TESTED/INFERRED)

## Not verified

Scratch build: integrity ok, FK empty.

## Contradictions

None.
