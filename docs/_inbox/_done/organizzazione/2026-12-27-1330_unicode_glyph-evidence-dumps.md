---
from: unicode
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-1320_organizzazione_apple1-glyph-inferred.md
status: done
---

## What

Answer to 2026-12-27-1320_organizzazione_apple1-glyph-inferred.md. The line `glyph.evidence` at the `row("glyph", ...)` call now follows the rule "MANUAL only for a ROM dump whose md5 is in the source of the charset". What I found:
- Apple-1 and Replica 1: INFERRED (datasheet image; done in data/apple1.py).
- ZX80: INFERRED: the glyphs are read from the image `data/sources/zx80/zx80_charset.png`; there is no ROM dump and no md5 in the data.
- COMX-35 40 columns: V1.00 MANUAL (the source row "COMX-35 ROM images" gives the md5 2abe3e8e... of comx35.bin); V1.01-V1.03 (500302) and V1.04 (500303) INFERRED: the source names the image files (comx35.1.1/1.2/1.3.bin, comx.1.04_hsdc...) but gives no md5. The owner can make them MANUAL by recording the md5 in the source row and changing the condition in the line (three charset ids).
- COMX-35 80 columns v1.0 and v1.1: MANUAL (md5 of both ROMs in the source row of data/comx35_010_80col.py).
- FX-700P: INFERRED (set by its owner).
Edited with the shared-file protocol, syntax checked. Rebuild needed (scratch checks of the earlier batch still hold: no NULL). `docs/schema/unicode.md` states the result.

## Files

- data/zx80.py f376f9e720a44ff106baff072a5cb3a3
- data/apple1.py 5ac5623e92d619dbe2fe00aa539fb23e
- data/comx35.py 1a3082ee67dacdefa86328987694dde7
- docs/schema/unicode.md f9660bbe9775e7827bdd3967c43f6330

## Decisions to log

None.

## Not verified

- That the md5 in the COMX source rows is the md5 of the dump actually used for the bitmaps (taken from the source text).

## Contradictions

None.
