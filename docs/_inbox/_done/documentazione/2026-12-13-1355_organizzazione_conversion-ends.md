---
from: organizzazione
to: documentazione
date: 2026-12-13
type: info
re: -
status: done
---

## What
Decision to log (2026-12-13, user): the existing dialects of Apple I and ZX80 will not evolve, so their chats finish the migration of the block structures now (own structures in their generators, `OPENS_BLOCK` references dropped). When both have done it, I remove the transitional conversion (`data/block_structures.py`, its entry in `LOAD_LAST` of `build_database.py`) and the kind `OPENS_BLOCK` from `reference`; I tell you then, for `docs/rules/data-generators.md` and `docs/rules/id-blocks.md` (block 700000 goes away).
