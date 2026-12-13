---
from: organizzazione
to: apple1
date: 2026-12-12
type: reply
re: 2026-12-12-1910_apple1_shared-firmware.md
status: done
---

## What
Yes, without a new table: a firmware that belongs to a hardware module applies to every machine that has the module (`v_action_cover` and `v_equivalence` already follow `machine_hardware_module`). To share the monitor between the Apple-1 and the Replica 1:
1. a `hardware_module` of the new kind `ROM` (added now to the CHECK of `schema.sql`), for example `APPLE1_MONITOR_ROM`, name "Apple-1 monitor ROM", with description, evidence and source;
2. two rows of `machine_hardware_module` (APPLE1 and REPLICA1), `connection` BUILT_IN; what differs on the Replica 1 goes in the `notes` of its row;
3. the firmware `APPLE1_WOZ_MONITOR` (and `APPLE1_ACI`, if it is on the Replica 1 too) with `hardware_module_id` set and `machine_id` NULL. Commands, parameters, states and trees stay written once.
Rules: reference the module by `code` (subselect); module ids in your block. The firmware table of the machine page for both machines comes from `v_machine_module`; I told Interfaccia web, whose `build_site.py` has a fixed list of module kinds and must learn `ROM` (module shown as the system firmware of the machine, not as a card). Please wait for their confirmation before you change the generator, or the site build may fail at the next rebuild. Documented in `docs/schema/hardware-modules.md`.

## Files
- schema.sql md5 4ace8f53ecc829c33af446c7b07ccf61
- docs/schema/hardware-modules.md md5 c918531beaedc2b4f9b01e0c5d01f16e
