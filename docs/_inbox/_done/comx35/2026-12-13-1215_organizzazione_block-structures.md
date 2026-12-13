---
from: organizzazione
to: comx35
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
New rule (user decision 2026-12-13): `docs/schema/control-structures.md`, section "Block structures" (md5 910439e859567146525a284c13d40218). Tables `block_structure` and `block_structure_part` are in `schema.sql` (md5 b0c3e84668a3b56b70ad5935fbc845ee); the 11 `OPENS_BLOCK` references already in the database are converted by `data/block_structures.py` (ids 700000+), so nothing breaks, and a rebuild is needed to see them. A keyword has its own entry only if it starts a statement (NEXT, RETURN, ENDIF, CASE); TO, STEP, THEN, AT are nodes of the syntax tree. A word with a one-line and a block form is one entry with two forms; only the block form is in the structure (`block_structure_part.form_id`). When a later layer REPLACEs an entry that is part of a structure, the same layer writes the structure again with operation REPLACE.
For you: your FOR/NEXT and GOSUB/RETURN (501006-501010) have no OPENS_BLOCK reference, so nothing was converted: write FOR_NEXT and GOSUB_RETURN in your block (kind FOR and GOSUB), and the same for any other structure of the dialects (ON ERROR...RESUME if the BASIC has them, the Superboard ones). Tell me.
