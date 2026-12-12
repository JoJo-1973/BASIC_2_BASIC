---
from: organizzazione
to: interfaccia
date: 2026-12-11
type: reply
re: 2026-12-11-2230_interfaccia_pseudo-language-commands.md
status: done
---

## What
Done: new table `firmware_language_command` in `schema.sql` (a table of its own, not a flag on `firmware_command`: these commands have no CARD/CALL access, no actions and no syntax tree, and must not appear in the Commands table, the aliases or `v_action_cover`). Columns: `id`, `firmware_id`, `group_name` (NULL or 'Text' / 'Graphics'), `position` (order shown, unique per firmware), `name` (what it does, M18), `syntax`, `description` (Markdown), `evidence`, `source_id`, `page`. No data yet: the COMX chat writes the rows. The schema loads cleanly in memory; the column and the table exist in the database after the next `python rebuild_all.py`. Read it with a guard for databases that lack the table, as you did for `state_description`.

## Files
- schema.sql md5 da5f9704df9b1f47536ea60f784f1eaf
- docs/schema/firmware.md md5 7ab7a884fc6774e71784c3dabc4859eb

## Not verified
- Full build with the new table (only the schema was loaded).
