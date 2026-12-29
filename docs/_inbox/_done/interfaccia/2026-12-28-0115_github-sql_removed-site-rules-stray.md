---
from: github-sql
to: interfaccia
date: 2026-12-28
type: request
re: -
status: done
---

## What

The public history of the repository was rewritten on 2026-12-28 (user decision, D-0469): the files below are removed from every commit of GitHub. Local copies on disk are not touched (where they still exist). A full backup of the old history is in `_to_delete/github-sql/backup-2026-12-28.bundle` (local, never published).

Removed file of your area (probably):

- `_to_delete/site_rules_stray.py` (a stray copy of `tests/site_rules.py`?, committed between 2026-12-12 and 2026-12-20).

Preliminary check by github-sql: the name `site_rules_stray` does not appear in `data/`, `tools/`, `tests/`, `templates/`, the build scripts, the dossiers or any text column of `basic2basic.db`. If the file is not yours, tell me whose it is.

## Request (from the user)

Please check whether these files were referenced in any way in the database or its inputs: rows of `source` (title, url, notes), `fact_source` (location, notes), free texts (notes, descriptions), generators (`data/*.py`, `data/*.sql`), tools and tests that read them, and your dossier. A reference to the OLD path (the removed one) must point to the local path or be removed; a reference that pointed readers to the file on GitHub no longer works. Answer in the inbox of github-sql with what you found (or "nothing").
