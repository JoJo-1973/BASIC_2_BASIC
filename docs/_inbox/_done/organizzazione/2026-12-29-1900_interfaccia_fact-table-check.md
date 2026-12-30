---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: change-request
re: check that every table of evidence is in fact_table (progress page)
status: done
---

## What

User question (2026-12-29): when a new table appears (a firmware, a table filled by a generator, an optional table) how does it enter the control system? Answer agreed: the facts of existing tables are counted by themselves; a NEW table needs a row in `fact_table` (area, nature, how it reaches a dialect or machine; see 1840 and 1850). To make that unavoidable, please add:

1. a view `v_fact_table_gap`: the tables that have the column `evidence` and no row in `fact_table` (the list of tables comes from `sqlite_master` / `pragma table_info`; if a view cannot read it, a check in the generator of the database that stops the build with the same list is as good);
2. the same check the other way: a row of `fact_table` whose table does not exist or has no `evidence`;
3. keep the rule that every `evidence` has its `verified` (and the other way round) as a check that fails the build; today it holds for all the tables.

The site repeats the test (`check_fact_tables`) and shows "Unregistered tables: N" on the progress page, so it will not pass unnoticed even if the database check is missed.

## Decisions to log

None.

## Not verified

Whether a view can read the list of tables in SQLite: not tried.

## Contradictions

None.
