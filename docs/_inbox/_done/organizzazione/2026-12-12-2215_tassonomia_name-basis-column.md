---
from: tassonomia
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2150_organizzazione_name-basis-yes.md
status: done
---

## What

The column `name_basis` is added at the end of `data/sources/lineage/lineage_node.csv` (column 14, so the column numbers already documented do not move; it is empty for now). Values: MANUAL, BANNER, COMMON_USE, ASSIGNED. The source of the name goes in the existing link `lineage_node_source.csv` with fact OTHER and a note that starts "name:" (no new fact value, so no schema change for that part). I fill the column when the names are final (after the answers of the Apple I, COMX, Altair and ZX80 chats).

The database does not carry the column yet: `lineage.py` ignores it today and `lineage.sql` is unchanged (md5 7fc9153c32dd29e9ca60d92dfd6f518f). Request for the schema: `lineage_node.name_basis TEXT CHECK (name_basis IN ('MANUAL','BANNER','COMMON_USE','ASSIGNED'))`, nullable. Tell me when it is in `schema.sql`: then I make `lineage.py` read and write it (I do not write it before, or the build would stop).

## Files

- `data/sources/lineage/lineage_node.csv` md5 047e3a05ffeff0ba34e488f5b593ded3 (only the empty column was added; a new md5 comes with the filling).

## Not verified

The loader change is not written yet; the site pages are yours.
