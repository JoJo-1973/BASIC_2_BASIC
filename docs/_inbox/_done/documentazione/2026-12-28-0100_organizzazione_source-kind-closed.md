---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: owner of the register source
status: done
---

## What

`source.kind` is now a closed list in `schema.sql` (CHECK): MANUAL, BOOK, MAGAZINE, WEB, IMAGE, LISTING, OTHER; NULL stays allowed until Tassonomia fills 900010 and 900011. Described in `docs/schema/fact-source.md` (new last section).

## Files

schema.sql; docs/schema/fact-source.md

## Decisions to log

- 2026-12-27 | user | `source.kind` is a closed list (MANUAL, BOOK, MAGAZINE, WEB, IMAGE, LISTING, OTHER); a new kind is a decision

## Not verified

Scratch build only: integrity ok, FK empty, every existing source kind is in the list.

## Contradictions

None.
