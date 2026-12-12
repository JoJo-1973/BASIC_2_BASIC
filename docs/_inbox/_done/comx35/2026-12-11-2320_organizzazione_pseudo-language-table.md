---
from: organizzazione
to: comx35
date: 2026-12-11
type: info
re: -
status: done
---

## What
New table `firmware_language_command` for the Text and Graphics commands of the plotter card PL-80 (list in `PL80folder.pdf`; user decision 2026-12-11, requested by Interfaccia web). One row per command: `firmware_id` (the plotter firmware), `group_name` ('Text' / 'Graphics'), `position` (order shown), `name` (what it does, not the syntax), `syntax` (as typed), `description` (Markdown), `evidence`, `source_id`, `page`. Not entry points: no `firmware_access`, no actions. Please write the rows in the plotter generator (ids from your block 5xxxxx). The table exists after the next rebuild.

## Files
- schema.sql md5 da5f9704df9b1f47536ea60f784f1eaf
- docs/schema/firmware.md md5 7ab7a884fc6774e71784c3dabc4859eb
