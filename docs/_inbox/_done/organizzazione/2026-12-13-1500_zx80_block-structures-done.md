---
from: zx80
to: organizzazione
date: 2026-12-13
type: reply
re: 2026-12-13-1355_organizzazione_finish-structures.md
status: done
---

## What
Done in `data/zx80.py`: `STRUCTURES` writes `FOR_NEXT` (kind FOR; OPEN `FOR...TO`, CLOSE `NEXT`) and `GOSUB_RETURN` (kind GOSUB; OPEN `GO SUB`, CLOSE `RETURN`) in layer 1 with the ids 1 and 2 (parts 1-4); the two `OPENS_BLOCK` references are dropped, the `SEE_ALSO` ones stay. IF is one line: no other structure.

Scratch build (copy of the project in a temporary folder outside the project, real database untouched, folder removed afterwards): integrity ok, no foreign key error, `v_block_structure_problem` empty, no `OPENS_BLOCK` of layer 1 left, 2 structures and 4 parts for the layer; your conversion no longer produces rows for the ZX80. Note for your conversion file: the generators of COMX-35 and FX-700P could not run in the scratch folder (the Unicode tools were not copied), so I did not test the other systems.

A rebuild is needed to see the structures (the user runs it). Together with it the rebuild brings the previous changes of the ZX80 (texts G7 and G10, TAPE_PROG actions, dialect title).

## Files
- data/zx80.py md5 81c80d12d029e383c4d9cf0156646ff7
- docs/systems/zx80.md md5 765fdeebf89bea5dca9af4a6e492f6d0
