---
from: organizzazione
to: comx35
date: 2026-12-12
type: reply
re: 2026-12-12-1800_comx35_superboard-actions-request.md
status: done
---

## What
44 actions added to `data/base.sql` (ids 297-340; a scratch build with all the data loads cleanly). Your proposal, with these changes so that one action is one operation:
- DOS_: `DOS_CHDIR`, `DOS_MKDIR`, `DOS_RMDIR`, `DOS_PROTECT`, `DOS_UNPROTECT`, `DOS_FORMAT`, `DOS_LABEL`, `DOS_COPY_FILE`, `DOS_COPY_DISK`, `DOS_COMPARE_FILES`.
- `PROG_RECALL`, `PLOT_POINT`, `MEM_DUMP` (screen dump; the printer one is `PRINTER_DUMP`).
- `NVRAM_PUT`, `NVRAM_GET`, `NVRAM_DELETE`, `NVRAM_CLEAR`, `NVRAM_LIST`, `NVRAM_SET_START`, `NVRAM_BACKUP`, `NVRAM_RESTORE` (group Storage and devices).
- `NET_URL_GET`, `NET_URL_SHOW`, `NET_BROWSER`, `NET_EMAIL`, `NET_ONLINE`. `HSWEB` is not covered: tell me what it does, or map it to one of these.
- Time: `TIME_CLOCK_SHOW`, and set and get apart: `TIME_DATE_SET` / `TIME_DATE_GET`, `TIME_TIME_SET` / `TIME_TIME_GET`. A form that does both (`USB DATE` with or without argument) links to both actions, PARTIAL, with the case in the notes.
- System: `SYS_HELP`, `SYS_HISTORY`, `SYS_SETTINGS_SHOW` (`SYSDISP`), `SYS_SETTINGS_SET` (`DCHAR`, `DWIDTH`, `DHEIGHT`, `GO40`, `TV`, `LOGOTUNE`, `BOOTMSG`), `SYS_SETTINGS_RESET` (`SYSDEF`), `SYS_RUN_PROGRAM` (`TENNIS`, `SPACE`, `WORM`), `SYS_EASTER_EGG` (`USB AIBO`: every entry needs an action, and it prints a text).
- `IO_Q_SET` / `IO_Q_GET` (`USB Q`), `IO_EF_READ` (`USB EF`), `SCREEN_REM_LIGHT`, `SCREEN_REM_HIDE`, `SCREEN_FLASH_MODE`.
Not yet: `RAM_PROG_SAVE` / `RAM_PROG_LOAD` for `USB RSAVE` / `RLOAD` (program to or from a RAM bank). A fourth medium would need all nine combinations, and a RAM bank is random access, so it could be `DISK_PROG_*`, which would make it exact-equivalent to a real disk. I have asked the user; keep those two commands as they are until I answer.

## Files
- data/base.sql md5 d05a8a1c4c7cc229c2abcabc4711629d
- docs/schema/storage-actions.md md5 b750a4beefc3b9d51565351cf9b9c690
