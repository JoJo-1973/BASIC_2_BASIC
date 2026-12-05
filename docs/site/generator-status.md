---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Site generator status; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Site generator status

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 12,13; phase 3 consolidates -->

### Generator status (chat "Web interface")

- `build_site.py` reads the database and writes `site/` (the folder is rebuilt on every run). It opens with a double click on `site/index.html`: no server needed. Requires Jinja2 and Markdown (`python -m pip install jinja2 markdown`).
- Uses Jinja2 alone, without Flask: enough for a reference-only site.
- The addresses of the CSS and JS files end with `?v=<build time>` (`asset_version`), so the browser loads them again after every build instead of using an old copy from its cache.
- **Rebuilding** (decision): Claude only edits the files (`data/*.py`, `schema.sql`, scripts, templates, CSS) and does not rebuild the database or the site, to save tokens; the editor runs `python build_site.py` (templates, CSS, `build_site.py` changed) or `python rebuild_all.py` (data or schema changed). `PROJECT.md` is updated immediately after every change.
- Templates in `templates/` (base, index, machine, dialect, diagnostics, entry, keyword, actions, translator; `_evidence.html` holds the evidence mark macro), CSS and JavaScript in `static/`.
- Pages: machine index → machine → dialect (layer stack, entries by category, keywords with the tokens on each machine, types, errors, features, constructs) → entry (forms, rebuilt and highlighted syntax, manual syntax with a warning if different, parameters with their allowed values (column "Allowed values": limits of the statement, discrete values, reference table, missing line rule, error for a value not allowed), equivalents per action with the dialects that have none, keywords, examples, related entries, sources).
- `actions.html`: actions × dialects table, with two menus: **dialect** (All / one: only the actions that dialect implements and its column remain) and **category** (action group: All, Comparisons, Flow control…). Actions that no dialect implements are not shown. `translator.html`: From / entry / To chosen in JavaScript, with a shareable address (`#from=…&entry=…&to=…`).
- Search in the top bar with a JavaScript index (`static/search_index.js`): entries, machines, dialects, actions and tokens (`$99`). The `/` key jumps to the search box.
- Dialect page: at the top a bar of links to the tables (layers, keywords, operator precedence with associativity, data types, variable types, parameter types, errors, features, constructs, **character codes**, one-off tables, and **All tables** with the state of every always-present table), which open as overlay panels (also from the address, e.g. `#operators`). Below, always visible, the list of entries with a category menu (All, Statements, Functions, Operators…) and a search box.
- Operator precedence from the column `syntax_form.precedence`; the entry page shows the precedence of each form. Operator descriptions do not repeat it.
- Keywords: each keyword has a page (`keywords/<text>-<id>.html`, symbols with names: `quote-1`, `semicolon-4`) with tokens, abbreviations and all the entries that use it in their syntax (from the tree nodes; for entries without a tree, from the name). It is reached from the keywords panel, the entry page and the search.
- Operators: in the entry list they are divided by class (`operator_class`), and the Category menu has an item for each class. The entry page shows class and precedence of each form.
- Character codes: 16×16 grid for each character set of the dialect's machines (`v_character`), drawn in the browser from the glyph bitmaps (inverted when the screen code says so), in their own proportions whatever the size of the set (one scale for both axes: 8×8 and 5×7 at 3 screen pixels per glyph pixel, 8×16 at 2); unused codes are dimmed, tokens show the keyword, control codes their name. The machine page shows the attributes, its one-off tables and the state of the hardware tables. The tooltip shows the Unicode code point (`U+2588`), not the character, which may be missing from the visitor's fonts.
- **Markdown in the texts** (decision): long free-text fields (`notes`, `description`, `difference_notes`, and the descriptions and notes of forms, parameters, examples, features and table states) are written in Markdown: real line breaks, numbered lists (`1.`), bulleted lists (`-`), tables (`| a | b |` with the `|---|---|` row), `inline code` for BASIC code and formulas (an unquoted `*` can turn into italics), **bold** only where needed; a blank line separates paragraphs; no raw HTML (it is shown as text). Short fields (`name`, `title`, `code`, `message`, keyword `text`, values) stay plain text. The site renders them with the filters `md` (paragraphs, lists, tables) and `mdi` (table cells and sentences: no `<p>` around a single paragraph); without the markdown library the texts are shown as plain text with line breaks.
- **Diagnostics page** (decision): one per dialect, `dialects/<CODE>-diagnostics.html`, linked from the bar of the dialect page ("Diagnostics", with the number of open items). A summary with the count of each section, then the sections, each listing its rows with links to the entry or to the dialect's panel; empty sections say "Nothing left":
  1. *Open questions*: `open_question` with `resolved` = 0, for the dialect's layers and machines;
  2. *Examples*: examples with `verified` = 0; entries of the dialect without examples;
  3. *Errors*: rows of `v_entry_error` with `verified` = 0, grouped by entry (rule, detail, cause); errors of the dialect (`v_dialect_error`) that no entry uses;
  4. *Syntax*: forms whose manual syntax differs from the rebuilt one (same comparison as the "differs from the rebuilt syntax" tag); forms without `original_syntax`;
  5. *Evidence*: for `parameter`, `parameter_limit`, `allowed_value`, `syntax_form`, `character_code`, `variable_layout_field`, `program_layout_field`, `memory_area`, the counts by MANUAL / INFERRED / NULL / TESTED and the rows not TESTED (INFERRED first and highlighted more than MANUAL; character codes as ranges of codes);
  6. *Features*: `v_dialect_feature_all` answers missing (`feature_id` NULL) or not verified;
  7. *Tables*: `table_status` TO_DO or PARTIAL for the dialect's layers and machines, and table kinds without any state;
  8. *Gaps*: parameters without description, forms without actions (`form_action`), keywords without a token, variable types with `max_name_length` or `significant_chars` NULL, memory areas with `prologue` or `epilogue` NULL, entries with `usage_mode` NULL (grouped by category).
  Built by `diagnostics_context()` in `build_site.py` with the template `templates/diagnostics.html`.
- **Usage mode on the site**: the entry page has a "Usage" line (Direct mode only / Programs only / Direct mode and programs / *not known* for NULL); in the dialect's entry list a dashed tag "direct only" or "program only" (nothing for BOTH or NULL). With the COMMAND category gone, the category menu no longer has "Direct commands" (empty categories are never listed).
- **Evidence marks** (decision): the entry and dialect pages show the evidence next to the facts, with the macro `ev_mark` (`templates/_evidence.html`): `I` full red = INFERRED, `M` outlined = MANUAL, a small ✓ = TESTED, nothing = NULL; the tooltip explains it. Entry page: next to the parameter name (`parameter.evidence`), each limit and allowed value in "Allowed values", and the returned range (`syntax_form.evidence`). Dialect page: an "Ev." column in the memory tables (variables, program), the mark after the before/after of each memory area, and in the character codes grid a corner on the cells not TESTED (faint for MANUAL, stronger for INFERRED), with the evidence in the tooltip and in the legend.
- Entry pages: arrows at the top and bottom to go to the previous and next entry of the dialect, in the order of the dialect page (by category; operators by class, each entry once), with the position (`12 / 42`); one row per dialect when the entry belongs to several. The ← and → keys follow the first row.
- Entry addresses: `entries/<name>-<id>.html`; operators use names instead of symbols (`**` → `star-star-31.html`, `<` → `lt-38.html`).
