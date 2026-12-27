---
owner: chat "Documentazione"
scope: how glyphs carry colour, palettes, colour sources and the related video attributes; consolidated 2026-12-06 from PROJECT.md (decision of the database chat, proposal of the COMX-35 chat)
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Colour and palettes

## How a glyph carries colour

`charset.color_mode` says how:

- `none`;
- `row_bits`: the colour index is in the bits `color_bits` of every row byte, the dots in `dot_bits`; the bitmap keeps the raw row bytes;
- `glyph`: a fixed colour per glyph, `glyph.color_id` (CoCo/Dragon semigraphics);
- `cell`: a separate attribute memory, described by `attribute` (Spectrum, C64: nothing else is modelled until such a machine arrives).

The bits of the colour index are documented once, in `charset.color_bits`, not repeated in `attribute`.

## Palettes

- `palette` (machine scope, one row per statement that selects it, `entry_id`, and per context OUTPUT / KEYBOARD_ECHO) and `palette_entry` (index -> `color`, with a role) say what an index means. `color`, `palette_entry` and `palette_selector` carry `evidence` (D-0440).
- `palette.scope`: MACHINE (fixed by the firmware or the hardware, shown on the machine page) or DIALECT (set by a statement of a layer, `layer_id` required, shown on the dialects that have the layer).
- `palette.base_palette_id` + `attribute_id` (both or neither): a variant of another palette with an attribute switched on (BRIGHT, CTONE, luminance); the site shows it as extra columns of the base palette. The base is not itself a variant; palette and attribute belong to the same machine (triggers).
- `palette.background_color_id` (optional): the palette is for that background colour (COMX-35 CTONE: one palette per background and context). It is not a variant (`base_palette_id` and `attribute_id` stay NULL); the colour belongs to the same machine (triggers `tr_palette_background_ins/upd`). In the database: COMX-35 only, 16 of its 23 palettes.
- `charset.default_palette_id` is the palette used when the program chose nothing.
- `palette_selector` (entry, value, palette, index) says what `COLOR (n)` stands for; view `v_palette_selector`.
- Palettes belong to one machine, like colours: two machines with the same video chip each have their rows.

## Colour values

- `color.rgb_source` (MEASURED / DATASHEET / DERIVED / REFERENCE) is required with every RGB. A value computed with a rule (0/255 for each bit) is DERIVED, never MEASURED.
- No RGB per PAL/NTSC or per monitor (a note says so).
- `color.group_name`: NULL = the main group (the hardware colours); otherwise the name of a derived group shown apart in the colour table of the machine (COMX-35: `CTONE tones`, 42 colours, all DERIVED). The site makes one table per group.

## Video attributes and character set variants

- `attribute.scope` (CELL / GLOBAL) and `location`: a bit of a video register that applies to the whole screen (COMX CTONE).
- `charset.variant_kind` (NATIONAL / REVISION): a set that inherits from `base_charset_id` and holds only the glyphs that differ; also for ROM revisions (language NULL).

## See also

- `docs/schema/machine-page.md`, `docs/schema/character-sets-and-glyphs.md`, `docs/schema/unicode.md`, `docs/site/design-rules.md` (colour on the site).
