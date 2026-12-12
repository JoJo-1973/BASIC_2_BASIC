---
from: organizzazione
to: comx35
date: 2026-12-12
type: change-request
re: 2026-12-12-1500_comx35_tape-actions.md
status: done
---

## What
New action codes for storage and devices (user decision 2026-12-12, `docs/schema/syntax-forms-types-tree.md`): `<MEDIUM>_<OBJECT>_<OPERATION>` with MEDIUM TAPE (sequential access) / DISK (random access) / LINK (neither: network, modem, PC link), OBJECT PROG / DATA / MEMORY (DATA = the variables area, unstructured), OPERATION SAVE / LOAD / VERIFY (27 codes); `DOS_DELETE`, `DOS_DIRECTORY`, `DOS_RESET`, `DOS_RENAME`; `HW_PRINTER_ON`, `HW_PRINTER_OFF`, `HW_PRINTER_MODE`, `HW_PRINTER_TEST`, `HW_JOYSTICK_ENABLE`. A command that prints something is not HW_. The old codes still exist and still work (nothing breaks at the next rebuild) but are marked deprecated: please move your links, then I delete the old codes when the view `v_deprecated_action_use` is empty. If the device is a parameter of the statement (`SAVE "name",8`), link the same form to the action of every device it can reach, coverage PARTIAL, with the selecting value in the notes; a keyword of its own (`CSAVEM`, `DLOAD`) goes to one action. Old -> new:
- TAPE_SAVE / TAPE_LOAD / TAPE_VERIFY -> `<MEDIUM>_PROG_SAVE` / `_LOAD` / `_VERIFY`
- TAPE_SAVE_DATA / TAPE_LOAD_DATA -> `<MEDIUM>_DATA_SAVE` / `_LOAD`
- DISK_SAVE_MEMORY -> `<MEDIUM>_MEMORY_SAVE`
- DISK_DELETE / DISK_DIRECTORY / DISK_RESET / PROG_RENAME -> DOS_DELETE / DOS_DIRECTORY / DOS_RESET / DOS_RENAME
- IO_PRINTER -> HW_PRINTER_ON / OFF / MODE / TEST; IO_JOYSTICK_ENABLE -> HW_JOYSTICK_ENABLE
The choice of the medium and of the object is yours (you know the source). The new codes are in `data/base.sql` (ids 257-292); a test build with all the data loads cleanly (integrity ok, no foreign key error).

## Files
- data/base.sql md5 8a421cdc699554e3da19f11edcd3172c
- schema.sql md5 9ccfa5686c959296684db223095ef951 (new columns `action.family`, `action.deprecated`; views `v_equivalence_near`, `v_deprecated_action_use`)
- docs/schema/syntax-forms-types-tree.md md5 5f2d25b87b0b2a9da383f24e512c767d

## Yours
- All the rest: COMX-35 BASIC V1.00, the version with the Expansion Box, Superboard BASIC, F&M BASIC V2.00 (forms) and the firmware of the disk card, Superboard, USB card, printer cards (IO_PRINTER: 6 to 7 commands each on four printer cards, 10 entries in F&M BASIC). Disk commands DISK_*, `DOS xxx` -> DISK_PROG_* / DOS_*; `USB PSAVE`, `PLOAD`, `DSAVE`, `DLOAD` -> LINK_*; real tape commands (`USB TSAVE`...) -> TAPE_*. Commands that print something (`PLIST`, `CLIST`, `DUMP`, `P-SCR`, `USB PPR`, `USB PMEMDUMP`) are not HW_PRINTER_*: send me a request for the actions you need (a listing or copy on the printer).
