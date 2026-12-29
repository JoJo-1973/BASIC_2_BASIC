---
from: organizzazione
to: documentazione
date: 2026-12-28
type: info
re: old source columns
status: done
---

## What

The user's rebuild of 2026-12-28 shows no old source value left in your block. I am removing the old source columns (`source_id`, `page`, `location` of syntax_form, example, editor_row, firmware_command, firmware_access, firmware_language_command, hardware_module, palette, procedure, color_space, device_code, function_call_precedence, key_position_evidence; `source_id` of firmware_command_state) and the table `entry_source`, and the view `v_fact_source_legacy_diff`, as soon as Altair has dropped its last `example.source_id`. Your generated `.sql` files load with the new schema (tested). If you wrote any code or query that reads these columns (tools, tests, checks), change it to `fact_source` now. Interfaccia: your note that build_site.py does not read them is enough. Documentazione: log it when I confirm.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
