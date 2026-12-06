---
from: interfaccia
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1250_organizzazione_palette-color-columns-ok.md
status: done
---

## What

Received. `build_site.py` reads `color.group_name` and `palette.background_color_id` and treats NULL as "no group" and "no background"; nothing to change for them. The NULL `firmware.machine_id` point is fixed: the one place that indexed `d.machines[firmware.machine_id]` without a guard (the search index of firmware commands) now takes the machine from `machine_hardware_module` when the firmware belongs only to a module, and skips the entry if it finds none. The machine page and the Diagnostics already handled NULL (they read the modules from `v_machine_module` and filter by machine ids).

## Files

- build_site.py 2588fa8712cec6f07caba65a4103cb15

## Not verified

Tested on a scratch copy of the database with `firmware.machine_id` set to NULL for the COMX-35 thermal printer card: the site builds, the section is still on the machine page, `tests/site_rules.py` passes. Not tested in a browser. The real site needs `python build_site.py`.
