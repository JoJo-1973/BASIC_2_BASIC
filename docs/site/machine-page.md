---
owner: chat "Interfaccia web"
scope: the machine page (sections, firmware sub-sections, commands and access modes, colours, palettes) and the Actions page; what each reads from the database and what is not shown
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Machine page and Actions page

Rules that are checked automatically: `docs/STYLE_SITE.md` (M1-M10, A1-A3) and `tests/site_rules.py`. Colour, theme and table-note rules shared by every page: `docs/site/design-rules.md`. Schema side: `docs/schema/firmware.md`, `docs/schema/hardware-modules.md`, `docs/schema/colour-and-palettes.md`.

## Machine page

Code: `machine_sections()`, `firmware_context()`, `firmware_view()`, `machine_basic_info()`, `color_context()`, `palette_context()` in `build_site.py`; template `templates/machine.html`; `static/sections.js` (Expand all / Collapse all, opens the section that holds a link target; the empty anchor `#firmware` opens the first firmware section). The page uses the medium layout (no maximum width).

Sections, in this order. Everything is collapsible and starts closed except BASIC information.

1. **BASIC information** (always open): manufacturer, year, CPU, video, sound, peripherals, machine notes. Video and sound come from `machine.video_kind`, `video_graphics`, `video_provided`, `sound_kind`; peripherals from `machine_peripheral` (linked to the module section when the peripheral has a `hardware_module_id`). A NULL value shows "Not recorded".
2. **Dialects**: dialect, medium, number of entries, notes, link to the Diagnostics "Machine data" section.
3. **One section per firmware**, in this order: system firmware of the machine (MONITOR, OPERATING_SYSTEM, LOADER, other), then the modules of `v_machine_module` (expansion units, cards, cartridges, ROM replacements) in slot order, then the peripherals that have a layer or firmware. Section id: `fw-<firmware code>`, or `module-<module code>` for a module without firmware. A module with several firmware (the COMX-35 printer card: parallel, serial, F&M; the Superboard) has one section per firmware, titled "<module name> – <firmware name>", or only the firmware name when it starts with the module name; the first section carries the module description and layer.
4. **Colours** and 5. **Palettes**.

### Sub-sections of a firmware section

Always the same four, in this order; an empty one shows "None". A fifth, **Errors**, follows Commands when the firmware has errors or warnings (M25).

- **Description**: the first sentences of `firmware.description` (or of the module description and notes), then connection facts (connected to, requires, enables the dialect) and a small table (Range, Content) with the ROM range or memory map (one row per block, also for non-contiguous blocks; from the table `firmware_rom_area` of the firmware: position, CPU address, contents, file offsets). `firmware.notes` is never shown as a whole: what matters in it has to become structured data (entry points in Commands, memory map in the ROM table, messages in UI or General syntax).
- **UI**: one paragraph (prompt, line buffer, overflow effect), the table Key | Effect (key names only, no codes), one paragraph for the error effect. No other tables; the one-off tables of a layer are not shown.
- **General syntax**: what a line is (the description of the line grammar, or the parsing mode); table Values (Type | Form | Rule: radix, base marks, digits kept); table Special characters (only for firmware with `parse_mode`: reserved single-character literals of the commands, then ignored codes); table State (Name | Lifetime | Meaning); the matrix commands x state (R/W/RW); and the table "Calls that run no command" (Syntax | Result) when the firmware has accesses that end in an error, are not assigned or are unknown. The grammar tree and the rebuilt syntax are not on this page.
- **Commands**: table Command (evidence mark beside the name) | Syntax | Description (first sentences) | Action. The Syntax column never wraps and lists every way to run the command, one per line: `CARD` forms, then `CALL (@C040,n)`, then `CALL (@xxxx)`. The Action column appears when the firmware is not a MONITOR and some command has an action (several actions one under the other). A legend of the evidence marks follows. For a layer without firmware the rows are the forms of the layer's entries.
- **Errors** (only when the firmware has errors or warnings): the counts line, the table of errors (No. only if some has a number; Message, Meaning, Raised by), "Errors that cannot be trapped" if any, and the table "Warnings" (Message, Behaviour, Meaning, Raised by). Read from the rows of `error` with `firmware_id`; Raised by from `firmware_error_command` and `firmware_access.error_id`; code `firmware_errors()`, template `machine.html`.

Order of the commands of a firmware that has `firmware_access`: first the commands reached with CARD, by CARD number; then those reached with `CALL (@C040,n)` and not with CARD, by n; then those reached only with `CALL (@xxxx)`, by address; last the commands with no access, in their own order. Each command appears once, in the first group it qualifies for. Aliases (several accesses to one command) are therefore visible in the Syntax column; `v_firmware_alias` is only for queries.

### Colours and palettes

- Colours: one table per `color.group_name` (NULL = hardware colours; a named group, e.g. "CTONE tones", is a sub-table): index, colour with name and swatch, RGB, luminance (0.299 R + 0.587 G + 0.114 B, the period coefficients), notes. A set with more than 256 colours (`COLOR_TABLE_MAX`) shows only the rule of `color_space` (bits per channel, pattern, rule).
- Palettes: palettes fixed by the machine (`palette.scope = MACHINE`) are here, the others on the dialect page. The output and keyboard-echo palettes with the same selector (and the same `background_color_id`) are one table: one row per value of the selecting range (COLOR 1..12) or per SCREEN/CTONE pair; the swatch of the index chosen by that value is outlined; variants (`base_palette_id` + `attribute_id`) are extra columns "With <attribute>" of the base row; evidence per row. The palette that lists the colours usable as background (a command parameter) belongs to the entry of that command and is not shown here.
- Not on the page: Background and Color-attributes tables (they describe command parameters: entry pages), musical notes (dialect page; the table has semitone with sharps and flats, PAL and NTSC frequencies, deviation from equal temperament with A4 = 440 Hz, and the formula before it), Unicode coverage, hardware table states and the one-off tables of the machine (Diagnostics > Machine data).

## Actions page

Code: `templates/actions.html`, `static/actions.js`, `templates/_cover.html`. Wide layout; the actions x dialects table sits in a box with its own scroll, sticky header row and sticky first column; compact rows; groups (action groups) collapsible and closed at first; the category menu is the only filter and opens the group it chooses; a link `actions.html#CODE` opens the group and highlights the row; Expand all / Collapse all. Actions that no dialect implements are not listed. The cells link to the entries; a P mark is a procedure, an F mark a firmware command, `~` is partial coverage; a cell with only marks is not hatched. Links to firmware commands use `machines/<machine>.html#fw-<code>`.

## Not done

- The redesigned musical-notes table (PAL and NTSC columns, deviation from equal temperament, the formula before it; the panel "Musical notes" of the dialect page exists in its earlier form); descriptions of the SCREEN and CTONE parameters in their entries.
- Short hand-written `firmware.description` texts for several firmware (WozMon, ACI, ...): until they exist the page shows the first sentences of `notes`.
- The Superboard V1.2 firmware has 112 USB commands without accesses; they follow the others in their own order.
