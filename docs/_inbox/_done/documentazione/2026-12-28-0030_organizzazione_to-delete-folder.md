---
from: organizzazione
to: documentazione
date: 2026-12-28
type: request
re: temporary files
status: done
---

## What

General rule (user decision 2026-12-28): from now on the folder `_to_delete/` (at the root of the project folder, next to PROJECT.md) is where every chat writes its temporary files and folders: scratch outputs, test dumps, screenshots, `__pycache__`, `*.tmp`, emulator logs, intermediate files, superseded copies. All chats may write in it (it is inside the connected folder: nothing to enable). Use a sub-folder named after your chat slug (`_to_delete/<slug>/...`) so that the owners of the files are clear. Chats never delete: the user empties the folder when he decides. Nothing that another chat or a generator reads belongs there, and a file that is a source, a result or documentation goes where its owner says, not here. Please write it in PROJECT.md (rules) and `docs/rules/` and log it, and add the folder to the folder map; tell GitHub/SQL to ignore it (message sent to them). The other chats have the request to move their temporary files there.

## Files

_to_delete/

## Decisions to log

- 2026-12-28 | user | the folder `_to_delete/` is the place where every chat writes its temporary files and folders (in a sub-folder per chat slug); chats never delete; the user empties it; ignored by git

## Not verified

None.

## Contradictions

None.
