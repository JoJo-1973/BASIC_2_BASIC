---
owner: chat "Interfaccia web"
scope: standing style rules of the Optional group of the dialect page and of the machine page: colour grids, palette grids, procedures with reliability marks
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules of the Optional panels (owner: chat "Interfaccia web")

## A66 — Colour grids, palette grids, procedures with circles (user decision 2026-12-29, mockups)

The colours, the palettes and the procedures follow the rules of the other tables of facts: a reliability circle (A54) and the sources of the row (A57). Colours and palettes are drawn as grids of cells, not as tables; the same macros (`templates/_colors.html`) serve the machine page and the dialect page; the popup is `static/colpop.js`. Test `check_colour_grids`.

- **Colour cell.** A button with the swatch, the colour code, the name (for a tone group only the tone, e.g. `100 %`) and, bottom left, the circle of the colour (M, I or T; filled when verified). A click opens the popup (A39: click or Enter, no hover): name with the swatch, colour code in decimal and hexadecimal, RGB with the tag "derived" when the RGB is a convention (`rgb_source` DERIVED), luminance, group, notes, the sources of the colour. No tooltip.
- **Colour groups.** One grid for each group of the machine, eight cells in a row (more colours wrap onto the next row). The label of the group is its name; for a tone group the statement that selects it follows after a dot (e.g. `CTONE tones on black background · CTONE (1) with SCREEN (1)`). The statement is taken from the palettes whose colours all lie in the group, and shown only when they all have the same statement.
- **Palette rows.** One line for each palette (the OUTPUT and KEYBOARD_ECHO palettes of the same selector are one row): above it the statement that selects it, as stated before the first semicolon (the video-chip bits that follow are not shown), then the background colour when the palette depends on one ("Black background"). Below it the cells of the palette in the order of the index, not of the colour code; a header above the rows has the groups Computer output and Keyboard echo and the index of each column (+0, +1, ...), as stored in `palette_entry.idx`. The cell is the colour cell; its popup adds the palette, the index and the half (output or echo), the role and the attribute effect when there are, and the evidence and sources of the palette.
- **Range of values.** A statement with a range (`COLOR (1-4)`) is one row: the value n of the range selects the nth index of each half; the popup of a cell says "Selected by COLOR 2". The outlined swatch of the old table is dropped.
- **Single palettes** (one list of indices, e.g. the palette of a statement that is not part of a pair) are one grid with a header of indices; the variants for an attribute are further grids under it ("With ..."). The palette that lists the values of a statement's parameter (SCREEN) stays on the entry of that statement.
- **Procedures.** The circle of the procedure (M, I or T; filled when verified) follows the title and replaces the tag "to verify"; the source chips of the procedure (`fact_source`) follow the circle, and the line "Source:" is shown only when there are no chips and the description has no reference. The index has a column Ev. with the circle. Each step has its own circle before the text (the evidence of a step can differ from the procedure's); the Result column has no circle.
- **Constructs.** The table `construct` has `evidence` and `verified` and a `fact_source` list since 2026-12-29: the circle and the source chips follow the name of the construct in the panel (A36). No dialect has a construct yet, so this is not tested with data.

## A73 — Musical notes: international name, equal-tempered reference, differences in percent (user decision 2026-12-29)

- One group for each machine (`machine_id` NULL = every machine), with the frequency rule of the layer before the table: formula text, clock (one value, or PAL and NTSC), range of the values and of the octaves when entered, circle and sources of the rule.
- Columns: Note (international name with the flat, `C#4 / Db4`, and the MIDI number), the generating values (header = `musical_note_rule.value_labels`, else by `value_kind`: PAIR "Note, octave", SINGLE "Pitch", DIVISOR "Divisor"; a PAIR row shows `n, o`), Equal (Hz) (A4 = 440 Hz), then Frequency (Hz) or PAL (Hz) and NTSC (Hz), each with the difference from Equal in percent with its sign, then Notes and Ev. (circle and sources of the row).
- The international name keeps the note letter of the machine (`E` stays `E`) and takes the octave whose note is nearest to the frequency of the row (the octave numbers of a machine are its own); a row without note letter takes the nearest note; for SINGLE rules and for a row without frequency it is the stored note and octave. A row that has neither note nor frequency has no name.
- Data in `note_groups()`; test `check_music_notes`.
