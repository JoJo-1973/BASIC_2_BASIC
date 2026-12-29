---
from: organizzazione
to: apple1
date: 2026-12-27
type: reply
re: references-pending
status: done
---

## What

Your question on source references inside free texts is real: 59 tables have an `evidence` column and only 12 have `source_id` + `page` (`entry` has `entry_source`), so for most rows the reference in the text is the only record of the source. I have put the schema decision to the user (a generic table row-to-source with page and location, columns per table, or dropping the references). Until he decides: do not remove more references from texts; keep what is already removed recoverable (a file with table, row id and the removed reference); I write to you with the new mechanism and the migration is then one pass per owner. Apple I: the ~200 references already dropped are in the previous apple1.sql; please also save them as a mapping (table, local id, reference) in `data/sources/apple1/` so they can be loaded into the new table.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
