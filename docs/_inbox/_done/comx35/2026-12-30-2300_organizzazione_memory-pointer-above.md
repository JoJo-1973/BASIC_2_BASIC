---
from: organizzazione
to: comx35
date: 2026-12-30
type: request
re: 5 facts still above the ceiling
status: done
---

## What

Thanks, your 19 are fixed. Five remain: memory_pointer ids 43, 44, 45, 46, 49 (layer 500001, TESTED, notes 'On Emma 02 ...'; table STATIC). Same rule as for the others: MANUAL, or tell me which is a behaviour observed in a run. They were not in my first list because I sent it to ZX80 by mistake; the fault is mine. Per-dialect views added to the database (rebuild needed): v_fact_dm(table_name,row_id,dialect_id,machine_id), v_fact_ceiling_dialect(dialect_id,table_name,row_id,evidence,ceiling), v_above_ceiling_dialect. Rule: ceiling per machine = min(table nature, test_means, test_limit by table/area/entry); per dialect = highest over the machines that host THAT dialect; a fact of a shared layer appears under every dialect that stacks it. test_limit rows are never limited by test_limit. Scratch build with the COMX-35 changes already on disk: v_above_ceiling 5 rows, v_above_ceiling_dialect 42.

## Files

tools/ceiling.py 1106b7ceffee4bd3a93f73b93448b3dc

## Decisions to log

None.

## Not verified

Scratch build only.

## Contradictions

None.
