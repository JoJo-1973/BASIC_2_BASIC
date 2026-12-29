---
owner: chat "Interfaccia web"
scope: the site generator: what build_site.py produces, the pages, the dialect-page bar, diagnostics, evidence marks, Markdown fields; not the machine page (machine-page.md) nor the colour and theme rules (design-rules.md)
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Site generator

Standing style rules and their automatic checks: `docs/STYLE_SITE.md`, `tests/site_rules.py`. History of the decisions: `docs/DECISIONS.md`.

## Build

- `build_site.py` reads `basic2basic.db` and writes `site/`, which is rebuilt on every run. The site opens with a double click on `site/index.html` (no server). Requires Jinja2 and Markdown (`python -m pip install jinja2 markdown`); Jinja2 alone, without Flask, because the site is reference only (the data are edited only in `data/*.py`, `schema.sql` and `base.sql`; Letos only consults).
- Templates are in `templates/` (base, index, machine, dialect, diagnostics, entry, actions, translator; `_evidence.html` holds the evidence-mark macro, `_cover.html` the cover of an action); CSS and JavaScript in `static/`. The addresses of the CSS and JS files end with `?v=<build time>` (`asset_version`) so the browser reloads them after every build.
- Rebuilding: the chats only edit files (`data/*.py`, `schema.sql`, scripts, templates, CSS). The editor runs `python build_site.py` when templates, CSS or `build_site.py` change, and `python rebuild_all.py` when data or schema change (database disconnected in Letos). A chat never rebuilds the real database or site by itself; it tests on a scratch copy and runs `python tests/site_rules.py`.

## Pages

- Machine index, then machine (`docs/site/machine-page.md`), dialect, entry.
- Dialect page: a bar of links to tables that open as overlay panels (also from the address, e.g. `#operators`): layers, keywords, operator precedence with associativity, data types, variable types, parameter types, errors, features, constructs, character codes, screen codes, keyboard codes, program in memory, loops and subroutines, tokens with no effect, punched-card codes, musical notes, procedures, one-off tables, and "All tables" with the state of every always-present table. Below the bar, always visible, the list of entries with a category menu (All, Statements, Functions, one item per operator class...) and a search box. The panels are in `docs/site/dialect-page-panels.md`.
- Entry page: forms with the rebuilt and highlighted syntax and the manual syntax (with a warning when they differ), parameters with their allowed values (limits of the statement, discrete values, reference table, missing line rule, error for a value not allowed), equivalents per action and the dialects that have none, keywords, examples, related entries, sources, a "Usage" line (Direct mode only / Programs only / Direct mode and programs / not known). Arrows and the keys left/right go to the previous and next entry of the dialect in the order of the dialect page (position `12 / 42`; one row per dialect when the entry belongs to several). Operators use names in file names (`**` is `star-star-31.html`).
- Entry addresses: `entries/<name>-<id>.html`. There are no keyword pages (user decision, 2026-12-13): a keyword leads to the entry of the same name; the "Used in" column of the keywords table of the dialect lists the entries that use it (from the tree nodes; by name for entries without a tree).
- Operator precedence comes from `syntax_form.precedence`; the entry page shows class and precedence of each form.
- Actions page and translator: `actions.html` is described in `machine-page.md` (same wide layout); `translator.html` has From / entry / To chosen in JavaScript with a shareable address (`#from=...&entry=...&to=...`).
- Search: top bar, JavaScript index `site/static/search_index.js` (generated) (entries, machines, dialects, actions, tokens such as `$99`, procedures, firmware commands); the `/` key jumps to the box.
- Character codes: a 16x16 grid per character set of the dialect's machines (`v_character`), drawn in the browser from the glyph bitmaps with one scale for both axes (8x8 and 5x7 at 3 pixels per glyph pixel, 8x16 at 2); unused codes dimmed, tokens show the keyword, control codes their name. The tooltip shows the code point as `U+2588`, never the character (a visitor's fonts may lack it).

## Markdown in the texts

Long free-text fields (`notes`, `description`, `difference_notes`, and the descriptions and notes of forms, parameters, examples, features and table states) are Markdown: real line breaks, `1.` and `-` lists, tables with the `|---|` row, `inline code` for BASIC code and formulas (an unquoted `*` can become italics), bold only where needed, a blank line between paragraphs, no raw HTML (shown as text). Short fields (`name`, `title`, `code`, `message`, keyword `text`, values) are plain text. Filters: `md` (paragraphs, lists, tables), `mdi` (cells and sentences, no `<p>` around one paragraph), `readable` (descriptions: a bold label opening a paragraph becomes a heading, long paragraphs are cut at the end of a sentence, long semicolon enumerations become lists), `compact` (first sentences only). Without the markdown library the texts appear as plain text with line breaks.

## Diagnostics page

One per dialect, `dialects/<CODE>-diagnostics.html`, linked from the dialect bar with the number of open items. A summary with the count of each section, then the sections, each listing rows with links to the entry or the panel; an empty section says "Nothing left". Built by `diagnostics_context()` with `templates/diagnostics.html`.

1. Open questions: `open_question` with `resolved = 0` for the layers and machines of the dialect.
2. Examples: `verified = 0`; entries without examples.
3. Errors: `v_entry_error` rows with `verified = 0`, grouped by entry; dialect errors (`v_dialect_error`) that no entry uses.
4. Syntax: forms whose manual syntax differs from the rebuilt one; forms without `original_syntax`.
5. Evidence: for `parameter`, `parameter_limit`, `allowed_value`, `syntax_form`, `character_code`, `variable_layout_field`, `program_layout_field`, `memory_area`, the counts by MANUAL / INFERRED / NULL / TESTED and the rows not TESTED (INFERRED first and more evident; character codes as ranges).
6. Features: `v_dialect_feature_all` answers missing or not verified.
7. Tables: `table_status` TO_DO or PARTIAL for the layers and machines; table kinds without any state.
8. Gaps: parameters without description, forms without actions, keywords without a token, variable types with `max_name_length` or `significant_chars` NULL, memory areas with `prologue` or `epilogue` NULL, entries with `usage_mode` NULL (by category), firmware commands without a tree, value types without notes, states without lifetime, firmware without `parse_mode` (when `syntax_node.firmware_command_id` exists).
9. Machine data (`#machine-data`): Unicode coverage of the character sets, state of the hardware tables, colour attributes, the one-off tables of the machines.

## Evidence marks

Macro `ev_mark` (`templates/_evidence.html`): `I` full red = INFERRED, `M` outlined = MANUAL, a small check = TESTED, nothing = unknown; the tooltip explains it. Entry page: beside the parameter name, each limit and allowed value, and the returned range. Dialect page: an "Ev." column in the memory tables, the mark after the before/after of each memory area, a corner on the cells of the character-code grid that are not TESTED (faint for MANUAL, stronger for INFERRED). Machine page: the mark beside the command name and per row of the colour and palette tables; no Ev. column there.

## Other site rules

- A token that exists but does nothing (`SYS_NO_EFFECT`) is never an equivalence: it is left out of the action cover, of "No equivalent in" and of the translator; the entry shows its note under "Effect"; the dialect page has the panel "Tokens with no effect".
- The ASCII control names (`ascii_control`, on `code & $7F`) appear as the label of control cells and as a small label under other codes only for machines whose `char_encoding` is ASCII or ASCII_BIT7.
- Every table is optional: without the table or column in the database the page is as before.
- Screen codes (A61) draw the phases of flashing in the popup, the COLOR attribute as the colour of the glyph and the circle of `glyph.verified` (read when the column exists); the popups of double height and width (normal and doubled), of contiguous and separated mosaics, and the mosaic and colour drawing of the MC6847 semigraphics are not drawn yet: the schema has no data for them (no variant attribute, no colour of the code).
- Primary and secondary codes (A62): `screen_code.primary_character_code` when set, else the rule of A62 applied to the key rows (`pick_primary` in `build_site.py`); the Diagnostics table lists the codes to settle.
- Not drawn yet, until the rows exist: the glyphs of a `charset` of variant kind ATTRIBUTE (SAA5050 mosaics), side by side with the base glyph in the popup, and the printing in a STATE mode (PETSCII RVS ON) in the line Printed by.
- Keyboard codes (rule A63): View menu with the hardware view first (scan code large, matrix X,Y small, "no code" style), circles in the cells and the popup lines, drawing line (`layout_evidence`/`layout_notes`), Keys-without-a-drawing table with Hardware and Ev. columns. Reads the table `keyboard_no_key`, `keyboard.hw_code_format` and `keyboard.hw_xy_notes` (schema of 2026-12-29; rebuild needed). Release and repeat events are not described (user decision). Not tested in a browser; scratch build of Apple-1 and ZX80 pages passes `check_keyboard_hardware`.
- Token codes (rule A64): popup per cell (one block per use, Also, notes, sources), reliability circles, x n top right, no tooltip. Scratch build of Apple-1 C and COMX-35 V1.04 passes `check_token_popups`; not tested in a browser.
- Memory panels (rule A65): map of the areas from the pointers (open limits, gaps, unknown position), pointer addresses in hex and decimal, source chips on pointers, layout fields and structures. Scratch build of ZX80, Apple-1 C, Altair 2.0 and FX-700P passes `check_memory_map`; not tested in a browser.
