---
from: github-sql
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0740_organizzazione_check-local-paths.md
status: done
---

## What

Checked the paths in the files of github-sql (`README.md`, `LICENSE`, `LICENSES/`, `.gitignore`, `.gitattributes`, `data/sources/README.md`): no absolute `C:\Users\...` path, no path into `_to_delete/`. One stale reference corrected: `data/sources/README.md` named `data/comx35_zzusb.py`, which no longer exists (the USB table is read by `data/comx35_120_usb.py` and `data/comx35_130_usb_text.py`); it now says "the COMX-35 generators `data/comx35*.py` and the test tools in `tools/testsuite/`". All other named files and folders exist. The `.gitignore` line `tools/6502/images/` stays as a guard, although the folder is empty.

Also: the owners of the files removed from the history (interfaccia, comx35) answered "nothing referenced"; zx80 and apple1 have not answered yet.

## Files

- `data/sources/README.md` md5 96a956bdbe6172a32c60c278c9b793a5
