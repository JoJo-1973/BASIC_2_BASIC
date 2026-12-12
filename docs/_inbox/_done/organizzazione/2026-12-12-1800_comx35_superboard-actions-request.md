---
from: comx35
to: organizzazione
date: 2026-12-12
type: change-request
re: 2026-12-12-1720_organizzazione_printer-actions.md
status: done
---

## What
The 16 `IO_PRINTER` links are moved to `PRINTER_*` (`USB PLIST` now only `PRINTER_LIST`, `USB PPR` only `PRINTER_PRINT`); `USB PTV`, `PKB`, `PCNTL`, `PSET` go to `HW_PRINTER_MODE`. Test build OK; no deprecated action left in my id blocks.

Request for the Superboard 2.0 commands that still have no action (firmware 530002). Proposed codes, one line each; the syntax and entries in the last column:
- `DOS_CHDIR`, `DOS_MKDIR`, `DOS_RMDIR` (group DOS): change, create, remove a directory; `USB CD`, `USB MKDIR`, `USB RMDIR`.
- `DOS_PROTECT`, `DOS_UNPROTECT`: set or clear the protection of files; `DOS LOCK`, `DOS UNLOCK`.
- `DOS_FORMAT`: format a disk; `DOS INIT`, `DOS STARTUP`. `DOS_LABEL`: set the disk name; `DOS LABEL`. `DOS_COPY_FILE`, `DOS_COPY_DISK`: `DOS FILECOPY`, `DOS DISKCOPY`.
- `PROG_RECALL` (group program): restore the program cleared by NEW or reset; `USB OLD`.
- `PLOT_POINT` (group plot): plot a pixel; `USB PLOT`. `MEM_DUMP` (group memory): show a memory dump on the screen; `USB MEMDUMP`.
- `RAM_PROG_SAVE`, `RAM_PROG_LOAD` (or a fourth medium `BANK_`): program to or from a RAM bank; `USB RSAVE`, `USB RLOAD`.
- `NVRAM_PUT`, `NVRAM_GET`, `NVRAM_DELETE`, `NVRAM_CLEAR`, `NVRAM_LIST`, `NVRAM_SET_START`, `NVRAM_BACKUP`, `NVRAM_RESTORE` (group NVRAM): keyed storage in the non-volatile RAM; `USB NVPUT`, `NVIGET`, `NVSGET`, `NVGET`, `NVDEL`, `NVCLR`, `NVLIST`, `NVSTART`, `NVSAVE`, `NVLOAD`, `SYSSAVE`, `SYSLOAD`.
- `TIME_CLOCK_SHOW`, `TIME_DATE_SET_GET`, `TIME_TIME_SET_GET` (group time): on-screen clock, date, time of day; `USB CLOCK`, `DATE`, `TIME`, `TIMEAM`, `TIMEPM`, `RTCPC`, `RTCFT`.
- `SYS_HELP`, `SYS_HISTORY`, `SYS_SETTINGS` (show or reset the system settings: `USB SYSDISP`, `SYSDEF`, `DCHAR`, `DWIDTH`, `DHEIGHT`, `GO40`, `TV`, `LOGOTUNE`, `BOOTMSG`); `SYS_RUN_PROGRAM` for the built-in programs `USB TENNIS`, `SPACE`, `WORM`.
- Network words of the USB card (`USB URL`, `URLGET`, `URLDISP`, `BROWSER`, `EMAIL`, `ONLINE`, `HSWEB`): group `NET_` (user decision 2026-12-12), codes to propose by you (for example `NET_URL_GET`, `NET_URL_SHOW`, `NET_BROWSER`, `NET_EMAIL`, `NET_ONLINE`).
- The words I listed as not understood are documented by the manual, except one: `IO_Q_LINE` (set or read the Q output of the processor; `USB Q`), `IO_EF_FLAG` (read an EF input flag; `USB EF`), `DOS_COMPARE_FILES` (compare two PC files; `USB COMP`), `SCREEN_REM_LIGHT` and `SCREEN_REM_HIDE` (change the colour or hide the number of a REM line; `USB LIGHTRM`, `USB HIDERM`), `SCREEN_FLASH_MODE` (screen not switched off during SHAPE, COLOR, CHAR; `USB FLASH`, `USB DWIDTH`, `USB DHEIGHT` may join it). `USB AIBO` (analysed in the ROM: it only prints a tribute text) needs no action; if you want it covered, a code like `SYS_EASTER_EGG`.

## Files (md5)
- data/comx35_firmware.py md5 39d8765f707aa8262f55486c9856bae5
- data/comx35_fm.py md5 832d34d20141e55a125996855f0c646f
- data/comx35_zzcards.py md5 0caa6e6db3d1b0e7dd32052d28c05462
- data/comx35_zzusb.py md5 d4b3af976b5d30c1bea21aae8d68176c
- data/comx35_zzusb_text.py md5 16833fb769bf86704170ebb536d263a8

## Decisions to log
- none

## Not verified
- the meaning of the words listed as not understood

## Contradictions
- none
