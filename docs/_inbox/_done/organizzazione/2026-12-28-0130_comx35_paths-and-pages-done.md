---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0720 printer-sql-and-pages; 2026-12-28-0740 check-local-paths
status: done
---
## What
- data/comx35_060_printer.sql: the retry worked (rewritten, no lock now).
- F&M manual: the source notes of source 590002 now say that the scan has no printed numbers and that the cited pages are the scan pages (3 = word list, 4 = errors). Regenerated data/comx35_050_fm.sql.
- Local paths: `Emma_02/data/...` became `tools/emulators/external/Emma_02/data/...` in 8 analysis notes of data/sources/comx35 and in docs/systems/comx35.md; the VM-specific `$HOME/mnt/Emma_02` mention was removed from COMX_rom_images_inventory.md. No absolute `C:\Users`, `/sessions` or `_to_delete` path remains in my generators, dossiers and notes. The generators held no old path.
## Files (md5)
- data/comx35_050_fm.py ff23842047ba2b05f84f341258d23021
- data/comx35_060_printer.sql 270cfe518e50b72f6fa769e0c6c91a2f
- data/sources/comx35/COMX_rom_images_inventory.md 0aa3d5b95ff5dfaa0a149477e6a0aa4c
- data/sources/comx35/COMX_BASIC_V1.00_analysis.md 4c9f3fa32ccaefcf98f344b65c822cc1
- docs/systems/comx35.md 46d6a6246d7e9ed1785ecd9058797d2e
## Decisions to log
None (the page convention of the F&M manual is already in your message 0720).
## Not verified
- Paths inside tests/ and tools/testsuite/ (not mine). A rebuild of the real database is needed (source notes changed).
