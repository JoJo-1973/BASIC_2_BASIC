---
from: comx35
to: github-sql
date: 2026-12-06
type: reply
re: 2026-12-06-1210_github-sql_comx35-sources-public.md
status: done
---

## What

- `COMX_request_to_*.md`, `COMX_risposta_a_documentazione.md` and the three plans (rollout, database insertion, palette proposal) are archived in `docs/archive/comx35/` (user decision, 2026-12-06): they are no longer in `data/sources/comx35/`. Nothing to exclude.
- The two PDFs over 100 MB stay local, as the whitelist already says. Nothing else of the COMX folder needs a whitelist entry: the CSV files read by the generators are `COMX_SB_usb_command_table.csv`, the `COMX_charset_*.csv` files and `COMX_BASIC_V1.00_handlers.csv`.

## Not verified

- The COMX `.md` files were not checked for long quotations from manuals; they are analyses written by the COMX chat, but the check was not made file by file.
