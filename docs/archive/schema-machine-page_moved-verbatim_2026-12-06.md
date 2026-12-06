---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Machine page: basic facts, colours, palettes, musical notes; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Machine page: basic facts, colours, palettes, musical notes

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 44,45; phase 3 consolidates -->

### Machine page: basic facts, colours, palettes, musical notes (decision, 2026-12-05, request of the chat Web interface)

- **Basic facts of the machine** (plain words for the reader of the site; NULL = not entered): `machine.video_kind` (NONE, TELEPRINTER, TERMINAL_BW, TERMINAL_COLOR), `video_graphics` (TEXT_ONLY, GRAPHICS; only when there is a screen; a teleprinter is text only), `video_provided` (NATIVE, EXPANSION: on an expansion card or a separate terminal), `sound_kind` (NONE, NATIVE, EXPANSION). Peripherals: table `machine_peripheral` (`kind` CASSETTE / DISK / PRINTER / OTHER, `name` required for OTHER, `provided` NATIVE / EXPANSION, short `notes`).
- **Firmware**: `firmware.description` (Markdown, a few lines: what the firmware is and does; `notes` keeps the details). Sub-section "Description" of the page.
- **Colours too many to list** (4096 or more; the site lists no more than 4095): not one row of `color` each but one row of `color_space` per machine: `colors`, `red_bits`, `green_bits`, `blue_bits`, `pattern` (bits in order, one letter per bit, e.g. `RRRRGGGGBBBB`; letters R G B Y C I X), `rule` (the rule hardware code -> RGB in words, Markdown), `evidence`, source. `table_status` of COLORS tells whether the explicit list is complete.
- **Palettes**: `palette.scope` MACHINE (fixed by the firmware or the hardware: CGA, MC6847...; page of the machine) or DIALECT (set by the dialect; page of the dialects that have the layer) with `layer_id` required exactly for DIALECT (CHECK). A palette that is the variant of another one with an attribute switched on (BRIGHT, CTONE, luminance) has `base_palette_id` + `attribute_id` (both or neither; the base is not itself a variant; same machine: triggers): the site shows it as extra columns of the base row, not as a palette of its own (view `v_palette_variant`). `palette_entry.attribute_effect`: what the attributes do to that index, in words. `palette.background_color_id` (same machine, triggers): the background colour a palette is for, NULL if it does not depend on it (COMX-35 CTONE: one palette per background and context); such palettes are not variants (`base_palette_id` and `attribute_id` stay NULL). `color.group_name`: NULL = main group (hardware colours), otherwise a derived group shown apart in the colour table of the machine (COMX-35: 'CTONE tones').
- **Musical notes** (stay on the page of the dialect; the machine page links there): `musical_note.frequency_hz` is one frequency for every video standard; where PAL and NTSC differ `frequency_hz` is NULL and `frequency_pal_hz` + `frequency_ntsc_hz` are both entered (CHECKs). `octave` is always entered when there is a frequency (CHECK). Notes are written with sharps (`C#`); flats are derived by the site (a note like `Db` is rejected by a CHECK). The relation between the value of the statement and the frequency (formula and constants, Markdown) is in table `musical_note_rule`, one per layer and machine (`machine_id` NULL = every machine), view `v_dialect_musical_note_rule` (last layer wins); it moves out of `table_status.notes`. The deviation from equal temperament (A4 = 440 Hz) is computed by the site.
