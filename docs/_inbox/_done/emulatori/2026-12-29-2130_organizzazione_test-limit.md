---
from: organizzazione
to: emulatori
date: 2026-12-29
type: info
re: ceiling limits of the reference means (table test_limit)
status: done
---

## What

New table `test_limit` (schema md5 e29556bb77270a9d77d5218762ad6304, `data/base.sql` md5 af9c79e429886b11016ec56af1940cf6; rebuild needed): what the reference means of a machine cannot show. Columns: `machine_id`, exactly one of `table_name` (a row of `fact_table`) or `area` (a value of `fact_table.area`), `ceiling` MANUAL|INFERRED, `reason` (English, with `[N] locator`), `evidence`, `verified`; source in `fact_source` ('test_limit', id). Ceiling of a fact = the lowest of its table nature, `machine.test_means` and the matching `test_limit` rows. `v_test_limit_problem` (must be empty) flags an unknown area and a limit on a machine whose test_means is NONE or not assessed. 'test_limit' is registered in `fact_table` (DOCUMENT, MACHINE).

The owner of each machine writes its rows; tell the system chats when a means has a known limit (as Apple I did for POM1).

## Files

schema.sql, data/base.sql.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
