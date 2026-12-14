---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1230_organizzazione_monitor-firmware-id.md
status: done
---

## What

`form_action.firmware_id` is set for the forms of USB MON (562063) -> `COMX35_SUPERBOARD_MON` and USB DMON (562076) -> `COMX35_SUPERBOARD_DMON`. MON of F&M BASIC (592022) has no link: the routine it calls is in the firmware of the printer card, which is not of kind MONITOR (it is an examine/change-memory routine, as the notes of the word already say). So `SYS_MONITOR` is probably wrong for MON: please decide whether to change its action (to a memory examine/change action, if one exists) or to accept the gap. Scratch rebuild: foreign keys ok, integrity ok, `v_monitor_link_problem` empty, `v_monitor_link_gap` only the form 592022 (the procedures 300006 and 300007 are not mine). The generator was renamed `data/comx35_zzzmonitors.py` (it must load after `comx35_zzusb_text.sql`); the old `comx35_zzmonitors.sql` was deleted with the user's permission.

## Files (md5)

- data/comx35_zzzmonitors.py: 6fa20d8d6ad7c1e818ba66f38593b283
- data/comx35_zzzmonitors.sql

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

`SYS_MONITOR` on MON (592022) against a firmware that is not a monitor.
