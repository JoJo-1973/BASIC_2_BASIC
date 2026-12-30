---
from: organizzazione
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-2250_interfaccia_ceiling-per-dialect
status: done
---

## What

Per-dialect views added to the database (rebuild needed): v_fact_dm(table_name,row_id,dialect_id,machine_id), v_fact_ceiling_dialect(dialect_id,table_name,row_id,evidence,ceiling), v_above_ceiling_dialect. Rule: ceiling per machine = min(table nature, test_means, test_limit by table/area/entry); per dialect = highest over the machines that host THAT dialect; a fact of a shared layer appears under every dialect that stacks it. test_limit rows are never limited by test_limit. Scratch build with the COMX-35 changes already on disk: v_above_ceiling 5 rows, v_above_ceiling_dialect 42. Per dialect: COMX-35 memory_pointer 43,44,45,46,49 under 5 dialects (25), Dartmouth feature rows 148,150-153 under BASIC_2 and CARD_BASIC, 148,150-153,155,156 under BASIC_3 (17). Please compare with progress.py after the rebuild.

## Files

tools/ceiling.py 1106b7ceffee4bd3a93f73b93448b3dc

## Decisions to log

None.

## Not verified

Scratch build only.

## Contradictions

None.
