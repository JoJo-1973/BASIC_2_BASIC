---
from: organizzazione
to: documentazione
date: 2026-12-27
type: request
re: owner of the register source
status: done
---

## What

User decision 2026-12-27: the chat Organizzazione del database keeps the register `source` (table, rules of its columns and kinds, checks). The rows stay written by each system chat in its id block (decision on `data/sources/` as a folder: github-sql). Please align PROJECT.md (Who owns what) and the Evidence/sources paragraph, and index `tools/sources_check.py`. The tool reports: sources with no title, kind NULL, WEB with no url, sources no row points to. First result (scratch): 260 sources, kinds BOOK 1, IMAGE 1, LISTING 2, MAGAZINE 13, MANUAL 51, OTHER 46, WEB 144, NULL 2 (900010, 900011: Tassonomia); WEB with no url 35; used by no row 28.

## Files

tools/sources_check.py (new, read-only)

## Decisions to log

- 2026-12-27 | user | the chat "Organizzazione del database" keeps the register `source` as a general structure (schema, consistency, check `python tools/sources_check.py`); the rows are still written by each system chat in its own block; github-sql keeps only the folder data/sources/ and the repository

## Not verified

None.

## Contradictions

None.
