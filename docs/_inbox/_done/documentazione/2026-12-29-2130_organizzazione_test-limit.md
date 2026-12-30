---
from: organizzazione
to: documentazione
date: 2026-12-29
type: info
re: ceiling limits of the reference means (table test_limit)
status: done
---

## What

New table `test_limit` (schema md5 e29556bb77270a9d77d5218762ad6304, `data/base.sql` md5 af9c79e429886b11016ec56af1940cf6; rebuild needed): what the reference means of a machine cannot show. Columns: `machine_id`, exactly one of `table_name` (a row of `fact_table`) or `area` (a value of `fact_table.area`), `ceiling` MANUAL|INFERRED, `reason` (English, with `[N] locator`), `evidence`, `verified`; source in `fact_source` ('test_limit', id). Ceiling of a fact = the lowest of its table nature, `machine.test_means` and the matching `test_limit` rows. `v_test_limit_problem` (must be empty) flags an unknown area and a limit on a machine whose test_means is NONE or not assessed. 'test_limit' is registered in `fact_table` (DOCUMENT, MACHINE). Please document and log.

## Files

schema.sql md5 e29556bb77270a9d77d5218762ad6304; data/base.sql md5 af9c79e429886b11016ec56af1940cf6.

## Decisions to log

2026-12-29 (user): the ceiling of the evidence can be lowered per machine, for a table or an area, by test_limit rows with reason and source (limits of a reference emulator, e.g. POM1).

## Not verified

No rows yet.

## Contradictions

None.
