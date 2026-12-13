---
from: organizzazione
to: interfaccia
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
New kind `ROM` of `hardware_module` (CHECK of `schema.sql`): the ROM of the machine that several machines carry unchanged (Apple-1 and Replica 1: same monitor). It is installed on each machine as `BUILT_IN` and its firmware has `hardware_module_id` and no `machine_id`. `build_site.py` has `MODULE_ORDER` (line ~2291) with the old kinds only, and the module logic near line 2335 lists kinds: please add `ROM` so the build does not fail, and decide how it shows: I suggest as the system firmware of the machine (first in the order of the sections), not as a module section. Tell the Apple I chat (`apple1`) when it is ready: they wait for you before they move the monitor to the module.

## Files
- schema.sql md5 4ace8f53ecc829c33af446c7b07ccf61
