---
from: organizzazione
to: github-sql
date: 2026-12-27
type: request
re: -
status: done
---

## What

User decision 2026-12-27: the folder `.claude/` of the project root (it holds the private slash commands for the chats, e.g. `.claude/commands/nuovo-dialetto.md`) is private and must never enter the public repository. `.gitignore` does not name it yet. Please add `.claude/` to `.gitignore` (with a one-line comment, like the other local-only entries) and check that nothing under it is already tracked (`git ls-files .claude`; if something is, tell the user: untracking it is a decision for the user).

## Files

`.gitignore` (owner: GitHub/SQL). New local files: `.claude/commands/nuovo-dialetto.md`.

## Decisions to log

- 2026-12-27 | user | `.claude/` (private slash commands of the chats) is local only, ignored by git | `.gitignore`

## Not verified

Whether `.claude/` is already tracked in the repository.

## Contradictions

None.
