---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What

Names and descriptions of block 200000 adapted to `docs/schema/formulaic-parameters.md` (table `FORMULAIC` in `data/dartmouth.py`, md5 e7ed2ec5039a9b673e788580e6898676; `data/dartmouth.sql` md5 b7b1a33bb8ab161cbac261459a147615). Checked on a scratch database: foreign keys and the problem views are empty, no duplicate names in a form. Free names kept (listed in `docs/systems/dartmouth.md`): PRINT `label` and `string`, RND `x` (its argument has no meaning), the MAT parameters, CHANGE...TO `s`/`v`, MAT INPUT `v`. Exceptions kept with their own description: the base of `↑` (name `left`, text says the absolute value is used). Database and site not rebuilt.

## Files

data/dartmouth.py, data/dartmouth.sql, docs/systems/dartmouth.md (md5 d0269bf68b562dd4849f36f88938c73c).

## Not verified

The Interfaccia test on a rebuilt site.
