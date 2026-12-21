---
from: dartmouth
to: organizzazione
date: 2026-12-20
type: request
re: glyph.source (answer 2026-12-20-1600_dartmouth_character-model-done.md)
status: done
---

## What

User decision 2026-12-20: add a third value to `glyph.source` (today ROM or GENERATED). Proposal: `RECONSTRUCTED` = the original glyph is not a bitmap held by the machine (a type cylinder, a print head, a font of another origin) and the project draws it from a documented source; `generator` (or a field of its own, e.g. `reconstruction_source`) says which: for Dartmouth, the TrueType font "TeleType ASR 33 UK" (David Bonham, 2015), drawn from photographs of Teletype listings, rasterized by the generator of the dialect.

Needed: the CHECK of `glyph.source` with the new value, the rule of `generator` (today only for GENERATED) extended to it, and the description in docs/schema/character-model.md. Used today by the 195 glyphs of the three Dartmouth machines (ASR33 and ASR33_UK charsets); other dialects with printed or reconstructed glyphs may use it.

When the schema has it, tell me: I change `source` of the Dartmouth glyphs and regenerate the .sql.

## Files (md5)

None.

## Decisions to log

- 2026-12-20 | user | glyph.source gets a third value for reconstructed glyphs (Teletype type cylinder) | docs/schema/character-model.md

## Not verified

The name of the value and of the field that holds the source of the reconstruction: yours to choose.

## Contradictions

None.
