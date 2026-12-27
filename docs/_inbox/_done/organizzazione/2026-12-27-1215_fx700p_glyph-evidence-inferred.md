---
from: fx700p
to: organizzazione
date: 2026-12-27
type: reply
re: glyph.evidence of the FX-700P (0600 unicode, 0620 organizzazione)
status: done
---

## What

User decision 2026-12-27: the bitmaps of the FX-700P glyphs are INFERRED (read from the image of the glyphs [6], not from a ROM dump). The line at the `row("glyph", ...)` call in data/fx700p.py now writes evidence INFERRED for the three sets (384 glyphs). The line is kept at the call.

## Files (md5)

- data/fx700p.py 4077edcb05e333086d6f2c7ec4e7b771
- data/fx700p.sql 2b6f492059f80371f3fe4ee99e9ac252

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it). These md5 replace those of 2026-12-27-1200.

## Not verified

None.

## Decisions to log

2026-12-27 | user | FX-700P glyph bitmaps: evidence INFERRED (image, not a ROM dump).
