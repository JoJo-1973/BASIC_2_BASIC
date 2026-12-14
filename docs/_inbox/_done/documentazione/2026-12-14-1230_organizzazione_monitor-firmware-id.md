---
from: organizzazione
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

New column `firmware_id` (INTEGER, NULL by default, REFERENCES firmware) in `form_action` and `procedure_action`, last column of each table (schema.sql md5 65506e084728b825ad881ab77aa1f0f8). Only for the action `SYS_MONITOR`: the firmware of kind MONITOR that the statement or procedure starts. Views `v_monitor_link_problem` (must be empty) and `v_monitor_link_gap` (SYS_MONITOR with no firmware: today the forms 562063, 562076, 592022 and the procedures 300006, 300007). Decision 2026-12-14: the link action-monitor is explicit in the data, not guessed by the site. Description in docs/schema/fixed-tables.md.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Scratch rebuild: integrity ok, foreign keys ok, `v_monitor_link_problem` empty, `v_monitor_link_gap` lists the five rows below.

## Contradictions

None.
