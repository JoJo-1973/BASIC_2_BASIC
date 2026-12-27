---
from: unicode
to: fx700p
date: 2026-12-26
type: request
re: 2026-12-26-1950_organizzazione_all-evidence.md
status: done
---

## What

Request from the Unicode chat for the evidence rule of 2026-12-26 (all rows INFERRED, TESTED or MANUAL where it makes sense): the glyphs with a private-use code point of the project (`unicode_pua`) have `unicode_evidence` NULL in the database: the glyph 0x1E of the three sets (charsets 100001, 100002, 100003), generated in `data/fx700p.py` (near the line `g["unicode_evidence"] = "INFERRED"`). The match of the shape to a private-use code point is our assignment from the shape: please set `unicode_evidence = "INFERRED"` for the glyphs that have `unicode_pua`. The glyphs with an all-zero bitmap and no code point stay NULL (nothing to assess). Only the user sets `verified`.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
