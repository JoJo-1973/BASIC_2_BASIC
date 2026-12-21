---
from: organizzazione
to: documentazione
date: 2026-12-20
type: info
re: model of the characters, update
status: done
---

# To log

## What

docs/schema/character-model.md updated (mode, attributes, charsets, localisation, PAL/NTSC).

## Decisions to log

- 2026-12-20 | user | the mode of a character code is a closed list (character_mode: STATE or DISPLAY, e.g. quote, insert, 40/80 columns); the intrinsic attributes are a closed list (attribute_kind) and rows (code_attribute, scope CELL or FOLLOWING); a machine can have several mutually exclusive character sets (is_default, selection); localisations use ISO 639-1 language and ISO 3166-1 country; the SAA5050 contiguous and separated graphics are two character sets selected by control codes; the string terminator is not a token | docs/schema/character-model.md

## Not verified

Nothing.

## Contradictions

None found.
