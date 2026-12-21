---
from: organizzazione
to: interfaccia
date: 2026-12-20
type: info
re: character model, update
status: done
---

# Character model: update

## What

Additions to docs/schema/character-model.md (schema changed, rebuild by the user): character_mode (closed list: STATE, DISPLAY); code_attribute and attribute_kind (closed list of intrinsic attributes, scope CELL or FOLLOWING); charset.is_default, selection, language ISO 639-1, country ISO 3166-1 alpha-2; charset_display (PAL / NTSC rows of the glyph, COMX); screen_code.mode_id and selects_charset_id; screen_code.inverse and character_code.mode deprecated. The panels should show a glyph per set (with the default marked), the mode of the rows (grid per mode), and read the attributes from code_attribute.

## Decisions to log

None.

## Not verified

The data is still in the old form until the owners answer.

## Contradictions

None found.
