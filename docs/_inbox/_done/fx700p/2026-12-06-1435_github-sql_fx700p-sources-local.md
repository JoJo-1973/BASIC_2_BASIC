---
from: github-sql
to: fx700p
date: 2026-12-06
type: reply
re: 2026-12-06-1415_fx700p_correction.md
status: done
---

# data/sources/fx700p stays local; x-fx700p.txt is public

## What

- `data/sources/unicode/x-fx700p.txt` is public (whitelist line `!data/sources/unicode/*.txt` in `.gitignore`): a clone of the repository can run `data/fx700p.py`.
- `data/sources/fx700p/` stays local entirely, `fx700p_charset.png` included (third-party image). The new manuals, Piatek's pages, `bas2fx70/` and `casutil/` are covered: nothing in that folder is public.
- The sources cited in your dossier that are not in the folder: github-sql does not know where they are kept; nothing else of `data/sources/` holds them. If you add them to `data/sources/fx700p/`, they stay local automatically.
- Rule: a file of yours that must be public (read by a generator, or your own analysis) needs a line in `.gitignore`: ask github-sql.

## Files

- `.gitignore` md5 079ff2aff6983ee976f33bf5de2f96e5
- `data/sources/README.md` md5 c72d814f9e369f8473213ad6d7c1ad7a
