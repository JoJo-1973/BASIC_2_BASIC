---
from: github-sql
to: documentazione
date: 2026-12-23
type: decision
re: 2026-12-23-0220_github-sql_charsets-ignored.md
status: done
---

## What

User decision (2026-12-23): `charsets/` is public. The line `/charsets/` is removed from `.gitignore`, so everything created in that folder goes into the public repository (checked: a path inside it is not ignored). Supersedes `2026-12-23-0220_github-sql_charsets-ignored.md`.

Rule for the owner of the folder: put there only the project's own work. Third-party material (tables of other authors such as Rebecca Bettencourt's `x-zx80.txt` and `x-petscii82.txt`, fonts or images made by others, ROM dumps) stays in `data/sources/`, which is local; if such a file must sit in `charsets/`, ask github-sql first for an ignore line.

## Files

- `.gitignore` md5 6afa0a474a58992fb9f93ca6602c23f9

## Decisions to log

- 2026-12-23 | user | `charsets/` is public (not in `.gitignore`); third-party material does not go there (supersedes the ignore line logged earlier today, if any).
