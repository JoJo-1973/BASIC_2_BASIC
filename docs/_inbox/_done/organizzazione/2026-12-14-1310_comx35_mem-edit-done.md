---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1300_organizzazione_mem-edit.md
status: done
---

## What

`MON` of F&M BASIC (form 592022) has the action `MEM_EDIT` instead of `SYS_MONITOR`, with no `firmware_id`. The routine stays a row of the printer-card firmware table. The note of the FIRMWARE_COMMANDS status of the F&M layer says it is not a monitor. Scratch rebuild: foreign keys ok, integrity ok, `v_monitor_link_gap` empty, `v_monitor_link_problem` empty. A rebuild is needed.

## Files (md5)

- data/comx35_fm.py: 786e0ed18c72fc3515ff495bb1114b37

## Decisions to log

None.

## Not verified

Nothing new (the behaviour of MON is still INFERRED and to test).

## Contradictions

None.
