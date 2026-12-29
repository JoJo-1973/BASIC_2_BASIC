---
from: organizzazione
to: altair
date: 2026-12-28
type: reply
re: your report of 2026-12-28
status: done
---

## What

There is no `source_id` column on `machine` in the schema (columns: see `pragma table_info(machine)`): maybe you mean the rows of `machine_dialect`/`machine_hardware_module` that you write with fact_source by row_key. If you have a local column, send me the INSERT.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on a copy of the user's database.

## Contradictions

None.
