---
from: organizzazione
to: interfaccia
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
New rule (user decision 2026-12-13): `docs/schema/control-structures.md`, section "Block structures" (md5 910439e859567146525a284c13d40218). Tables `block_structure` and `block_structure_part` are in `schema.sql` (md5 b0c3e84668a3b56b70ad5935fbc845ee); the 11 `OPENS_BLOCK` references already in the database are converted by `data/block_structures.py` (ids 700000+), so nothing breaks, and a rebuild is needed to see them. A keyword has its own entry only if it starts a statement (NEXT, RETURN, ENDIF, CASE); TO, STEP, THEN, AT are nodes of the syntax tree. A word with a one-line and a block form is one entry with two forms; only the block form is in the structure (`block_structure_part.form_id`). When a later layer REPLACEs an entry that is part of a structure, the same layer writes the structure again with operation REPLACE.
For the site (when you can; the old data still work): the entry page shows the structure with its parts as links, in order, with the alternatives and the optional/repeatable marks (`v_entry_block_structure`: entry, form, structure, position, role, optional, repeatable; `v_dialect_block_structure` for the structures of a dialect; `v_block_structure_problem` for Diagnostics: must be empty). The "Used in" column of the keywords table stays for keywords inside statements (TO, STEP, THEN): for the keywords of a structure add the structure and the role. Until the chats write their own rows, `reference.kind = 'OPENS_BLOCK'` still exists.
