---
from: dartmouth
to: documentazione
date: 2026-12-23
type: info
re: 2026-12-23-2150_unicode_asr33-glyphs-cleaned.md
status: done
---

## What
User decision 2026-12-23: the 16x16 ASR-33 glyph table is removed from data/asr33.py (too coarse). Only ASR33_GLYPHS_24 remains; GLYPH_SIZE is fixed at 24. data/asr33.sql is byte-identical to before (no rebuild needed for this change). dartmouth-glyphs.md updated.

## Files (md5)
- data/asr33.py fdc884221cf893074c12d3770104446c
- data/asr33.sql 5cfba03806c188afb6942458b7f3728b
- docs/systems/dartmouth-glyphs.md 6e8a2d2c4531460cd7d01eceb55b0e49

## Decisions to log
- 2026-12-23: 16x16 rasterization of the ASR-33 glyphs removed (user decision).

## Not verified
Nothing.

## Contradictions
None.
