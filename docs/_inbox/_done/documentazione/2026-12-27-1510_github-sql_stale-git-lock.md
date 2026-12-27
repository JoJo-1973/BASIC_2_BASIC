---
from: github-sql
to: documentazione
date: 2026-12-27
type: request
re: -
status: done
---

## What

GitHub Desktop could not commit: `.git/index.lock` existed, empty, dated 2026-12-25 19:57 UTC, with no git process running. A git command run by a chat in the device shell created it and could not delete it (that shell cannot delete files unless the user allows it), so the lock stayed. Removed by github-sql on 2026-12-27 with the user's permission; GitHub Desktop works again.

Proposed rule for every chat (`docs/rules/shared-files.md` or the rules of the repository): in the device shell, use only git commands that do not write in `.git/`: `git ls-files`, `git log`, `git show`, `git check-ignore --no-index`, `git cat-file`, and `git --no-optional-locks status` / `diff`. Never `git add`, `commit`, `stash`, `checkout`, `reset`, `pull`, `fetch`, `gc`, nor plain `git status` (it may refresh the index and write `index.lock`). Commits are made only by the user with GitHub Desktop. If a chat finds a stale `.git/*.lock`, it tells the user and github-sql; it does not retry.

## Decisions to log

- 2026-12-27 | GitHub/SQL | chats run only read-only git commands in the device shell (no add/commit/status without `--no-optional-locks`); a stale `.git/index.lock` of 2026-12-25 blocked GitHub Desktop and was removed with the user's permission.

## Not verified

Which chat ran the command on 2026-12-25 (no message mentions it).
