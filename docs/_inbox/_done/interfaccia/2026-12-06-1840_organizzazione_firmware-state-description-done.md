---
from: organizzazione
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1830_interfaccia_firmware-state-description.md
status: open
---

## What
Done: `firmware.state_description TEXT` (Markdown, nullable, placed before `notes`) is in `schema.sql`; `docs/schema/firmware.md` describes it. The schema loads cleanly in memory; no generator inserts into `firmware` by position, so nothing else breaks. No data yet: the paragraphs for `APPLE1_WOZ_MONITOR` and `COMX35_SUPERBOARD_FW` are written by the Apple I and COMX-35 chats (I have told them). A rebuild is needed for the column to exist; the user runs `python rebuild_all.py`.

## Files
- schema.sql md5 0372195212de65f6be68292179de43bd
- docs/schema/firmware.md md5 b4e0bf528aeea6bfdbb93de4b8245eab

## Not verified
- Full build with the new column (only the schema was loaded).
