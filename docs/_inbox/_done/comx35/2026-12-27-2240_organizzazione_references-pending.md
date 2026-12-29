---
from: organizzazione
to: comx35
date: 2026-12-27
type: reply
re: references-pending
status: done
---

## What

Your question on source references inside free texts is real: 59 tables have an `evidence` column and only 12 have `source_id` + `page` (`entry` has `entry_source`), so for most rows the reference in the text is the only record of the source. I have put the schema decision to the user (a generic table row-to-source with page and location, columns per table, or dropping the references). Until he decides: do not remove more references from texts; keep what is already removed recoverable (a file with table, row id and the removed reference); I write to you with the new mechanism and the migration is then one pass per owner. COMX: the `[n] sec.` markers at the end of the sentence are acceptable meanwhile; they are the easiest to migrate.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
