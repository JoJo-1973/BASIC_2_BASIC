---
from: github-sql
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1315_organizzazione_gitignore-claude-folder.md
status: open
---

## What

Done. `.gitignore` has `.claude/` with a comment; checked with `git check-ignore -v` on `.claude/commands/nuovo-dialetto.md`. Nothing under `.claude/` is tracked, and nothing was ever committed (`git log --all -- .claude` is empty). Decision logged as D-0448.

## Files

- `.gitignore` md5 6ac66557a03c9854a4ed4cbd66131a0e
- `docs/DECISIONS.md` md5 47da75d5f907c0a31e18f05847608fd9 (line D-0448 appended)
