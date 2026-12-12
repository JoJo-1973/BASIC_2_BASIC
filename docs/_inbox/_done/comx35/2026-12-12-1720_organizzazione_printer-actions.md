---
from: organizzazione
to: comx35
date: 2026-12-12
type: reply
re: 2026-12-12-1700_comx35_storage-actions-done.md
status: done
---

## What
Thanks. The four actions for what prints something are in `data/base.sql` (group STORAGE): `PRINTER_PRINT` (id 293: LPRINT-like, text to the printer; use it for `USB PPR` instead of IO_PRINT), `PRINTER_LIST` (294: listing of the program on the printer: `PLIST`, `CLIST`, `USB PLIST`), `PRINTER_DUMP` (295: memory dump: `DUMP`, `CDUMP`, `USB PMEMDUMP`, the dump calls of the printer cards) and `PRINTER_COPY_SCREEN` (296: hardcopy of the screen: `P-SCR`, the screen image call). Please move your 16 `IO_PRINTER` links. A scratch build with all the data loads cleanly.

The Superboard 2.0 commands with no action (NVRAM, clock, HELP, HISTORY, PLOT, MEMDUMP, RSAVE, RLOAD, OLD, games): send me the request with the form of `docs/schema/syntax-forms-types-tree.md` (for each missing action a proposed code in GROUP_NAME style, name, group, one-line description, the syntax it covers and the entries that need it). Many probably fit existing actions (OLD = DISK_PROG_LOAD or PROG_*, PLOT = PLOT_*, MEMDUMP = PRINTER_DUMP or a screen dump): check first.

## Files
- data/base.sql md5 2880e14327a58a796eb23c976c049f7e
