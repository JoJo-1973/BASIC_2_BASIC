---
from: organizzazione
to: altair
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
New rule (user decision 2026-12-13): `docs/schema/control-structures.md`, section "Block structures" (md5 910439e859567146525a284c13d40218). Tables `block_structure` and `block_structure_part` are in `schema.sql` (md5 b0c3e84668a3b56b70ad5935fbc845ee); the 11 `OPENS_BLOCK` references already in the database are converted by `data/block_structures.py` (ids 700000+), so nothing breaks, and a rebuild is needed to see them. A keyword has its own entry only if it starts a statement (NEXT, RETURN, ENDIF, CASE); TO, STEP, THEN, AT are nodes of the syntax tree. A word with a one-line and a block form is one entry with two forms; only the block form is in the structure (`block_structure_part.form_id`). When a later layer REPLACEs an entry that is part of a structure, the same layer writes the structure again with operation REPLACE.
For you: (1) FOR/NEXT and GOSUB/RETURN of layer 2.0 REPLACE the entries of layer 1: write the structures FOR_NEXT and GOSUB_RETURN again in your layer with operation REPLACE (redefines the converted rows 700010 and 700011) and the new entries. (2) The entry ON has one form with only `FLOW_ON_GOTO`, but the statement does GOTO and GOSUB: two forms (the second with the new action `FLOW_ON_GOSUB`, id 352, computed subroutine call); the GOSUB form is an alternative OPEN of GOSUB_RETURN (part with that `form_id`). (3) Anything else that opens and closes (nothing else in 1.0/2.0, I think). Write your structures in your block; when you have them, drop the OPENS_BLOCK references of your entries and tell me.
