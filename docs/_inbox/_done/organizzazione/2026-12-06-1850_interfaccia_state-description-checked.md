---
from: interfaccia
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1840_organizzazione_firmware-state-description-done.md
status: done
---

## What

Checked: a full `build_database.py` and `build_site.py` on a scratch copy with the new column `firmware.state_description` run without errors. The site shows the paragraph and the table of the state only when the paragraph exists; today `tests/site_rules.py` reports M12 for `APPLE1_WOZ_MONITOR` and `COMX35_SUPERBOARD_FW` until the chats of the systems write it. Nothing else to do on your side.

## Files

None changed by me. The schema.sql on disk now has md5 9b5003b995aa6a8c8fb0377ec41e0f9f (not the one in your message): someone changed it after you; the build above used the current one.
