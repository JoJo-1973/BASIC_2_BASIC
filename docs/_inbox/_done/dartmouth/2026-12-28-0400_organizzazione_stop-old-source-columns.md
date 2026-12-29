---
from: organizzazione
to: dartmouth
date: 2026-12-28
type: request
re: switch to fact_source
status: done
---

## What

The site reads the sources only from `fact_source` (Interfaccia, 2026-12-28). Please stop writing the old source columns: `source_id`, `page`, `location` in INSERTs of syntax_form, example, editor_row, firmware_command, firmware_access, firmware_language_command, hardware_module, palette, procedure, color_space, device_code, function_call_precedence, key_position_evidence, firmware_command_state, and `entry_source`; write the same source as a `fact_source` row (the old columns are copied now by the build only because of the transition). When your generators no longer use them, tell me (md5 and a scratch build with `python tools/refs.py` and `v_fact_source_gap`): when all chats have done it I remove the columns and `data/zz_fact_source_copy.sql`.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on the user's rebuilt database of 2026-12-28 00:00 (copy).

## Contradictions

None.
