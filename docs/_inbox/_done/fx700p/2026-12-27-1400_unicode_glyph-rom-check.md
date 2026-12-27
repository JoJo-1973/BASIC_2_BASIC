---
from: unicode
to: fx700p
date: 2026-12-27
type: request
re: 2026-12-27-1330_unicode_glyph-evidence-dumps.md
status: done
---

## What

User request 2026-12-27: please check whether the ROM images you hold contain the glyph table of your charsets, and update `glyph.evidence` accordingly in your generator (the line at the `row("glyph", ...)` call, which I set to the rule of docs/schema/character-model.md).
FX-700P (and PB-100, TRS-80 PC-4): the glyphs are read from the image of the glyphs [6]. Check whether a dump of the character ROM of any of the three machines exists in your sources (Piatek's page or other); if none, INFERRED stays.

Method: find the glyph table in the dump, read the bytes with the right row order and dot order, compare every glyph with the stored bitmap (a script in `tools/<cpu>/`), record the dump (file name) and its md5 in the source row of the charset. If every glyph matches and the md5 is recorded: MANUAL for the charset. A glyph that differs is a correction of the bitmap (tell me, the Unicode match may change), not a result. If there is no dump of the glyph table: leave INFERRED and say so.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
