---
owner: chat "Interfaccia web"
scope: standing style rules A53-A57 of the panels of the codes: control code names, reliability and genealogy marks, reference locators, sources from fact_source
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules A53-A57 of the panels of the codes (owner: chat "Interfaccia web")

## A53 — Names of the control codes (user decision 2026-12-27, mockup with PETSCII)

- The cell of a control code in the Character codes grid shows the SHORT designation that the machine itself uses (keycap, manual table): WHT, CRSR ↓, RVS ON, HOME, DEL, RETURN. The full name (White, Cursor down) is shown in the popup and in the Control codes panel; what the code does goes in `action`, never in the name (G15).
- Spelling: exactly as the source writes it (case, arrows, symbols), one way for the whole machine; the site never changes the case. The same key or function gets the same designation in every code and layer of a machine (RETURN, not RETURN here and "Carriage return" there).
- No designation in the source: on machines whose encoding is ASCII (ASCII, ASCII_BIT7) the cell shows the standard ASCII abbreviation (NUL, EOT, DC1); on any other machine it shows "?" and the gap is reported to the owner. The site does not invent a descriptive label.
- Two codes of a machine must not share a designation unless the source does (the popup tells them apart by the code).
- Data status: the table has only `character_code.name`. The short designation goes there; the full name needs a new column (asked of Organizzazione). Until it exists the popup shows only `name`.

### A53, final form (user decision 2026-12-27, third mockup; replaces the two paragraphs above)

Cell of a control code in the Character codes grid, in this order:
1. the designation of the source: the short one as on the key or in the manual (WHT, RETURN, BELL), or, when the source has no official short one, its long name; written as the source writes it;
2. a fallback name, by the naming convention of the dialect: ASCII_ABBREVIATION (standard ASCII abbreviation: EOT, DC1), CONTROL_LETTER (codes 1-26 are CTRL + A..Z) or NONE; a dialect that does not state it uses the ASCII abbreviation on machines with an ASCII encoding. Shown in grey italic: it is not from the source;
3. the text "unnamed".

Panel Control codes: ONLY the codes that have an action AND a name from the source (case 1): columns Code, Short name (only when some row has one), Long name, then the existing ones (Mode, Action, Typed as, Notes, Layer, Ev.). Data: `character_code.name` is the short designation or, lacking one, the long name; `character_code.full_name` is the long name that goes with a short one. The keys that type the code are in "Typed as", not in the name (G15). The convention travels with the dialect: column `layer.control_name_fallback` (closed list above, NULL = not stated).

## A54 — Reliability mark: letter in a circle (user decision 2026-12-27, mockup; replaces the shapes and the tick of A48)

The mark is the letter of the evidence, M (manual), I (inferred) or T (tested), in a circle: EMPTY when `verified` is 0, FILLED when it is 1. One colour for the three letters (no scale between them, D-0423). NULL evidence: no mark. A verified row with no evidence is a data anomaly: it is drawn as a filled circle with a tick, and a test lists such rows. The popup gives the definition of the letter, and for a filled circle also the sentence on "verified"; the details of the evidence (emulator, date) are not shown on the site. In the grids of the character, screen and keyboard codes the mark sits in the bottom left corner of the cell and a tested, not verified code has none (tested is the usual case there). Punched-card grids keep their corner triangles.

## A55 — Marks of the genealogy (user decision 2026-12-27, option A)

The lineage pages keep the axis of Tassonomia (status of nodes, edges and relations) and draw it with the same circle as the reliability marks (A54): `?` = not yet read on a source (status UNVERIFIED), `!` in the warning colour = in doubt (DOUBT); no mark = read on a source (VERIFIED). Terminology: the site never says "verified" or "unverified" for the genealogy, because "verified" means "checked by the editor" everywhere else (the `verified` column, set only by the user): it says "read on a source", "not yet read on a source", "in doubt". A click on a mark opens the definition and a link to the section "Marks of the genealogy" of reliability.html (`GENEALOGY_TEXT` in build_site.py, keys N and D of static/evidence_defs.js).

## A56 — Reference with a locator in a text

`REF_MARK` and `SOURCE_PAREN` in build_site.py read the whole grammar of docs/schema/source-references.md: `[N]` followed by a locator of parts joined by "; " (`p. 5`, `pp. 5-7, 9`, `p. A-3`, `ch.`, `sec.`, `App.`, `Tab.`, `Fig.`, `Pt.`, `Sh.`, `Col.`, `Fn.`, `Ex.`, `Ln.` with a label such as 4.2, A.2 or B, `@ $1F3-$1F9`); the old forms (`p 5`, `ch 3`, `sect 4`, `§ 4.1`) and the form with no locator stay valid. The tip of the reference shows the locator as written. Several references one after the other are each a mark. A new abbreviation needs its full stop, so that a word such as "Column" or "Example" after a reference is not read as a locator.

## A57 — Sources from fact_source (user decision 2026-12-27, mockup)

The site reads the sources of a row from `fact_source` (join by `table_name` + `row_id`, or `row_key` for composite keys). A row may have several sources; the site tolerates an empty table.

- Glyph popups (character, screen, keyboard key): a "Sources" line with one reference chip per distinct source, `[N]` with N the rank in the references list; the tooltip gives title, author, year and `page` / `location` (`place_text`). A character popup merges the rows of `character_code`, `screen_code` and `glyph`; a key popup uses `key_code`. Repeated (source, place) pairs are shown once.
- Control codes table: the same chips follow the Action text.
- Phase 1 covers these three places; the other tables follow the same pattern. The old source columns stay in use until `v_fact_source_legacy_diff` is empty in the real database.

The sources of entries, syntax forms, examples, procedures, firmware commands, palettes and editor rows are read from `fact_source` only (the old `source_id`/`page`/`location` columns and `entry_source` are not read); several sources of one row: the first by list number is shown in the row, all are listed on the entry page. A page and a location with the same text are shown once.

The same chips (`fact_chips(table, id)`) follow the notes of the tables Variable types (`variable_kind`) and Parameter types (`parameter_kind`) of the dialect page; a table gets them when its rows have a `fact_source` table name of their own.

Rules A58-A60 and A63-A64 (keyboards, card codes, syntax difference, hardware view, tokens) are in `docs/site/style-dialect-panels-codes-4.md`; A61-A62 (screen codes, primary and secondary codes) in `docs/site/style-dialect-panels-screen-codes.md`.

## A74 — Marks of the links to the actions; long name in the popup (user decision 2026-12-29, mockup with PRINT, ACI, ASR-33)

- Entry page, section of the equivalent actions: the circle of `form_action.evidence` (A54) follows the name of the action, before the tag "partial" and the note. The machine page, column Action of the firmware commands (also the statements listed there): the circle of `firmware_command_action.evidence` (or of `form_action`) follows each action code. It is the evidence of the link between the command and the action, apart from that of the command; NULL evidence: no mark.
- Popup of a code of the Character codes grid: the row "Long name" (`character_code.full_name`) comes first in the list, only when it differs from the name shown under the title. Test `check_action_marks`.
