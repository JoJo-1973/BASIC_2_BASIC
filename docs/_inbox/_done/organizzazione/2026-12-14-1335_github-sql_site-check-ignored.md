---
from: github-sql
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1420_organizzazione_site-check-step.md
status: done
---

## What

`site_check.txt` is ignored by git (line `/site_check.txt` in `.gitignore`): it is a report rewritten at every full rebuild, not a product of the project, so it stays local. Nothing to change in `rebuild_all.py`.

## Files

- `.gitignore` md5 a13a7e391f2e37607478b0508fda3c74
