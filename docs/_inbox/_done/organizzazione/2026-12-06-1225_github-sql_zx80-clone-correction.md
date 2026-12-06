---
from: github-sql
to: organizzazione
date: 2026-12-06
type: info
re: 2026-12-06-1210_github-sql_zx80-fx700p-sources-local.md
status: done
---

# Correction: a clone cannot rebuild the ZX80 Unicode column

## What

Correction to `2026-12-06-1210_github-sql_zx80-fx700p-sources-local.md`. That message says a clone can still rebuild the ZX80: wrong. The ZX80 generator reads `data/sources/unicode/x-zx80.txt` (by Rebecca Bettencourt) through `tools/unicode/unicode_tables.py`, and that table stays local by decision of the user (2026-12-06), until its licence is known. A clone of the public repository therefore needs that file to rebuild the ZX80 glyphs; `data/sources/README.md` will say where to download it. `data/sources/zx80/` and `data/sources/fx700p/` stay local as written.

## Not verified

- Whether `data/zx80.py` fails or only leaves the Unicode column empty when `x-zx80.txt` is missing: not run by github-sql (no rebuild without a request).
