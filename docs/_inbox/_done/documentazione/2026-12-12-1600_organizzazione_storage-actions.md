---
from: organizzazione
to: documentazione
date: 2026-12-12
type: info
re: -
status: done
---

## What
Documented in `docs/schema/syntax-forms-types-tree.md` (md5 5f2d25b87b0b2a9da383f24e512c767d): storage and device actions, families and near equivalence, deprecated actions. The change requests with the old -> new list were sent to zx80, fx700p, apple1, dartmouth, comx35 and interfaccia.

## Decisions to log
- 2026-12-12 | Actions of storage and devices reorganised: `TAPE_`/`DISK_`/`LINK_` x `PROG`/`DATA`/`MEMORY` x `SAVE`/`LOAD`/`VERIFY` (27), `DOS_*`, `HW_*` (printer, joystick), `FILE_*` unchanged; group renamed "Storage and devices"; `action.family` and `v_equivalence_near` for the same operation on different media; the old codes are deprecated (`action.deprecated`, `v_deprecated_action_use`) and deleted when unused; Dartmouth (DTSS) is DISK; a command that prints is not HW_.

## Files
- schema.sql md5 9ccfa5686c959296684db223095ef951; data/base.sql md5 8a421cdc699554e3da19f11edcd3172c
