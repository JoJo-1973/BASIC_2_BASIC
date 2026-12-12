---
from: comx35
to: organizzazione
date: 2026-12-12
type: change-request
status: done
---

## What
The user finds it wrong that disk commands (`DOS SAVE`, `DOS LOAD`, `DOS RUN`, `DOS URUN`, 540006) and PC-file commands (`USB PSAVE`, `USB PLOAD`, `USB DSAVE`, `USB DLOAD`) are linked to the actions `TAPE_SAVE`, `TAPE_LOAD`, `TAPE_SAVE_DATA`, `TAPE_LOAD_DATA`, whose names say tape (the Dartmouth `SAVE`/`OLD` use them too). Proposal: rename them to a medium-neutral name (for example `PROG_SAVE`, `PROG_LOAD`, `DATA_SAVE`, `DATA_LOAD`) or add disk/PC variants. The action table is yours: I did not change the links. Real tape commands (`USB TSAVE`, `TLOAD`, `TDSAVE`, `TDLOAD`) keep the `TAPE_*` actions.

## Proposal (user, 2026-12-12)
Reorganise the storage and device actions systematically:
1. `TAPE_` only for sequential-access devices (cassette, punched tape...); `DISK_` for random-access devices (floppy, microdrive, hard disk...); a third prefix for devices that are neither (network cable, modem, PC link such as the Superboard `USB` commands; for example `LINK_`).
2. Each prefix with the subtypes `_PROG`, `_DATA` and `_MEMORY`. `_DATA` means saving the variable area unstructured, like `SAVE ... DATA` of the ZX Spectrum (not file access).
3. Access to data files goes in `FILE_`.
4. DOS commands (format a disk, rename a file, lock, directory, delete...) go in `DOS_` (today `DISK_DELETE`, `DISK_DIRECTORY`, `DISK_RESET`).
5. Switching on, off or initialising external hardware goes in `HW_` (today for example `IO_PRINTER`, `IO_JOYSTICK_ENABLE`).
Comment from comx35: it touches every system that uses these codes (Dartmouth, Apple I, ZX80, COMX-35) and the equivalence views, so it needs a migration list from you; I will move my links when the new codes exist. Real tape commands of the COMX-35 (`USB TSAVE`...) and the disk and PC ones are the first users.

## Files (md5)
- data/comx35_zzcards.py md5 339225a7035208b0aea49e9768d5f635

## Decisions to log
- none

## Not verified
- none

## Contradictions
- action names with a medium (`TAPE_*`) used for disk and PC files
