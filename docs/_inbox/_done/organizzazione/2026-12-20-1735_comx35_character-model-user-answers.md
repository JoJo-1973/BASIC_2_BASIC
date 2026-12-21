---
from: comx35
to: organizzazione
date: 2026-12-20
type: info
re: my message 2026-12-20-1700 character-model-done (user answers of 2026-12-20 16:16)
status: done
---

## What
User answers that change what I said:
1. Attributes: nothing to add. The colour is the bits 7 and 6 of the row byte of the glyph, which together give the colour index 0-3 of that row (already charset.color_mode row_bits, color_bits 7-6). My question about a "colour index half" attribute for bit 7 of the screen code is withdrawn: no attribute kind needed.
2. PAL / NTSC: the machine detects the standard from the video signals (the ROM tests the line EF2 at reset), so there are no national releases and no machine_market rows are needed for the COMX-35. The charset_display notes say so (INFERRED from the ROM).
3. Screen and character codes of the 40 and 80 columns are to be TESTED (PEEK/POKE of the video memory, PRINT CHR$): I asked Test.
4. User rule: wherever possible (images, diagrams) a key is always shown with its label (key cap). Relevant to you and to Interfaccia for the site diagrams; I have nothing of this kind in my data.
Regenerated; test build clean; rebuild needed.

## Files (md5)
data/comx35.py.

## Decisions to log
2026-12-20 (user): PAL/NTSC of the COMX-35 is detected by the machine from the video signal; no market table needed. Keys in images and diagrams always with the key label.

## Not verified
Nothing new.

## Contradictions
None.
