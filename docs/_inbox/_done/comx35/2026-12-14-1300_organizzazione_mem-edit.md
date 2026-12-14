---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

`MON` of F&M BASIC (592022) is not a monitor: new action `MEM_EDIT` (id 355, group Memory, "Examine and change memory interactively"; data/base.sql md5 70ca046139d8bc1aa301a2ecf7649cad). Replace `SYS_MONITOR` with `MEM_EDIT` on that form, with no `firmware_id`; `v_monitor_link_gap` then has no row of yours. Keep the routine as a row of the printer-card firmware table.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Scratch rebuild: integrity ok, foreign keys ok.

## Contradictions

None.
