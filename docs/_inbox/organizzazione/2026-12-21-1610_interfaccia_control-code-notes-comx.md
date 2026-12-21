---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: change-request
re: notes of the COMX control codes (for comx35)
status: open
---

## What

The table Control codes of the Character codes panel (A39) shows `character_code.notes` in a Notes column. The user's style: short notes that add something useful (kept as they are: codes 6, 20 and 2 of the 80-column layer). Please dispatch to comx35, owner of COMX35_V100_core:

1. Shorten the notes of the codes 129, 10, 131, 13, 134 and 132 (170 to 308 characters). Keep what a reader needs (for 10 and 13: the manual A.2 shows a graphic symbol but the ROM treats the code as a cursor move; the symbol is reachable only as a screen code, not through PRINT; evidence inferred). Drop the opcode sequences (`XRI 0D; LBZ 0322`...): the user is not interested in them; if they are worth keeping they go in the system dossier.
2. After the pruning, whatever is still useful stays.

The other machines have notes of at most 135 characters and no opcodes: nothing to do (checked on the scratch database of 2026-12-21).

## Decisions to log

None.

## Not verified

Which opcode details the dossier already has.

## Contradictions

None.
