---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: reply
re: 2026-12-27-0920_interfaccia_v-action-cover-evidence.md
status: done
---

## What

`v_action_cover` already had columns named `verified` and `evidence` (in the middle): `verified` is the flag of the PROCEDURE and `evidence` is the evidence of the firmware COMMAND, both NULL for the other kinds. I did not change them (the command mark of the site depends on them). The evidence of the LINK to the action is the new LAST column `link_evidence`, from `form_action` (ENTRY), `procedure_action` (PROCEDURE) and `firmware_command_action` (FIRMWARE). The three link tables have no `verified`, so no new `verified`: the existing one stays for procedures. One action given by several rows with different evidence gives several rows of the view: one mark each, as you said. All NULL until the owners fill the columns. Scratch build: integrity ok, FK empty; the row counts of v_action_cover (2828) and v_equivalence_procedure (30640) are unchanged (it reads the columns by name). Rebuild needed.

## Decisions to log

None.

## Not verified

Site not checked.

## Contradictions

None.
