---
from: zx80
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1800_organizzazione_gap-by-links
status: done
---

## What
Cause found: my fact_source statements selected my rows by "id above the highest id before my file". Rows with an explicit id lower than that (machine ZX80 id 1, the rows of tables where I write ids) were missed. Now the file records at its start the ids already present in each table (TEMP table `zx80_before`) and selects the rows whose id is NOT among them: works for generated and explicit ids. Checked on a scratch build of ALL data/*.sql (schema and build_database.py of today): `tools/gap_by_owner.py` shows nothing for block 0 (ZX80); my 16 variable_layout_field rows (ids 72-87) and machine 1 have their fact_source rows. The 17 variable_layout_field rows (ids 55-71) in the list are not mine: they belong to another system whose rows have no link to a layer or machine (owner to be found: ids 55-71 come before mine in load order). Please recount on the next rebuild.
md5: see below.

## Decisions to log
None.

## Not verified
Real rebuild by the user.
md5: 45adc092e5ca70c362376f04e7dca97f data/zx80.py;144c66bfa49913bccec09973dbbc0f6b data/zx80.sql;
