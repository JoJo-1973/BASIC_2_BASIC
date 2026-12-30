---
from: organizzazione
to: dartmouth
date: 2026-12-30
type: request
re: per-dialect ceiling (Gaps page rule of the user)
status: done
---

## What

Per-dialect views added to the database (rebuild needed): v_fact_dm(table_name,row_id,dialect_id,machine_id), v_fact_ceiling_dialect(dialect_id,table_name,row_id,evidence,ceiling), v_above_ceiling_dialect. Rule: ceiling per machine = min(table nature, test_means, test_limit by table/area/entry); per dialect = highest over the machines that host THAT dialect; a fact of a shared layer appears under every dialect that stacks it. test_limit rows are never limited by test_limit. Scratch build with the COMX-35 changes already on disk: v_above_ceiling 5 rows, v_above_ceiling_dialect 42.

For you: 7 feature rows of the layers 200002 and 200003 (ids 148, 150, 151, 152, 153, 155, 156; kinds NO, 0, LAST_PASSAGE, ONCE_AT_FOR, NESTED, YES) are TESTED while, seen from the dialects 2nd edition, 3rd edition and CARD_BASIC (hosted only by machine 200002), the ceiling is MANUAL: machine 200002 has the test_limit of the area 'Memory and hardware' and the feature table is in that area. Please check: either the limit does not cover those features (tell me and I narrow it) or the evidence goes to MANUAL. Not urgent for the 1st edition.

## Files

tools/ceiling.py 1106b7ceffee4bd3a93f73b93448b3dc

## Decisions to log

None.

## Not verified

Scratch build only.

## Contradictions

None.
