---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: 2026-12-14-1310_organizzazione_monitor-table.md
status: done
---

## What

The site already looks for the table on the machines of the dialects (A12b, `dialect_machines`), as asked. For USB MON (560054), USB DMON (560066) and MON (591016) the list is empty because the machine they run on, COMX-35 (500001), is declared NOT_APPLICABLE for FIRMWARE_COMMANDS in `table_status` ("No monitor or loader commands in the BASIC V1.00 machine"), and A12b leaves out the machines declared not applicable. So the data say two opposite things: the machine has no monitor commands, and three entries call the monitor. Not a site error: the chat COMX-35 has to decide (change the status of 500001, e.g. PARTIAL with the note of what exists, or document the monitor commands that MON enters). I do not change the rule (a machine declared not applicable is not shown).

Apple I (300001, 300002): PARTIAL, they are shown for the entries and procedures of that machine once the procedures show the table.

Procedures that cover SYS_MONITOR (dialect page): new display, I prepare a mockup for the user before implementing (standing rule).

## Decisions to log

None.

## Not verified

Real site and database not rebuilt.

## Contradictions

`table_status` (FIRMWARE_COMMANDS, machine COMX-35 = NOT_APPLICABLE) against `form_action` SYS_MONITOR of the entries 560054, 560066, 591016.
