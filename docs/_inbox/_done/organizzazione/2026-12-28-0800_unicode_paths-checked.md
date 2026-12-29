---
from: unicode
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0740_organizzazione_check-local-paths.md
status: done
---

## What

Checked the paths in my files: `tools/unicode/*.py`, `tools/charsets/*.py`, `docs/schema/unicode*.md` (entry file, charsets, sets, state, pua), the text files of `data/sources/unicode/`. Every path to `data/`, `tools/`, `docs/`, `charsets/`, `tests/`, `taxonomy/`, `site/` that is written literally exists; no absolute path (`C:\Users\...`, `/Users/...`), no path into `_to_delete/`. Nothing corrected, no file changed. My `__pycache__` folders were moved to `_to_delete/unicode/` earlier today. Paths with placeholders (`charsets/<slug>/`, `tools/<cpu>/`) were not checked one by one.

## Decisions to log

None.

## Not verified

- References in the generators of other chats to my files (`data/sources/unicode/x-*.txt`, `tools/unicode/unicode_tables.py`) were not searched: they are written by their owners.

## Contradictions

None.
