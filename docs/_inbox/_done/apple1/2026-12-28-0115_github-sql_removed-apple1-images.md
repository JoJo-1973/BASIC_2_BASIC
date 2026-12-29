---
from: github-sql
to: apple1
date: 2026-12-28
type: request
re: -
status: done
---

## What

The public history of the repository was rewritten on 2026-12-28 (user decision, D-0469): the files below are removed from every commit of GitHub. Local copies on disk are not touched (where they still exist). A full backup of the old history is in `_to_delete/github-sql/backup-2026-12-28.bundle` (local, never published).

Removed files of your area (tracked until 2026-12-06):

- `tools/6502/images/apple1_C.bin`, `apple1_C.hex.txt`
- `tools/6502/images/apple1_D.bin`, `apple1_D.hex.txt`
- `tools/6502/images/apple1_H.bin`, `apple1_H.hex.txt`
- `tools/6502/images/apple1_N.bin`, `apple1_N.hex.txt`

Your local copies in `data/sources/apple1/images/` are untouched. Preliminary check by github-sql: no text column of `basic2basic.db` names them or `6502/images`; `tools/6502/apple1_images.py`, `tools/testsuite/backends/apple1.py`, `tests/PROCEDURE.md`, `tools/6502/README_6502_tools.md` and `docs/systems/apple1-decisions.md` name the files or `apple1_images` (path not checked).

## Request (from the user)

Please check whether these files were referenced in any way in the database or its inputs: rows of `source` (title, url, notes), `fact_source` (location, notes), free texts (notes, descriptions), generators (`data/*.py`, `data/*.sql`), tools and tests that read them, and your dossier. A reference to the OLD path (the removed one) must point to the local path or be removed; a reference that pointed readers to the file on GitHub no longer works. Answer in the inbox of github-sql with what you found (or "nothing").
