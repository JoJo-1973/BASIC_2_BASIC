---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Site: machine page, actions page, firmware of expansion cards; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Site: machine page, actions page, firmware of expansion cards

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 123,124,125,126,127,128,129,130,131,132,133,134,135,136,137; phase 3 consolidates -->

### COMX-35 palettes in the machine page: decisions (2026-12-05)

Mock-ups on real data (Apple-1, COMX-35) done; nothing changed in the site yet. Machine page, decisions from them: UI of a firmware does not show key codes (key names only; Apple-1 `_` is the rubout key: it erases the previous character, the underscore stays on screen); reserved and ignored characters go in a small table of their own in General syntax; the "Line" node is grammar, not a command (General syntax, not the Commands table); the Background table (command SCREEN) and the Color attributes table (command CTONE) are not shown in the machine page: they describe command parameters and belong to the entries of those commands. Palettes: ONE table for computer output and keyboard echo: 12 rows (COLOR 1 to 12), then one row for each SCREEN background with CTONE 1 (8 rows: SCREEN 1 black to 8 white); 10 columns: Selected by, 4 colours of the output, 4 colours of the keyboard echo, Notes; the swatch of the index used by the text written after COLOR X, (X-1) mod 4, is outlined (inferred). Colour tone colours (CTONE) go in a sub-section of Colors, apart from the 8 hardware colours. Agreed with the COMX-35 chat: CTONE palettes are not variants (no base_palette_id/attribute_id): one palette per background and context, scope MACHINE; black-background palettes added in the data (grey levels observed on the Emma screenshots: complement of the white background); evidence shown per row. Requested to the database chat: `palette.background_color_id` (the background a palette depends on; NULL = none) and `color.group_name` (NULL = main group; 'CTONE tones' for the 42 derived colours): the site will read them directly and will not parse `selector`, nor use rgb_source or the colour code to group. Status: waiting for the database chat.

## Machine page: firmware of expansion cards (decisions 05/12/2026)

Mock-ups done for COMX-35 DOS, 80-column board, expansion box, printer card, SuperBoard (no site change yet).
- Every firmware section has the same sub-sections: Description, UI, General syntax, Commands. An empty sub-section shows the fixed text "None".
- Order of the firmware sections: system monitor/OS first, then the expansion cards (hardware modules), then the peripherals they connect (logical order: cards exist to connect peripherals).
- Command tables: no Action column for system monitors; Action column for module/peripheral firmware only when its commands map to actions. Several actions of one command are listed one under the other.
- Each module section links to the dialect it enables ("Enables the dialect ... with ...").
- Extra tables (serial parameters, keyword-mode keys) stay in UI / General syntax.
- Note on dependencies between modules (e.g. CARD Q needs the expansion box) in the module's own section, for every module/peripheral.
- Database news (schema md5 4f42ceb8d334089518fee440a796e587): hardware_module, machine_hardware_module, layer_relation, layer.hardware_module_id, dialect_layer.presence, machine_peripheral.hardware_module_id, v_machine_module, v_dialect_conditional_item; firmware.machine_id can be NULL. The machine page must read modules from v_machine_module; items of OPTIONAL layers are marked "requires <module>". To do when the machine page is implemented; build_site.py must not index d.machines[firmware.machine_id] without a NULL check.

- Confirmed by the database chat (schema md5 4f42ceb8...): palette.background_color_id (FK to color of the same machine; NULL = palette independent of the background; background palettes are NOT variants) and color.group_name (NULL = main hardware colours; 'CTONE tones' for the 42 derived COMX-35 colours). Read directly from palette and color, no new views. Values are filled by the COMX-35 chat. No dependency left for the machine-page redesign.

- Dartmouth chat, 2026-12-05 (schema news from the database chat): machine page facts entered in data/dartmouth.py for the three machines (GE-225, GE-235, GE-635): video_kind = TELEPRINTER, video_graphics = TEXT_ONLY, video_provided = EXPANSION (Teletype Model 33/35 on a separate unit); sound_kind left NULL (sources silent); machine_peripheral: one row, GE-235 PRINTER EXPANSION (high-speed printer of Card BASIC, [2] p. 50); disk, paper tape and card reader not entered (not checked). Hardware modules: none for Dartmouth (the Datanet-30 is a second computer, its commands are firmware of the machine); dialect rows untouched. The generated SQL loads on schema.sql + base.sql in memory; dartmouth.sql not regenerated: needs `python rebuild_all.py`.

## Work order: Actions page and Machines page (05/12/2026)

Decision: ROM range or memory map of module firmware goes in a small dedicated table inside Description (columns Range, Content; one row per block, also for non-contiguous blocks). Shown only when the data exists. Dartmouth, FX-700P, Altair and ZX80 are checked by the user directly on the site.
Steps (each ends with a scratch build; the user runs build_site.py / rebuild_all.py):
1. Shared parts: collapsible sections (<details>, initially closed), Expand all / Collapse all, sticky header row and first column CSS, wide layout, note criterion helper (NOTE_SHARE = 0.25, NOTE_MIN_ROWS = 5), evidence marks per row.
2. Actions page (mock-up approved).
3. Machine page: Basic information (always open: maker, year, CPU, video, sound, peripherals), dialect list, firmware sections in the order system, expansion units/cards (from v_machine_module, slot order, header with slot and host), peripherals; fixed sub-sections Description / UI / General syntax / Commands; colours, palettes, musical notes; Unicode coverage, hardware tables and custom tables moved to Diagnostics. NULL guard on firmware.machine_id.
4. Test on Apple I and COMX-35, then the user's own checks. Dialect page comes after (next prompts).

## Actions page and Machines page: implemented (05/12/2026, to build with `python build_site.py`)

Files: build_site.py, templates/{base,actions,machine,diagnostics,_cover}.html, static/{style.css,actions.js,sections.js}. Tested on the scratch copy only.
- Common: `main` class block (`wide` for Actions, `medium` for Machines); `static/sections.js` opens the sections that contain a link target, Expand all / Collapse all; empty anchor `#firmware` opens the first firmware section; firmware sections have id `fw-<firmware code>`, modules without firmware `module-<module code>`.
- Actions page: wide layout, compact rows, inner scroll box with sticky header row and first column, groups closed at first, category filter opens its group, `#CODE` opens the group and highlights the row, Expand all / Collapse all.
- Machine page: BASIC information (always open: manufacturer, year, CPU, video, sound, peripherals), Dialects (with link to Diagnostics > Machine data), firmware sections (system: MONITOR, OPERATING_SYSTEM, LOADER, other; then modules from v_machine_module: units, cards, cartridges, ROM replacements, in slot order; external/built-in devices only if they have a layer or firmware), each with Description / UI / General syntax / Commands ("None" when empty), Colours, Palettes.
- Description holds the ROM table (ROM range split into blocks, `rom_rows()`), connection (host, requires from layer_relation, dialects that enable the layer). UI holds the custom tables of the module's layer (data have no finer classification).
- Commands: firmware commands, or the forms of the entries of the module layer. Action column only when some command has an action and the firmware is not a MONITOR.
- Colours: one table per `color.group_name`; luminance 0.299/0.587/0.114; sentences common to all rows go to the column headers (Colour / RGB) as numbered notes; colour spaces above COLOR_TABLE_MAX = 256 colours show their rule instead of the table.
- Palettes: output and keyboard-echo palettes with the same selector (and background colour) in one table (rows: one per value of the range, e.g. COLOR 1..12, or per SCREEN/CTONE pair; outlined swatch = index selected by the value); background-parameter palette (the one that lists the colours used by background_color_id) not shown here (belongs to the SCREEN entry); other palettes one by one, with variants (base_palette_id) as "With <attribute>" columns.
- Notes: `note_plan()` with NOTE_SHARE = 0.25 and NOTE_MIN_ROWS = 5; a note identical on all rows goes above the table.
- Moved to Diagnostics (section "Machine data" of each dialect): Unicode coverage, hardware table states, one-off machine tables, colour attributes. Musical notes stay in the dialect page (to discuss).
- Not done: musical notes table, SCREEN/CTONE parameter descriptions in the entries (dialect-page phase).

## Machine page: standard form of the sub-sections (fix after the user's review, 05/12/2026)

The first implementation did not follow the approved mock-up. Now (build_site.py: firmware_view(), lead_rest(), md_readable(); templates/machine.html):
- Descriptions go through the `readable` filter: a bold label opening a paragraph becomes a heading, long paragraphs are cut at the end of sentences, long semicolon enumerations become bullet lists, line length 74ch.
- UI: one paragraph (prompt and buffer/overflow text), table Key | Effect (no key codes), one paragraph with the effect of an error.
- General syntax: what a line is (description of the line grammar, or the parsing mode), table Values (Type | Form | Rule, built from radix, marks, digits_kept), table Special characters (Character | Role: reserved = single-character literals of the commands, then the ignored codes), table State (Name | Lifetime | Meaning), matrix commands/state; the grammar tree and "As written" only in a collapsed "Grammar of the line".
- Commands: table Command (evidence mark beside the name) | Syntax (as written, plain) | Description (first sentence(s), the rest under "more") | Action (not for MONITOR); legend of the marks below. No Ev. column, no rebuilt-syntax boxes (differences between rebuilt and written syntax belong to Diagnostics).
- Data gaps for the mock-up texts: the short hand-written texts of the mock-up are not in the database; the page shows the first sentences of the database texts.

- No "Grammar of the line" section on the machine page (removed on the user's request; never add sections that were not agreed). Descriptions in the firmware/module sections are compact: first sentence(s) visible, the rest under "More".
- A preview folder `_preview/` was built in the project folder to try to open it in the browser pane (the pane rejects file paths): delete it.

- Machine page review (05/12/2026): no "More"/collapsed text anywhere in descriptions or command tables; module/firmware Description shows only the first sentences of the description (the rest of firmware.notes is not shown on the machine page: to decide where it goes); descriptions use the full width (machine page has no max width); syntax column of command tables never wraps (nowrap); command description cell shows the first sentence(s) only.

- Machine page, module sections (05/12/2026): the one-off tables of a module layer are NOT shown (no "UI" tables of RAM addresses, messages, examples...); exceptions: a table titled "Layout of ..." fills the memory-map table in Description, and the tables in COMMAND_TABLES (COMX35_PRINTER_CALLS, COMX35_PRINTER_PROGRAMS) are rows of Commands. Better fix in the database: the printer card should have a firmware sheet with real commands, like the thermal printer card. "Special characters" (reserved) only for firmware that reads a typed line (parse_mode set).
