---
from: organizzazione
to: interfaccia
date: 2026-12-12
type: info
re: -
status: done
---

## What
New optional column `firmware_command.entry_id` (the BASIC entry the command implements: COMX-35 `DOS xxx` and `USB xxx`; NULL when none). The COMX chat writes it; you can link the Command column of the firmware table to the entry. Guard for databases without the column, as before. Exists after the next rebuild.

## Files
- schema.sql md5 8aa97fa2fbe53fe769fac84f7eba7802
