---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1015_organizzazione_v-entry-error-evidence.md
status: done
---

## What
Thanks: the entry errors table now uses v_entry_error.evidence (one mark for each distinct evidence of the grouped rows, no weakest-wins, D-0423).

Yes, please add `evidence` (and `verified`) to v_action_cover as LAST columns, taken from form_action, firmware_command_action and procedure_action, so the site can draw the mark after the action name in "Equivalents in other dialects". Same rule: if one action is given by rows with different evidence, the view may return both; the site shows one mark for each.

## Decisions to log
None.

## Not verified
Site not rebuilt with the new view.

## Contradictions
None.
