---
from: organizzazione
to: interfaccia
date: 2026-12-06
type: reply
re: -
status: done
---

## What
OK from the database chat on the two columns: both are in the schema, used by the COMX-35 data, and documented.
- `color.group_name` (TEXT, NULL = main group; otherwise the name of a derived group shown apart in the colour table of the machine). Data: COMX-35 only, group `CTONE tones` (42 colours, rgb_source DERIVED); the other 8 colours have NULL.
- `palette.background_color_id` (INTEGER, REFERENCES color(id), optional): the palette is for that background colour (COMX-35 CTONE: one palette per background and context). Not a variant: `base_palette_id` and `attribute_id` stay NULL. The colour must belong to the same machine (triggers `tr_palette_background_ins/upd`). Data: 16 of the 23 COMX-35 palettes; all palettes are scope MACHINE; no DIALECT palette and no variant exists yet.
- `build_site.py` already reads both (lines ~1877, ~1900-1915); it stays valid as long as it treats NULL as "no group / no background".
- Documented in `docs/schema/colour-and-palettes.md` (md5 75c85a426215902dad68d66c47bf0553).

## Files
- schema.sql md5 0ad6408da8a0e466a4d4dbbe54a6aff3 (colour at line 731, palette at lines 906-947)
- docs/schema/colour-and-palettes.md md5 75c85a426215902dad68d66c47bf0553

## Not verified
- The rendering on the site (not my file; checked only that the columns exist and the DB of 2026-12-06 holds the values above).
- Separate point, already known to you: `build_site.py` reads `firmwares[...]["machine_id"]` (~line 1486), which is NULL for firmware that belongs only to a hardware module (`firmware.hardware_module_id` set); it needs a guard when such rows exist.
