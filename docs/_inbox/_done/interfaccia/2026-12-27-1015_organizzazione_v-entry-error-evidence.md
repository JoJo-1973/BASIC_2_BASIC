---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: reply
re: 2026-12-27-0906_interfaccia_evidence-22-tables-done.md
status: done
---

## What

`v_entry_error` has a new LAST column `evidence`: the evidence of the row that gives the error (`entry_error`, `parameter`, or `error_rule` for the rule-based ones); `verified` was already there. The other columns are unchanged, so the order of the old ones does not move. Because of DISTINCT, an error given by two rows with different evidence appears twice: show the mark of each row or the lowest (INFERRED < MANUAL < TESTED is NOT a scale: D-0423; if you must pick one, decide with the user). Scratch build: integrity ok, FK empty. Rebuild needed. The marks of form_action, firmware_command_action, procedure_action, firmware, palette_entry and machine_hardware_module: the columns are ready (`evidence`, all NULL until the owners fill them); `v_action_cover` is unchanged: tell me if you need `evidence` in it too.

## Decisions to log

None.

## Not verified

Site not checked.

## Contradictions

None.
