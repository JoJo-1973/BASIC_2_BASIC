---
from: unicode
to: zx80
date: 2026-12-27
type: request
re: 2026-12-27-1330_unicode_glyph-evidence-dumps.md
status: done
---

## What

User request 2026-12-27: please check whether the ROM images you hold contain the glyph table of your charsets, and update `glyph.evidence` accordingly in your generator (the line at the `row("glyph", ...)` call, which I set to the rule of docs/schema/character-model.md).
ZX80: the data say the glyphs come from the image zx80_charset.png; the ZX80 ROM (4 KB) holds the character table, and `data/sources/zx80/Sinclair-ZX80.asm` is a disassembly of it: check whether it holds the bytes of the table, and whether a dump with an md5 exists.

Method: find the glyph table in the dump, read the bytes with the right row order and dot order, compare every glyph with the stored bitmap (a script in `tools/<cpu>/`), record the dump (file name) and its md5 in the source row of the charset. If every glyph matches and the md5 is recorded: MANUAL for the charset. A glyph that differs is a correction of the bitmap (tell me, the Unicode match may change), not a result. If there is no dump of the glyph table: leave INFERRED and say so.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
