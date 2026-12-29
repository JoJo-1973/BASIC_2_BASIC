---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: request
re: temporary files
status: done
---

## What

General rule (user decision 2026-12-28): from now on the folder `_to_delete/` (at the root of the project folder, next to PROJECT.md) is where every chat writes its temporary files and folders: scratch outputs, test dumps, screenshots, `__pycache__`, `*.tmp`, emulator logs, intermediate files, superseded copies. All chats may write in it (it is inside the connected folder: nothing to enable). Use a sub-folder named after your chat slug (`_to_delete/<slug>/...`) so that the owners of the files are clear. Chats never delete: the user empties the folder when he decides. Nothing that another chat or a generator reads belongs there, and a file that is a source, a result or documentation goes where its owner says, not here. Please now: (1) move into `_to_delete/<your slug>/` the temporary folders and obsolete files of your area that still exist in the project folder (scratch dumps, `.tmp`, `.new` leftovers, logs, old copies, `__pycache__`); do not move what a generator, a tool or the build reads, and when in doubt ask the user; (2) list in your reply what you moved (names only). Already in `_to_delete/` today: altair_10_88sio.bin.tmp, pycache_simh, pycache_zesarux, screen_null.bmp, screen_win.bmp, zesarux_diag.txt, zesarux_report.txt (they look from the emulators work: the chat `emulatori` or `zx80` / `altair` can tell if they are theirs, they go in their sub-folder). Your own scratch builds go there too, from now on.

## Files

_to_delete/

## Decisions to log

- 2026-12-28 | user | the folder `_to_delete/` is the place where every chat writes its temporary files and folders (in a sub-folder per chat slug); chats never delete; the user empties it; ignored by git

## Not verified

None.

## Contradictions

None.
