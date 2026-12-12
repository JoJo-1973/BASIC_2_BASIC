---
owner: chat "Organizzazione del database"
scope: actions of storage and devices (TAPE_/DISK_/LINK_ x PROG/DATA/MEMORY x SAVE/LOAD/VERIFY, DOS_, HW_, PRINTER_, FILE_), action families, near equivalence, deprecated actions; split from syntax-forms-types-tree.md on 2026-12-12
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Storage and device actions

- **Storage and devices** (decision, 2026-12-12; group `STORAGE`, "Storage and devices"): the saving, loading and verifying of a program, of the variables area (unstructured, like ZX Spectrum `SAVE ... DATA`) or of a memory range, on a device, has one action for each combination: `<MEDIUM>_<OBJECT>_<OPERATION>` with MEDIUM `TAPE` (sequential access: cassette, punched tape), `DISK` (random access: floppy, microdrive, hard disk, RAM disk or RAM bank: decision 2026-12-12, Superboard `USB RSAVE` / `RLOAD` are `DISK_PROG_SAVE` / `DISK_PROG_LOAD`) or `LINK` (neither: network, modem, PC link such as the Superboard `USB` commands), OBJECT `PROG`, `DATA` or `MEMORY`, OPERATION `SAVE`, `LOAD` or `VERIFY` (27 actions, ids 257-283). Access to the data of a file is `FILE_*`; the commands of the disk system and of file systems are `DOS_*` (delete, directory, reset, rename, change/make/remove directory, protect, unprotect, format, label, copy file or disk, compare files); keyed storage in non-volatile RAM is `NVRAM_*` and the network words of a card are `NET_*`; the Superboard 2.0 requests (ids 297-351) also added single actions for the clock, the settings, `PLOT_POINT`, `MEM_DUMP`, `PROG_RECALL`, the Q and EF lines; switching on, off, setting or testing external hardware is `HW_*` (`HW_PRINTER_ON`, `HW_PRINTER_OFF`, `HW_PRINTER_MODE`, `HW_PRINTER_TEST`, `HW_JOYSTICK_ENABLE`); a command that prints something is not `HW_*` but `PRINTER_PRINT` (LPRINT, PRINT# to the printer), `PRINTER_LIST` (LLIST, LIST#), `PRINTER_DUMP` (memory dump) or `PRINTER_COPY_SCREEN` (COPY, hardcopy), ids 293-296. A dialect that gives the device as a parameter of SAVE/LOAD (`SAVE "name",8`, `"D:"`) links the same form to the actions of every device it can reach, with the value that selects each in the notes of the link and coverage `PARTIAL`; a dialect with keywords of their own (`CSAVEM`, `DLOAD`) links the keyword to one action.

- **Families and near equivalence**: `action.family` (`PROG_SAVE`, `DATA_LOAD`, `MEMORY_VERIFY`...) groups the three media of one operation. `v_equivalence` stays exact (same action); `v_equivalence_near` pairs forms whose actions have the same family and different media (SAVE on tape of one dialect, on disk of another), so a translator can propose them with the warning that the device changes.

- **Deprecated actions**: `action.deprecated` (text: what to use) marks an action being replaced; the view `v_deprecated_action_use` lists the forms, firmware commands and procedures that still use it, and the row is deleted when nothing does. The migration of 2026-12-12 is complete: the old codes `TAPE_SAVE`, `TAPE_LOAD`, `TAPE_VERIFY`, `TAPE_SAVE_DATA`, `TAPE_LOAD_DATA`, `DISK_SAVE_MEMORY`, `DISK_DELETE`, `DISK_RESET`, `PROG_RENAME`, `IO_PRINTER` and `IO_JOYSTICK_ENABLE` are deleted, and `DISK_DIRECTORY` (id 7, used by `test_data.sql`) became `DOS_DIRECTORY`. Same links, same counts before and after (701 form links, 286 firmware command links, 7 procedure links).

## See also

- `docs/schema/syntax-forms-types-tree.md` (actions and the translator), `docs/schema/firmware.md` (firmware commands that carry these actions).
