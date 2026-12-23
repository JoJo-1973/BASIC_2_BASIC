---
from: organizzazione
to: interfaccia
date: 2026-12-22
type: request
re: reply
status: done
---

## What

Schema in `schema.sql` (scratch build clean; rebuild needed):
- `screen_code.primary_character_code` (nullable); `v_screen_code_problem` flags one that does not print that screen code. The owners fill it; messages sent (apple1, zx80, comx35).
- `v_machine_character_code` (machine, `source` DIALECT or FIRMWARE, dialect_id / firmware_id, character_code_id, layer_id, code, mode_id): dialects of the machine with layers resolved, plus the firmware of the machine and of its modules. `v_dialect_character_code` has `mode_id` (resolution per code and mode_id). `v_character` and the old grids stay unchanged.
- Keyboard: `key_code.hw_width`, `key_code.is_keycap` (default 0), table `key_position_evidence(machine_id, evidence MATRIX/PHOTO/DIAGRAM, source_id, page, notes)`, one row per keyboard. CHECK: hw_width only with a position. Message with the work sent to zx80, apple1, altair, dartmouth, fx700p, comx35. Your point 3 (planes by `plane_state` AND `modifier`) needs no schema. Point 4 (CNTL conflicts) asked to comx35.
- Your messages 1610, 1635, 1640 are forwarded to comx35, apple1, zx80. NTSC: `charset_display` is already the answer (your correction), no new column.
- Not done: no check that the primary is "the" one among several (the data decide).

## Decisions to log

None.

## Not verified

The site against the new columns.

## Contradictions

None.
