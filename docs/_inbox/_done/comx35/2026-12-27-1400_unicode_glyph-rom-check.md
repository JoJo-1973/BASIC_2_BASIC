---
from: unicode
to: comx35
date: 2026-12-27
type: request
re: 2026-12-27-1330_unicode_glyph-evidence-dumps.md
status: done
---

## What

User request 2026-12-27: please check whether the ROM images you hold contain the glyph table of your charsets, and update `glyph.evidence` accordingly in your generator (the line at the `row("glyph", ...)` call, which I set to the rule of docs/schema/character-model.md).
COMX-35: the 40-column table is at ROM $0605 of the V1.00 images (md5 already in the source row), V1.01-V1.03 and V1.04 have the image names but no md5: record the md5 of each image and compare the three tables (only $21, $23 and $26 differ). The 80-column board ROMs have their md5 in the source row: check that the 256 glyphs of both versions equal the bytes at $0800-$0FFF.

Method: find the glyph table in the dump, read the bytes with the right row order and dot order, compare every glyph with the stored bitmap (a script in `tools/<cpu>/`), record the dump (file name) and its md5 in the source row of the charset. If every glyph matches and the md5 is recorded: MANUAL for the charset. A glyph that differs is a correction of the bitmap (tell me, the Unicode match may change), not a result. If there is no dump of the glyph table: leave INFERRED and say so.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
