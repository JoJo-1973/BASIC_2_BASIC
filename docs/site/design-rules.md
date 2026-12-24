---
owner: chat "Interfaccia web"
scope: design rules shared by every page: principles, notes in tables, colour in character sets, base marks and internal tokens, themes, favicon
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Site design rules

The numbered standing rules and their checks are in `docs/STYLE_SITE.md` and `tests/site_rules.py`; this file explains the shared mechanisms. Page by page: `docs/site/machine-page.md`, `docs/site/generator-status.md`, `docs/site/dialect-page-panels.md`.

## Principles

- The site is a reference work: information is clear, readable and standardized. The same kind of information has the same form in every dialect and every machine (never a glyph grid in one dialect and a table in another).
- Long pages use collapsible sections (`<details>`, "Expand all" / "Collapse all", initially collapsed).
- No section, button, column or table is added without agreement; no "More" toggle or collapsed text in descriptions.

## Notes in tables

One criterion for every table of the site, implemented by `note_plan()` in `build_site.py`:
- a note that holds for a whole column is a numbered reference in the column header (e.g. "RGB", "Luminance", "With BRIGHT"), with its text under the table;
- a note for one row is written short in the Notes column of that row;
- a note shared by some rows: if it concerns few rows (about a quarter or fewer: `NOTE_SHARE = 0.25`, an estimate, not a precise threshold) it is written in the Notes column of each of them; if it concerns more, it is a numbered reference in the Notes column with the text under the table;
- a table with fewer than 5 rows (`NOTE_MIN_ROWS`) keeps all its notes in the table, except a column note, which stays a reference in the header.

## Colour in character sets

- A glyph is drawn in colour only for a character set with `color_mode` row_bits or glyph AND a `default_palette_id` whose entries have an RGB; `none` and `cell` stay monochrome. row_bits: per row byte, the index is the bits `color_bits`, the dots are the bits `dot_bits` (leftmost pixel = highest dot bit), the dot colour is `palette_entry[index]`, the background is not drawn; glyph: `glyph.color_id` gives one RGB for the whole glyph. The drawing is in `static/dialect.js` (table attributes `data-dot-hi/lo`, `data-color-hi/lo`, `data-palette`; canvas `data-color`) and applies to the character table, the screen codes and the keyboard grids.
- Coloured glyphs sit on a neutral grey background (`#808080`) because white glyphs vanish on the white cell; the legend says so. The legend under the table lists palette, indexes, colours, role and evidence, with a note when an RGB has `rgb_source` DERIVED (a convention, not a measure). CTONE is not drawn (inferred).
- A set with `base_charset_id` shows "based on <set>: N different glyphs" in its title (N = rows of `glyph` of the set), outlines its own glyphs and offers "only the glyphs that differ from the base set". A machine's set with no character codes in the dialect is drawn from glyph numbers (code = glyph number; gaps are unused cells). The side-by-side table of the revisions of a set was removed (2026-12-24); a set with a base set opens with only the glyphs that differ from it.
- row_bits sets: the cell is as wide as the dot bits (COMX 6x9, not 8x9); the colours are those of the default palette of the set (no palette menu: the glyph stores indices; the other palettes are on the machine page), and the rows that an NTSC display does not show (sets taller than 8) are dimmed, with a note under the table (rule A39 in `docs/site/style-dialect-panels-codes.md`). The table is drawn in the browser; nothing is regenerated.
- Unicode: the popup of a glyph with `no_unicode = 1` says "no Unicode equivalent" followed by its notes, and shows the private code point `U+Fxxxx` and its name (`unicode_pua`, `pua_name`) with the remark "project private-use code point, not a Unicode character"; the character itself is never drawn. The coverage table is in Diagnostics > Machine data. Rules of the data: `docs/schema/unicode.md`.

## Base marks and internal tokens

- Dialect page, Data types panel: "Constants in other bases" for every parameter type of the dialect that has base marks (`#digits`, `@digits`, `\digits\`): optional or required, base, digits, bits, the internal token it is stored as (link to the Token codes panel), the error for an invalid digit, evidence. Firmware value types show the same fields.
- Internal tokens (`internal_token` through `v_dialect_internal_token`) fill the free cells of the Token codes grid (italic name, own style, legend) and are listed under the grid of each machine (byte, name, role, what follows, notes, evidence); a token with no machine applies to every machine of the dialect; only one-byte values are placed in the grid.

## Themes

Three colour themes, each in light and dark: `amber` (cream paper, amber and brown bar; default), `red` (red bar, cyan keywords), `green` (phosphor green on a near-black bar). `static/style.css` defines every colour as a variable per `:root[data-theme][data-mode]` (`--bar`, `--bar-text`, `--bar-hi`, `--code-bg/fg`, `--code-out-bg/fg`, `--backdrop`, ...). `static/theme.js` (in the `<head>`, no flash) sets `data-theme` and `data-mode` on `<html>`; two selects in the top bar (`#theme-select`, `#mode-select`: Auto / Light / Dark, Auto follows the system) keep the choice in `localStorage` (keys `b2b-theme`, `b2b-mode`, in try/catch; without storage or JavaScript: amber, light). To add a theme: its two blocks in `style.css`, its name in `THEMES` in `theme.js`, an `<option>` in `templates/base.html`. Not themed on purpose: the grey of the glyph tables (`dialect.js`) and the print styles.

## Favicon

A pixel-art BASIC prompt (amber `>` with a green cursor on near black, 16x16, rounded corners): `static/favicon.svg` and `static/favicon.ico` (16, 32, 48 pixels, nearest neighbour), generated by `tools/site/make_favicon.py` (run from the project folder; needs Pillow) and linked in `templates/base.html` with `{{ root }}static/...`. To change it, edit the script, run it, then `python build_site.py`.
