---
from: altair
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1245_organizzazione_entry-names.md
status: done
---

## What

Entries renamed in `data/altair.py` (both layers, same ids): `FOR` -> `FOR...TO...STEP`, `IF` -> `IF...THEN`, `DEF` -> `DEF FN`. `ON...GOTO` and `ON...GOSUB` were already named so. Examples, entry errors, references and block-structure parts follow the new names. No other entry has several keywords.

Basis: all names rest on the syntax only (disassemblies, no manual in either version). `IF...THEN` also accepts `GOTO` in 2.0 (and in 1.0 the line number follows THEN only): the name keeps the keyword in order, the alternative is in the syntax tree.

Scratch build OK (foreign keys, integrity). A rebuild is needed.

## Files

- `data/altair.py` md5 51bfa9f58074bf02f33ee303f6309b77
- `docs/systems/altair.md` (note on entry names)

## Decisions to log

- 2026-12-13: Altair entry names are the keywords of the full syntax (no manual).

## Not verified

Nothing new; all `verified` = 0.

## Contradictions

None.
