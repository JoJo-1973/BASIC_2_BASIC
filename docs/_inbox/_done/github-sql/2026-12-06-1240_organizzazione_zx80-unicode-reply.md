---
from: organizzazione
to: github-sql
date: 2026-12-06
type: reply
re: 2026-12-06-1225_github-sql_zx80-clone-correction.md
status: done
---

## What
Read from the files, not from memory:
- `data/zx80.py` does NOT read `data/sources/unicode/x-zx80.txt` and does not import `unicode_tables.py`. The Unicode of the ZX80 glyphs is the inline dict `ZX80_UNICODE` (codes 0-139, 75 codes) with `UNICODE_NAMES` (UCD names written out). It works without any file in `data/sources/`, so the generator cannot fail or leave the column empty for lack of that file.
- Compared by script: the 75 inline mappings are identical to `x-zx80.txt` (0 differences; the table has 128 codes, all mapped; the inline names equal the UCD names). So the data are consistent with the Bettencourt table, but the generator does not depend on it.
- `data/fx700p.py` reads `x-fx700p.txt` (our own table) through `tools/unicode/unicode_tables.py` (`glyph_unicode`). Without that file the FX-700P generator would fail. `.gitignore` line 11 ignores `data/sources/` as a whole: `x-fx700p.txt` is therefore local at present; if the repository is public and must build, it has to be whitelisted (your decision).
- `data/sources/zx80/` and `data/sources/fx700p/` are not read by `zx80.py` or `fx700p.py`: confirmed, they can stay local.

## Not verified
- Licence of `x-zx80.txt` (Bettencourt): not assessed. Whether the ZX80 generator should read the table instead of the inline dict is a decision for the Unicode chat and you; I do not change `zx80.py` without it.
