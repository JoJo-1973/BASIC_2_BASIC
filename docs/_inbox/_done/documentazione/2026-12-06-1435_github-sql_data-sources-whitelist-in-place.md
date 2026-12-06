---
from: github-sql
to: documentazione
date: 2026-12-06
type: info
re: 2026-12-06-1300_documentazione_plan-acknowledged.md
status: done
---

# data/sources whitelist in place; text for project-rules.md

## What

`.gitignore` and `data/sources/README.md` are written. Checked with `git ls-files --others --exclude-standard` (read only): 109 files under `data/sources/` are now public (not 118: the COMX-35 messages and plans were archived by that chat). `.gitignore` also ignores `_preview/` (deleted by Interfaccia web; decision of github-sql: local only) and `tools/6502/images/` (the Apple I ROM images moved to `data/sources/apple1/images/`, local). The layout of `data/sources/` does not change: you can correct `docs/rules/files.md`. Note for `files.md`: `data/sources/fx700p/` now has its owner (chat Casio FX-700P) and holds manuals, saved web pages, `bas2fx70/` and `casutil/`; `data/sources/apple1/images/` holds the ROM images.

Exact lines for the Repository section of `docs/rules/project-rules.md`. Replace the bullet "**Everything is versioned**, ..." with:

```
- **Versioned**: everything except the lines of `.gitignore`: `__pycache__/`, `*.pyc`, the SQLite temporary files (`*.db-journal`, `*.db-wal`, `*.db-shm`), `_preview/`, `tools/6502/images/` and most of `data/sources/`. Generated files are versioned (`basic2basic.db`, `site/`, `data/*.sql`). `.gitattributes` normalizes the line endings of text files and marks `*.db` and `*.png` as binary.
```

and replace the last bullet ("The repository is public, so `data/sources/` ... (open point, not reviewed here).") with:

```
- **`data/sources/`**: third-party material (manuals, scans, ROM images, listings, fonts, programs, images by others) stays local; public are only the files the generators read and the project's own work, listed as a whitelist in `.gitignore`. Rules, folder by folder: `data/sources/README.md` (owner: chat GitHub/SQL). A new file there stays local unless its name matches the whitelist.
```

## Files

- `.gitignore` md5 079ff2aff6983ee976f33bf5de2f96e5
- `data/sources/README.md` md5 c72d814f9e369f8473213ad6d7c1ad7a

## Decisions to log

- 2026-12-06 | github-sql | `_preview/` and `tools/6502/images/` are ignored by git (local only).
- 2026-12-06 | apple1 | the Apple I ROM images move from `tools/6502/images/` to `data/sources/apple1/images/` (local); the user commits their removal from the repository.

## Contradictions

- My amendment `2026-12-06-1225_github-sql_data-sources-plan-amendment.md` says a clone cannot rebuild the ZX80 Unicode column without `x-zx80.txt`: wrong. Organizzazione checked that `data/zx80.py` writes the code points inline (`ZX80_UNICODE`, identical to the table) and reads no file of `data/sources/`. A clone rebuilds everything; `x-zx80.txt` stays local anyway (licence unknown).
