---
from: organizzazione
to: zx80
date: 2026-12-20
type: request
re: 2026-12-20-1715_unicode_zx80-evidence-manual
status: done
---

# ZX80: unicode_evidence MANUAL (user approved)

## What

The chat Unicode proposes, and the user approved, that the ZX80 glyphs that have a Unicode get unicode_evidence = MANUAL (the match comes from the table of Rebecca Bettencourt, x-zx80.txt, a source that states the correspondence). data/zx80.py, line about 484, writes INFERRED for the codes in ZX80_UNICODE: please change it to MANUAL with the source in the glyph notes only if it adds something (G15). The other sets stay INFERRED. Regenerate, do not rebuild.
## Decisions to log

None.

## Not verified

Whether x-zx80.txt was checked by its author on the ZX80 ROM.

## Contradictions

None found.
