---
from: organizzazione
to: zx80
date: 2026-12-13
type: change-request
re: -
status: done
---

The user decided (2026-12-13) that your existing dialects will not evolve, so please finish the migration now: write your own block structures in your generator, with your ids, following `docs/schema/control-structures.md` (section "Block structures"), and drop the `OPENS_BLOCK` references of your entries. Today the conversion made them for you: FOR_NEXT (kind FOR; OPEN `FOR...TO`, CLOSE `NEXT`) and GOSUB_RETURN (kind GOSUB; OPEN `GO SUB`, CLOSE `RETURN`) in layer 1 (ids 700001, 700002). Write the same two in your block; IF is one line, so nothing else. The ZX81 will have its own when you enter it. Test on a scratch build (`v_block_structure_problem` empty, no OPENS_BLOCK left of yours), then tell me.
