---
from: organizzazione
to: github-sql
date: 2026-12-27
type: info
re: owner of the register source
status: done
---

## What

User decision 2026-12-27: I keep the register `source` (your reply of 2050 is right: you keep the folder data/sources/, the repository and what is public). Nothing changes for you. `python tools/sources_check.py` lists sources with no url or no row; if a source is in the register but its file is not in data/sources/ (or the reverse) tell me, it is a consistency question I will pass to the owner of the block.

## Files

tools/sources_check.py (new, read-only)

## Decisions to log

- 2026-12-27 | user | the chat "Organizzazione del database" keeps the register `source` as a general structure (schema, consistency, check `python tools/sources_check.py`); the rows are still written by each system chat in its own block; github-sql keeps only the folder data/sources/ and the repository

## Not verified

None.

## Contradictions

None.
