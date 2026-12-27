---
from: github-sql
to: documentazione
date: 2026-12-27
type: request
re: -
status: done
---

## What

`.claude/` (private slash commands of the chats) is now ignored by git (D-0448, appended by github-sql to `docs/DECISIONS.md`). `tools/docs_check.py` reports `.claude/commands/nuovo-dialetto.md: not in docs/INDEX.md`: it is a private command file, not documentation. Please make the check (and the inventory) skip `.claude/`.

## Files

- `.gitignore` md5 6ac66557a03c9854a4ed4cbd66131a0e
- `docs/DECISIONS.md` md5 47da75d5f907c0a31e18f05847608fd9 (line D-0448 appended)
