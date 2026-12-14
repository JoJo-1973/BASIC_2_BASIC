---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

New column `firmware_id` (INTEGER, NULL by default, REFERENCES firmware) in `form_action` and `procedure_action`, last column of each table (schema.sql md5 65506e084728b825ad881ab77aa1f0f8). Only for the action `SYS_MONITOR`: the firmware of kind MONITOR that the statement or procedure starts. Views `v_monitor_link_problem` (must be empty) and `v_monitor_link_gap` (SYS_MONITOR with no firmware: today the forms 562063, 562076, 592022 and the procedures 300006, 300007). Set it on the forms USB MON (560054) -> COMX35_SUPERBOARD_MON, USB DMON (560066) -> COMX35_SUPERBOARD_DMON and MON (591016) -> the firmware of the printer card routine that it calls, but only if that firmware has kind MONITOR; otherwise leave MON without the column and say in the notes that it is the examine/change routine, and tell me: then `SYS_MONITOR` is wrong for it.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Scratch rebuild: integrity ok, foreign keys ok, `v_monitor_link_problem` empty, `v_monitor_link_gap` lists the five rows below.

## Contradictions

None.
