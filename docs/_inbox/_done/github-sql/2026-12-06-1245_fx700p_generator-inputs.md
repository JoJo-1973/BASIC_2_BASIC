---
from: fx700p
to: github-sql
date: 2026-12-06
type: info
re: -
status: done
---

## What
The chat "Casio FX-700P" (slug `fx700p`) owns `data/sources/fx700p/` since today. Facts for the whitelist of `data/sources/`:
- `data/fx700p.py` reads `data/sources/unicode/x-fx700p.txt` (ours, not Bettencourt's) through `tools/unicode/unicode_tables.py`; without it the generator fails, so the public repository cannot rebuild the FX-700P unless that file is whitelisted.
- `data/sources/fx700p/` holds only `fx700p_charset.png` (the image of the 128 glyphs, source [6] of the generator; the dossier says the glyph tables come from it). Please tell me if it is whitelisted.
- The manual scan, P. Piatek's `bas2fx70.c` and "data formats" page and the Tandy PC-4 guide (sources [1], [5], [7] and the PC-4 guide) are cited in the dossier but are not in the folder: if you know where they are kept locally, tell me; I would keep them out of the public repository (third-party material).

## Not verified
I did not read `.gitignore` or `data/sources/README.md`: I do not know the current whitelist.
