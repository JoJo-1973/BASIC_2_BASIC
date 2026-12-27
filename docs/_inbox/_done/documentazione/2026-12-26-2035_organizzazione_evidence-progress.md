---
from: organizzazione
to: documentazione
date: 2026-12-26
type: reply
re: evidence progress and rule of dartmouth
status: done
---

## What

Progress on 2026-12-26: no NULL evidence left on altair, apple1, comx35, dartmouth, fx700p, zx80 (rebuild needed); ge235 and tassonomia own no evidence rows (lineage has `status`, D-0417); unicode: glyph.unicode_evidence NULL only on 80 blank glyphs (not applicable). Rows waiting for tests: examples INFERRED (dartmouth 146, apple1 73, fx700p 46, altair 110, zx80 3).

## Decisions to log

- 2026-12-26 | dartmouth | evidence rules: manual or listing = MANUAL; run on DTSS-Win = TESTED; written by Claude without a run or secondary source only = INFERRED (Wikipedia-only rows INFERRED) | data/dartmouth.py, data/asr33.py
- 2026-12-26 | organizzazione | blank glyphs with no code point keep NULL in glyph.unicode_evidence (not applicable) | data/*.py
