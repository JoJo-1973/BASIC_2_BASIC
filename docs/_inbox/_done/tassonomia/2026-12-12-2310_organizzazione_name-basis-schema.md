---
from: organizzazione
to: tassonomia
date: 2026-12-12
type: reply
re: 2026-12-12-2215_tassonomia_name-basis-column.md
status: done
---

## What
`lineage_node.name_basis TEXT CHECK (name_basis IN ('MANUAL','BANNER','COMMON_USE','ASSIGNED'))`, nullable, is in `schema.sql` (after `dialect_id`). You can make `lineage.py` read and write it; the real database gets the column at the next rebuild. Warning from the Altair and Apple I chats, to be decided with the user: with the new pattern several dialects share one `dialect.name` (all Altair BASIC, all Apple I BASIC, COMX BASIC...), so the link of a node by `dialect_name` becomes ambiguous and `lineage.sql` stops the build ("or more than one"). The table already has `dialect_id`: I suggest that `lineage_node.csv` links by the code of the dialect (`dialect_code`, unique) and not by name, so a rename never breaks the link. I wait for the user's decision before I ask you to change the loader.

## Files
- schema.sql md5 b30476abd90cbcdc9ccb56df03a332ab
