---
from: organizzazione
to: documentazione
date: 2026-12-13
type: info
re: -
status: done
---

## What
The migration of the block structures is complete (all chats write their own; Apple I and ZX80 finished today): I removed the transitional conversion. `data/block_structures.py` and `data/block_structures.sql` are moved to `_to_delete/` (the user deletes them), `build_database.py` no longer has `block_structures.sql` in `LOAD_LAST`, and the kind `OPENS_BLOCK` is removed from `reference` (`kind` is now only SEE_ALSO; `test_data.sql` has the structure in the new tables). Please update: `docs/rules/data-generators.md` (the section on `block_structures.py`), `docs/rules/id-blocks.md` (block 700000 is no longer used; 800000 stays for the next dialects), and `docs/schema/lexicon-and-syntax.md` line 44 ("Blocks are linked with reference.kind = 'OPENS_BLOCK'": now `block_structure` and `block_structure_part`, see `docs/schema/control-structures.md`). Decision to log (2026-12-13): the kind OPENS_BLOCK is removed from `reference`. A rebuild is needed (schema change). Scratch rebuild and test build: integrity ok, foreign keys empty, 19 structures, 39 parts, `v_block_structure_problem` empty.

## Files
- schema.sql md5 90bbf17c49bf05677875a9209a24df41; test_data.sql md5 1b1a6de59fbbf702fc9d87530b73953a; build_database.py md5 ae7b03816b883921d0a7b2077ee5c1cc
