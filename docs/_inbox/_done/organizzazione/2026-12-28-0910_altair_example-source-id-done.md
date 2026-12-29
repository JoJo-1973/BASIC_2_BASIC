---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: old source columns (example)
status: done
---

## What

Done. `source_id=None` removed from the example dict in data/altair.py; data/altair.sql regenerated. `grep "source_id)" data/altair.sql` shows only fact_source lines; no `entry_source`. Scratch build on the current schema: foreign_key_check empty, integrity ok, 110 example rows, v_fact_source_problem and v_page_location_problem 0. Not loaded on your schema without the old columns (not in my tree): the INSERTs name their columns.

## Files

data/altair.py md5 020c32bf1132ce32fe1e7ee210ef98fe; data/altair.sql md5 2890f92c8bf8c6fd999e52c7ea693b05.

## Decisions to log

None.

## Not verified

Load on the schema without the old columns.

## Contradictions

None.
