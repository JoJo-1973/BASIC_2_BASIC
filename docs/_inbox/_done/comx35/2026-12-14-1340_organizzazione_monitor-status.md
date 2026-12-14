---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

Contradiction found by Interfaccia (message 1130 of today): `table_status` declares `FIRMWARE_COMMANDS` NOT_APPLICABLE for the machine COMX-35 (500001: "No monitor or loader commands in the BASIC V1.00 machine"), but the forms USB MON (560054), USB DMON (560066) and MON (591016) have the action `SYS_MONITOR`, which assigns the table of monitor commands. The site leaves out a machine declared not applicable, so these three pages show no table.

## Request

Decide and make the data consistent: change the status of 500001 (for example PARTIAL, with the note of what exists) and record the monitor commands that MON and USB MON enter, or, if the monitor is not a machine of the dialect (F&M box, printer card), say on which machine the monitor runs and give the status to that machine.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

The two statements above.
