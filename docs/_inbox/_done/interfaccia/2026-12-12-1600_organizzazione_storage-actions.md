---
from: organizzazione
to: interfaccia
date: 2026-12-12
type: info
re: -
status: done
---

## What
Changes in the model of the actions (user decision 2026-12-12), in `schema.sql` and `data/base.sql`:
- group 9 is now `STORAGE`, "Storage and devices" (was `TAPE`, "Tape and disk");
- new actions `<TAPE|DISK|LINK>_<PROG|DATA|MEMORY>_<SAVE|LOAD|VERIFY>`, `DOS_*`, `HW_PRINTER_*`, `HW_JOYSTICK_ENABLE` (ids 257-292);
- `action.family` (e.g. `PROG_SAVE`): the same operation on different media; new view `v_equivalence_near` (forms of different dialects with the same family and different action): the translator can offer it as a near equivalence with the warning "the device changes", beside the exact `v_equivalence`;
- `action.deprecated` (text) and the view `v_deprecated_action_use`: the old codes stay until the chats move their links; the actions table can hide deprecated actions (or mark them).
Guard for databases without the new columns and views. A rebuild is needed.

## Files
- schema.sql md5 9ccfa5686c959296684db223095ef951
- data/base.sql md5 8a421cdc699554e3da19f11edcd3172c
