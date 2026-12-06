---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: machine-page data: basic facts, firmware description, colour spaces, palettes, musical notes (columns and CHECKs are in schema.sql)
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Machine page data

The site (chat "Interfaccia web") shows these; the dialect chats enter the data. NULL = not entered.

- **Basic facts** (plain words for the reader): `machine.video_kind` (NONE, TELEPRINTER, TERMINAL_BW, TERMINAL_COLOR), `video_graphics` (TEXT_ONLY, GRAPHICS; only when there is a screen; a teleprinter is text only), `video_provided` (NATIVE, EXPANSION: on a card or a separate terminal), `sound_kind` (NONE, NATIVE, EXPANSION). Peripherals: `machine_peripheral` (`kind` CASSETTE / DISK / PRINTER / OTHER, `name` required for OTHER, `provided` NATIVE / EXPANSION, short `notes`); `hardware_module_id` optional (see `hardware-modules.md`).
- **Firmware**: `firmware.description` (Markdown, a few lines: what it is and does; `notes` keeps the details), shown as sub-section "Description".
- **Colours too many to list** (4096 or more; the site lists no more than 4095): not one `color` row each but one `color_space` row per machine: `colors`, `red_bits`, `green_bits`, `blue_bits`, `pattern` (bits in order, one letter per bit, e.g. `RRRRGGGGBBBB`; letters R G B Y C I X), `rule` (hardware code -> RGB in words, Markdown), `evidence`, source. `table_status` of COLORS tells whether the explicit list is complete.
- **Palettes**: `palette.scope` MACHINE (fixed by firmware or hardware: CGA, MC6847...; page of the machine) or DIALECT (set by the dialect; page of the dialects with the layer); `layer_id` required exactly for DIALECT (CHECK). A palette that is the variant of another with an attribute switched on (BRIGHT, CTONE, luminance) has `base_palette_id` + `attribute_id` (both or neither; the base is not itself a variant; same machine: triggers): the site shows it as extra columns of the base row (view `v_palette_variant`). `palette_entry.attribute_effect`: what the attributes do to that index. `palette.background_color_id` (same machine, triggers): the background a palette is for, NULL if independent (COMX-35 CTONE: one palette per background and context); such palettes are not variants. `color.group_name`: NULL = main group, otherwise a derived group shown apart (COMX-35: 'CTONE tones'). Rules for colour modes and palettes: `colour-and-palettes.md`.
- **Musical notes** stay on the dialect page; the machine page links there. `musical_note.frequency_hz` is one frequency for every video standard; where PAL and NTSC differ it is NULL and `frequency_pal_hz` + `frequency_ntsc_hz` are both entered (CHECKs). `octave` is always entered with a frequency (CHECK). Notes are written with sharps (`C#`); flats are derived by the site (`Db` is rejected by a CHECK). The relation between the statement value and the frequency (formula and constants, Markdown) is in `musical_note_rule`, one per layer and machine (`machine_id` NULL = every machine), view `v_dialect_musical_note_rule` (last layer wins). The deviation from equal temperament (A4 = 440 Hz) is computed by the site.
