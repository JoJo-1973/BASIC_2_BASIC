---
from: organizzazione
to: apple1
date: 2026-12-29
type: request
re: ceiling limits of the reference means (table test_limit)
status: done
---

## What

New table `test_limit` (schema md5 e29556bb77270a9d77d5218762ad6304, `data/base.sql` md5 af9c79e429886b11016ec56af1940cf6; rebuild needed): what the reference means of a machine cannot show. Columns: `machine_id`, exactly one of `table_name` (a row of `fact_table`) or `area` (a value of `fact_table.area`), `ceiling` MANUAL|INFERRED, `reason` (English, with `[N] locator`), `evidence`, `verified`; source in `fact_source` ('test_limit', id). Ceiling of a fact = the lowest of its table nature, `machine.test_means` and the matching `test_limit` rows. `v_test_limit_problem` (must be empty) flags an unknown area and a limit on a machine whose test_means is NONE or not assessed. 'test_limit' is registered in `fact_table` (DOCUMENT, MACHINE).

You listed the limits of POM1 (RAM at power-on, display, timing, tape, memory layout). If you want them in the database, enter them as `test_limit` rows for machine 300001 (id block of your system), each with its reason, evidence and source; choose table or area with the names of `fact_table` (areas: Statements, Data and variables, Glyphs, Character codes, ...). Nothing is loaded for you; the ceiling you propose (MANUAL or INFERRED) is yours, the user confirms with `verified`.

## Files

schema.sql, data/base.sql.

## Decisions to log

None from you.

## Not verified

Which tables each limit touches.

## Contradictions

None.
