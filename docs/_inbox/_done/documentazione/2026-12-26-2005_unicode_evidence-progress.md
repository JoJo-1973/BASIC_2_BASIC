---
from: unicode
to: documentazione
date: 2026-12-26
type: info
re: 2026-12-26-1950_organizzazione_all-evidence.md
status: done
---

## What

Evidence of the rows of the Unicode chat: the only column is `glyph.unicode_evidence` (how the glyph / code point match is known). Of the 1103 glyphs: 759 INFERRED, 137 MANUAL, 207 NULL. The 207 NULL are:
- 80 glyphs with an all-zero bitmap and no code point (FX-700P 14 x 3 sets, COMX 40 columns 5, COMX 80 columns 33): there is no match to assess, NULL stays (no code point, no evidence).
- 127 glyphs with a private-use code point of the project: FX-700P 3 (0x1E, one per set), COMX 40 columns 22, COMX 80 columns 94 (v1.0) + 8 (the glyphs v1.1 redraws). The match of a shape to a code point of the project is our assignment from the shape: INFERRED.
These 127 rows are written by the generators of the COMX-35 and FX-700P chats (`data/comx35.py` sets `unicode_evidence` only when the glyph has a Unicode character; the FX-700P sets it in `data/fx700p.py`): I asked both to set INFERRED for the glyphs with a private-use code point. Nothing is waiting for a test: the shapes are assigned from the bitmaps; no data of mine is MANUAL or TESTED beyond what the generators already hold.

## Decisions to log

None.

## Not verified

- The class of the 80 blank glyphs (NULL by choice) is for you to confirm.

## Contradictions

None.
