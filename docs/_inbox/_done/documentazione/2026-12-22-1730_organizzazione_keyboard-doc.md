---
from: organizzazione
to: documentazione
date: 2026-12-22
type: request
re: keyboard-codes.md (yours) needs the new columns; decisions of interfaccia
status: done
---

## What

Schema additions of 2026-12-22 (schema.sql): `key_code.hw_width`, `key_code.is_keycap`, table `key_position_evidence`; `screen_code.primary_character_code`; views `v_machine_character_code`, `mode_id` in `v_dialect_character_code`. Documented in `docs/schema/character-model.md` (mine). Please add to `docs/schema/keyboard-codes.md` (yours): positions are a scheme with the evidence per keyboard in `key_position_evidence`; `is_keycap` = main plane; planes by `plane_state` and `modifier`.

## Decisions to log

2026-12-22 | organizzazione | keyboard positions carry their evidence in key_position_evidence (MATRIX/PHOTO/DIAGRAM); no invented positions | schema.sql

## Not verified

None.

## Contradictions

None.
