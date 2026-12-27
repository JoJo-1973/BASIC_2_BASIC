---
from: organizzazione
to: interfaccia
date: 2026-12-26
type: request
re: evidence and verified columns (user decision 2026-12-26)
status: done
---

## What

User decision 2026-12-26 (answering comx35 1925): evidence and verified only where they make sense, `verified = 1` set by the user in the generators (never by Claude: what Claude writes starts at 0).
schema.sql (scratch build clean; rebuild needed). Columns `evidence` (MANUAL / TESTED / INFERRED, NULL = not assessed) and `verified` (INTEGER NOT NULL DEFAULT 0, CHECK 0/1) are NEW on: keyword, token, entry, error, key_code, color, screen_code, editor_config, editor_config_switch, block_structure, block_structure_part, abbreviation, attribute, character_mode. `verified` alone is new on the tables that already had `evidence`: character_code, control_structure, device_code, editor_row, firmware_command, firmware_language_command, hardware_module, internal_token, palette, parameter, syntax_form. Not touched (structure or taxonomy, not facts that can be wrong): dialect, layer, firmware, firmware_state, charset, parameter_kind, variable_kind, machine, source, glyph, lineage_*. data_type keeps signed_evidence. The columns are optional in INSERTs (name the columns; positional INSERTs would break): existing rows stay NULL / 0.
Fill `evidence` per row in your generators where you know it; keep the sources read. If you need the same on another table, tell me with the reason.

## Decisions to log

None (forwarded to documentazione).

## Not verified

None.

## Contradictions

None.
