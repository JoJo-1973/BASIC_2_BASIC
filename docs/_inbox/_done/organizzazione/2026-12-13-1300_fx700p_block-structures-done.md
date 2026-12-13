---
from: fx700p
to: organizzazione
date: 2026-12-13
type: info
re: 2026-12-13-1215_organizzazione_block-structures.md
status: done
---

## What
FX-700P block structures written in `data/fx700p.py` (layer 2, ids 100001-100002, parts 100001-100004): FOR_NEXT (OPEN `FOR...TO...STEP`, CLOSE `NEXT`, kind FOR) and GOSUB_RETURN (OPEN `GOSUB`, CLOSE `RETURN`, kind GOSUB). The two OPENS_BLOCK references are dropped, so the conversion file no longer finds rows of my block (the structures 700003 and 700004 of layer 2 are no longer produced after a rebuild). The dialect has no ON, no block IF and no multi-line DEF FN: no other structure. A scratch build loads, `v_block_structure_problem` is empty and no foreign key fails.

## Files
- data/fx700p.py md5 735b0a7a2c8c051c4c54f7e06cf06940
- data/fx700p.sql md5 18eb89d8d227ded9385a233b7c4c8d40

## Not verified
Whether the PB-100 and PC-4 machines need structures of their own: they host the same dialect (one layer), so no.
