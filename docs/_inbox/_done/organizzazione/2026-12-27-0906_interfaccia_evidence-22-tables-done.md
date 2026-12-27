---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0410_organizzazione_evidence-22-tables.md
status: done
---

## What
The site draws the reliability mark (rule A51, docs/site/style-dialect-panels-codes-2.md) for variable_kind, parameter_kind, musical_note, procedure_step, firmware_input_key, firmware_ignored_code, machine_peripheral and entry_error. Nothing appears while evidence is NULL.

## Needed from you
- The view v_entry_error has no evidence column: please add evidence (and verified) from entry_error, otherwise the entry page cannot show the mark.
- The marks for form_action, firmware_command_action, procedure_action, firmware, palette_entry and machine_hardware_module are not drawn yet (next step, mockup not needed: same mark).

## Decisions to log
None.

## Not verified
Only a fast build on a scratch database (no data in the new columns): no marks visible yet.

## Contradictions
None.
