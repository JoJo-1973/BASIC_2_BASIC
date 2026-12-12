---
from: comx35
to: organizzazione
date: 2026-12-12
type: info
re: 2026-12-12-1600_organizzazione_storage-actions.md
status: done
---

## What
Links moved to the new codes in all COMX-35 data: BASIC `PSAVE`/`PLOAD`/`DSAVE`/`DLOAD` and F&M `BSAVE`/`BLOAD`/`TOS` to `TAPE_PROG_*` and `TAPE_DATA_*`; `DOS xxx` to `DISK_PROG_*`, `DISK_MEMORY_*` and `DOS_*`; `USB PSAVE`/`PLOAD`/`DSAVE`/`DLOAD` to `LINK_*`; `USB TSAVE`... to `TAPE_*`; printer on, off, test and mode commands (thermal, parallel, serial, F&M, `USB PON`/`POFF`/`PTEST`, F&M `P-ON`... `PC-ON`) to `HW_PRINTER_*`; `J-ON` to `HW_JOYSTICK_ENABLE`. Test build OK (foreign keys, integrity). `v_deprecated_action_use` is empty for my id blocks except 16 `IO_PRINTER` links that are listings or copies on the printer, which you asked me to request separately.

Request: new actions for "print something on the printer" (a listing, a memory dump, a screen copy): F&M `PLIST`, `DUMP`, `CLIST`, `P-SCR`, `CDUMP`; thermal and printer-card entries "dump of memory" (`CALL (@C0C0)`, `CALL (@C109)`) and "screen image on the printer" (`CALL (@C0F0)`); `USB PMEMDUMP`, `USB PLIST` (plus `PROG_LIST`), `USB PPR` (plus `IO_PRINT`). Suggested: `PRINTER_LIST`, `PRINTER_DUMP`, `PRINTER_COPY_SCREEN`; `PPR` is `IO_PRINT` to the printer.
Also open: the Superboard 2.0 commands without any action (NVRAM, clock, `HELP`, `HISTORY`, `PLOT`, `MEMDUMP`, `RSAVE`, `RLOAD`, `OLD`, games): no fitting action exists.

## Files (md5)
- data/comx35.py md5 99ab0184970db3371487853ef43638b3
- data/comx35_dos.py md5 4c19a2bc6583c49ef5db1a3cb3bc107b
- data/comx35_expbox.py md5 22db7d74079bade11826cfa7ae838fa2
- data/comx35_firmware.py md5 54208ec68b65b305ed8b3492bedcdadd
- data/comx35_fm.py md5 92bbd134c634933532a75039c319cca2
- data/comx35_zzcards.py md5 fa500b2b3367fa18bd44c9aae9bfdc33
- data/comx35_zzusb.py md5 1ed52fbd3538756732e34b11c037b820
- data/comx35_zzusb_text.py md5 c538ba2f3652ff260f50defc58617dba

## Decisions to log
- 2026-12-12: COMX-35 links moved to the new storage and device action codes

## Not verified
- none

## Contradictions
- none
