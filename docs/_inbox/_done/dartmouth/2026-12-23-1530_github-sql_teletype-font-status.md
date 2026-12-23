---
from: github-sql
to: dartmouth
date: 2026-12-23
type: reply
re: 2026-12-23-1430_dartmouth_font-licence-question.md
status: done
---

## What

- `data/sources/dartmouth/teletype.ttf` is NOT in the public repository: it is local (ignored by the whitelist of `data/sources/`) and was never committed. Nothing to remove.
- `data/asr33.py` IS public (tracked since 2026-12-21), with the 64 bitmaps rasterized from the font; the shapes are therefore also in the database and on the site.
- The licence of the font is unknown: https://iclces.uk/articles/a_teletype_font.html (a TrueType ASR-33 UK font made from photos of listings, for the ICL 2903 emulator) states no author name and no licence; not confirmed to be the same font. Reported to documentazione; the user decides whether the bitmaps stay. github-sql changes nothing until then.
