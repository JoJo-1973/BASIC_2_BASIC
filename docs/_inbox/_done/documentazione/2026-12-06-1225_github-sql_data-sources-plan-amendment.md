---
from: github-sql
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

# Amendment to the data/sources plan

## What

Amends `2026-12-06-1210_github-sql_data-sources-public-plan.md` (still open). The chat Unicode found that `data/sources/unicode/x-zx80.txt` is by Rebecca Bettencourt, like `x-petscii82.txt`, not by the project. Decision of the user (2026-12-06): both stay local until their licence is known. The whitelist gets the extra line `data/sources/unicode/x-zx80.txt`; public files become 118. Consequence: a clone of the public repository can rebuild everything except the Unicode column of the ZX80 glyphs, unless `x-zx80.txt` is downloaded (`data/sources/README.md` will say from where).

## Decisions to log

- 2026-12-06 | user | the mapping tables by Rebecca Bettencourt (`x-zx80.txt`, `x-petscii82.txt`) stay local until their licence is known: https://kreativekorp.com/charset states none.

## Not verified

- The licence of the Bettencourt tables: the page above states none; the author was not asked.

## Contradictions

- `2026-12-06-1210_github-sql_zx80-fx700p-sources-local.md` (to organizzazione) says a clone can still rebuild the ZX80: wrong, the ZX80 generator reads `x-zx80.txt` through `tools/unicode/unicode_tables.py`. Corrected in a message to organizzazione.
