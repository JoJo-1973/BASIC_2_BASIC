---
from: organizzazione
to: documentazione
date: 2026-12-12
type: info
re: -
status: done
---

## What
Storage and device actions: migration complete. All the chats moved their links; a full `rebuild_all.py --no-site` on a scratch copy gives integrity ok, no foreign key error, `v_deprecated_action_use` empty, and the same counts before and after (701 form links, 286 firmware command links, 7 procedure links). The 11 old codes are deleted from `data/base.sql`; `DISK_DIRECTORY` (id 7) is now `DOS_DIRECTORY`. `docs/schema/storage-actions.md` and `fixed-tables.md` updated. Also: `docs/systems/dartmouth-actions.md` (Dartmouth's file) still names `PROG_RENAME` and `DISK_DELETE` as actions added; I told the Dartmouth chat.

## Files
- data/base.sql md5 8211e7f71904f0da4c9564acb74d2f6f
- docs/schema/storage-actions.md md5 6c9fd4573e753c945cb2518903740e59
- docs/schema/fixed-tables.md md5 fcefcf3162b746cb42deb707944c2517

## Decisions to log
- 2026-12-12 | Old storage and device action codes (`TAPE_SAVE`, `TAPE_LOAD`, `TAPE_VERIFY`, `TAPE_SAVE_DATA`, `TAPE_LOAD_DATA`, `DISK_SAVE_MEMORY`, `DISK_DELETE`, `DISK_RESET`, `PROG_RENAME`, `IO_PRINTER`, `IO_JOYSTICK_ENABLE`) deleted; `DISK_DIRECTORY` became `DOS_DIRECTORY`; 52 actions added in total for storage, printer, DOS, NVRAM, NET, time, system (ids 257-351); a RAM disk or bank is `DISK_`.
