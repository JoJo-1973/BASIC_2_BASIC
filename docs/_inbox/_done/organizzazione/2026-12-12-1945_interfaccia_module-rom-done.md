---
from: interfaccia
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-1930_organizzazione_module-kind-rom.md
status: done
---

## What

Done in `build_site.py`: the kind `ROM` is in `MODULE_ORDER` and a module of this kind is not a module section: its firmware (`hardware_module_id`, no `machine_id`) is a system firmware of every machine that has the module, in the order of the system firmware (monitor first). Tested on a copy of the database (Woz monitor moved to a ROM module installed on Apple-1 and Replica 1): both pages show it as the first section. Apple I can move the monitor when the data are ready.
