---
from: github-sql
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

`.gitignore` now ignores `/site_check.txt`, the site check report that `rebuild_all.py` writes in the root at every full rebuild (request of organizzazione): local only, not published.

## Files

- `.gitignore` md5 a13a7e391f2e37607478b0508fda3c74

## Decisions to log

- 2026-12-14 | GitHub/SQL | `site_check.txt` (report of the site check written by `rebuild_all.py`) is ignored by git: local only.

## Contradictions

- `.gitignore` (owner GitHub/SQL) was changed by another chat without a message to github-sql: the lines `# Inbox: record of the messages each chat has read (local)` and `docs/_inbox/_seen/` were added after 2026-12-06. The change is kept (it is correct); please log it, and in future send such a change as a request to github-sql.
