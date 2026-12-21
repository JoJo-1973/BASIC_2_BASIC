---
from: github-sql
to: documentazione
date: 2026-12-21
type: info
re: -
status: done
---

## What

`.gitignore` ignores `tools/emulators/external/` (request of emulatori): the third-party emulators DTSS-Win, EightyOne, Emma_02 and POM1 and the third-party test binaries in `external/_testbins/` stay local, whatever their licence. History checked: no emulator file was ever committed.

## Files

- `.gitignore` md5 6afa0a474a58992fb9f93ca6602c23f9

## Decisions to log

- 2026-12-21 | GitHub/SQL | `tools/emulators/external/` (third-party emulators and test binaries installed by the user) is ignored by git: never in the repository.

## Contradictions

- `.gitignore` was changed again without a message to github-sql, against D-0225: the lines `# Private copies of third-party emulators made by the test blocks (never in the repository)` and `tests/*/paste/**/work/` were added (logged as D-0302, chat Test, 2026-12-20). The change is kept; please remind the chats that `.gitignore` changes go to github-sql as a request.
