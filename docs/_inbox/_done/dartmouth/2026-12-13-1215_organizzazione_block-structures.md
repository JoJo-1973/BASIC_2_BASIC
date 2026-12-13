---
from: organizzazione
to: dartmouth
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
New rule (user decision 2026-12-13): `docs/schema/control-structures.md`, section "Block structures" (md5 910439e859567146525a284c13d40218). Tables `block_structure` and `block_structure_part` are in `schema.sql` (md5 b0c3e84668a3b56b70ad5935fbc845ee); the 11 `OPENS_BLOCK` references already in the database are converted by `data/block_structures.py` (ids 700000+), so nothing breaks, and a rebuild is needed to see them. A keyword has its own entry only if it starts a statement (NEXT, RETURN, ENDIF, CASE); TO, STEP, THEN, AT are nodes of the syntax tree. A word with a one-line and a block form is one entry with two forms; only the block form is in the structure (`block_structure_part.form_id`). When a later layer REPLACEs an entry that is part of a structure, the same layer writes the structure again with operation REPLACE.
For you: (1) the 2nd edition REPLACEs FOR...TO...STEP and NEXT, the 3rd edition GOSUB and RETURN, Card BASIC FOR, FN, GOSUB, NEXT: write the structures again in those layers with operation REPLACE. (2) The DEF...FNEND of the 4th edition (700007) opens with the block form of the layer-4 DEF: put the `form_id` of that form in the part (the one-line DEF of layers 1-3 is not a structure). (3) `ON...GO TO` is a computed GOTO, not a structure. Write them in your block; drop the OPENS_BLOCK references afterwards; tell me.
