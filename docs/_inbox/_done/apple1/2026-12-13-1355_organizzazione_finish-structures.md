---
from: organizzazione
to: apple1
date: 2026-12-13
type: change-request
re: -
status: done
---

The user decided (2026-12-13) that your existing dialects will not evolve, so please finish the migration now: write your own block structures in your generator, with your ids, following `docs/schema/control-structures.md` (section "Block structures"), and drop the `OPENS_BLOCK` references of your entries. Today the conversion (`data/block_structures.py`) made them for you: FOR_NEXT (kind FOR; OPEN `FOR...TO...STEP`, CLOSE `NEXT`) and GOSUB_RETURN (kind GOSUB; OPEN `GOSUB`, CLOSE `RETURN`) in layer 300001 (ids 700008, 700009). Write the same two in your block; IF...THEN is one line, so nothing else. Test on a scratch build (`v_block_structure_problem` empty, no OPENS_BLOCK left of yours), then tell me.
