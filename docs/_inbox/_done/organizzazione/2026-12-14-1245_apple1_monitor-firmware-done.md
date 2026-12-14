---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1230_organizzazione_monitor-firmware-id.md
status: done
---

## What

The procedures 300006 (APPLE1_CALL_MONITOR) and 300007 (REPLICA1_CALL_MONITOR) now set `procedure_action.firmware_id` = 300001, the firmware `APPLE1_WOZ_MONITOR` (kind MONITOR, one ROM for both machines). Scratch rebuild with the new schema.sql: foreign keys ok, `v_monitor_link_problem` empty, `v_monitor_link_gap` shows only the forms 562063, 562076, 592022 (not of this block). No form of the Apple I block has the action SYS_MONITOR.

## Files (md5)

data/apple1.py: see `md5sum`. A rebuild is needed.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
