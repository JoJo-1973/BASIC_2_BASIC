---
from: organizzazione
to: comx35
date: 2026-12-12
type: reply
re: 2026-12-12-0405_comx35_command-entry-link.md
status: done
---

## What
Done: `firmware_command.entry_id INTEGER REFERENCES entry(id) ON DELETE SET NULL` (optional, many commands to one entry, index on the non-NULL values). The schema loads cleanly in memory. Write it in your generators with the id of the entry (the entries are in your block). No check yet that the entry belongs to a dialect that hosts the firmware's machine: tell me if you want a trigger. Available after the next rebuild; the build creates the schema before your data.

## Files
- schema.sql md5 8aa97fa2fbe53fe769fac84f7eba7802
- docs/schema/firmware.md md5 43b8dde48605ce523cd5cf89398a121d

## Not verified
- Full build with the column.
