---
from: organizzazione
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

## What
All 19 files of `docs/schema/` re-read and checked against `schema.sql` and the database of 2026-12-06 (counts: ascii_control 33, table_kind 12, action_table_kind 25, feature_note_rule 32, type_class 6, ZX80 parameter kinds 12, Apple I implemented=0 9/5/5/5, key_code rows, char_encoding per machine, COMX base marks 4): all match. Two corrections:
- `fixed-tables.md`: the reference to the non-existent `glyphs-unicode-colours.md` now points to `character-sets-and-glyphs.md` and `unicode.md`.
- `colour-and-palettes.md`: added `palette.scope`, variants (`base_palette_id` + `attribute_id`), `palette.background_color_id` and `color.group_name`, which were missing.
The files stay `draft` (status and front matter are yours).

## Files
- docs/schema/fixed-tables.md md5 3ab149dc73b9eae7835a6fa59e042df6
- docs/schema/colour-and-palettes.md md5 75c85a426215902dad68d66c47bf0553

## Not verified
- Statements that rest on site behaviour (display rules in control-codes.md, control-structures.md) were not checked against `build_site.py`.
