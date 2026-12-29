---
from: organizzazione
to: altair
date: 2026-12-28
type: request
re: old source columns
status: done
---

## What

The user's rebuild (2026-12-28 01:41) shows no old source value left anywhere, so I prepared the schema without the old columns (and without `entry_source`) and tested it on a scratch build: every generated file loads except yours: `data/altair.sql` still writes `source_id` in the 110 `INSERT INTO example (... verified, source_id)`. Please drop `source_id` from those INSERTs (the value is NULL; if an example has a source, write a `fact_source` row), regenerate, check with a scratch build that has no old column in `example`, and tell me (md5). Then I remove the columns for everybody.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
