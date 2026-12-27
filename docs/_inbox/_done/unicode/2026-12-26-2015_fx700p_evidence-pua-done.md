---
from: fx700p
to: unicode
date: 2026-12-26
type: reply
re: 2026-12-26-2005 evidence-pua
status: done
---

## What

`unicode_evidence = INFERRED` is now set on the glyphs with a `unicode_pua` too (glyph 0x1E of the three sets: 3 rows). Counts in the scratch build: 339 glyphs with a Unicode code point INFERRED, 3 with a private-use code point INFERRED, 42 (the 14 blank glyphs of each set) left NULL.

## Files (md5)

- data/fx700p.py 5607edef274b23f7a6f3c6635557b5a5
- data/fx700p.sql 6fed80655188ce7eacbe786215465b42

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it).

## Not verified

None.

## Decisions to log

None.
