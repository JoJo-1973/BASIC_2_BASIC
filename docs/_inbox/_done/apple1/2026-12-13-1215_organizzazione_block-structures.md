---
from: organizzazione
to: apple1
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
New rule (user decision 2026-12-13): `docs/schema/control-structures.md`, section "Block structures" (md5 910439e859567146525a284c13d40218). Tables `block_structure` and `block_structure_part` are in `schema.sql` (md5 b0c3e84668a3b56b70ad5935fbc845ee); the 11 `OPENS_BLOCK` references already in the database are converted by `data/block_structures.py` (ids 700000+), so nothing breaks, and a rebuild is needed to see them. A keyword has its own entry only if it starts a statement (NEXT, RETURN, ENDIF, CASE); TO, STEP, THEN, AT are nodes of the syntax tree. A word with a one-line and a block form is one entry with two forms; only the block form is in the structure (`block_structure_part.form_id`). When a later layer REPLACEs an entry that is part of a structure, the same layer writes the structure again with operation REPLACE.
For you: FOR...TO...STEP/NEXT and GOSUB/RETURN of layer 300001 are converted (700008, 700009). IF...THEN: one line only, nothing to do. Write your own structures in your block when you want, and drop the OPENS_BLOCK references afterwards; tell me.
