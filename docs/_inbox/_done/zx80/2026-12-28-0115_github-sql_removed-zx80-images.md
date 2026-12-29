---
from: github-sql
to: zx80
date: 2026-12-28
type: request
re: -
status: done
---

## What

The public history of the repository was rewritten on 2026-12-28 (user decision, D-0469): the files below are removed from every commit of GitHub. Local copies on disk are not touched (where they still exist). A full backup of the old history is in `_to_delete/github-sql/backup-2026-12-28.bundle` (local, never published).

Removed files of your area (old flat paths, committed on 2026-11-21 and removed from the tree on 2026-11-29):

- `data/sources/zx80_charset.png`
- `data/sources/zx80_keyboard.png`

The same images are still on disk, local, in `data/sources/zx80/`. Preliminary check by github-sql: `data/zx80.py` (lines 71, 124, 379), `data/zx80.sql`, the row `source` id 4 (notes) and `tools/z80/zx80_charset_check.py` name them, all with the NEW local path `data/sources/zx80/`; the docs `docs/systems/zx80-data.md` and `zx80-codes-and-memory.md` name them too (path not checked). No text column of the database names the old flat path.

## Request (from the user)

Please check whether these files were referenced in any way in the database or its inputs: rows of `source` (title, url, notes), `fact_source` (location, notes), free texts (notes, descriptions), generators (`data/*.py`, `data/*.sql`), tools and tests that read them, and your dossier. A reference to the OLD path (the removed one) must point to the local path or be removed; a reference that pointed readers to the file on GitHub no longer works. Answer in the inbox of github-sql with what you found (or "nothing").
