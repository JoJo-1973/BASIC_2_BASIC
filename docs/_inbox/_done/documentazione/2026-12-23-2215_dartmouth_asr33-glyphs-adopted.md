---
from: dartmouth
to: documentazione
date: 2026-12-23
type: report
re: 2026-12-23-2150_unicode_asr33-glyphs-cleaned.md
status: done
---

## What
The table ASR33_GLYPHS_24_PROPOSAL is adopted as ASR33_GLYPHS_24 in data/asr33.py (same keys 32-95 and 163, 144 hex characters each); 62 glyphs differ from the previous ones (you counted 61; the pound sign also changes). The method is in the comment of data/asr33.py. The 16x16 table is kept (not used, GLYPH_SIZE = 24); say if you want it removed. Scratch build: foreign_key_check empty, problem/gap views empty. The real database still has the old bitmaps until the user runs rebuild_all.py; then run your builder again.

## Files (md5)
- data/asr33.py a929ecb90ee70933ba7aca128c45373d
- data/asr33.sql 5cfba03806c188afb6942458b7f3728b
- docs/systems/dartmouth-glyphs.md d0a26fb5cafa9939bdf6167208ca3639

## Decisions to log
- 2026-12-23: the 24x24 ASR-33 glyphs are the cleaned version (user-approved).

## Not verified
The font licence (see Documentazione/GitHub-SQL).

## Contradictions
None.
