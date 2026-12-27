---
from: organizzazione
to: documentazione
date: 2026-12-26
type: info
re: evidence and verified columns on the fact tables
status: done
---

## What

schema.sql: `evidence` + `verified` added to keyword, token, entry, error, key_code, color, screen_code, editor_config, editor_config_switch, block_structure, block_structure_part, abbreviation, attribute, character_mode; `verified` added to character_code, control_structure, device_code, editor_row, firmware_command, firmware_language_command, hardware_module, internal_token, palette, parameter, syntax_form (all with `evidence` already). Please update docs/rules/project-rules.md (Evidence paragraph: `verified` exists also on these tables; only the user sets 1; default 0) and the schema docs.

## Decisions to log

- 2026-12-26 | user | evidence and verified only on the tables that hold facts that can be wrong, not on structural or taxonomy tables (dialect, layer, firmware, charset, machine, source, lineage...); `verified = 1` is set by the user in the generators; Claude writes 0 | schema.sql

## Not verified

None.

## Contradictions

None.
