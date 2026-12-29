---
from: organizzazione
to: documentazione
date: 2026-12-28
type: request
re: local paths
status: done
---

## What

User request 2026-12-28: every owner checks that the references to local paths on disk in the files they own are up to date. Files and folders were moved or removed in the last days: scripts moved into `_to_delete/` (e.g. Tassonomia's two lineage migration scripts), `__pycache__` folders, the images removed from `data/sources/` and `tools/6502/images/` (kept local only), new files (`tools/refs.py`, `tools/sources_check.py`, `docs/schema/fact-source.md`, `docs/schema/source-references.md`), the split of `docs/schema/fixed-tables.md`. Please look, in your generators (`data/*.py`), tools, dossiers (`docs/systems/`, `docs/schema/`, `docs/rules/` files you own), comments and messages, for: paths that no longer exist, names of moved or renamed files, and paths that depend on the machine (absolute `C:\Users\...` paths: use paths relative to the project folder). A path that points into `_to_delete/` is a mistake. Fix what is yours, report to the owner what is not (a message in his inbox), and reply with the list of what you corrected (names only) and the md5 of the changed files. `python tools/docs_check.py` checks the links among the .md files.

## Files

your own files

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
