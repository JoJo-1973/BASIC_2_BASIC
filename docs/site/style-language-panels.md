---
owner: chat "Interfaccia web"
scope: standing style rules of the Language group of the dialect page (Layers, Features, Keywords, Operators, Data types, Variable types, Parameter types, Errors): circles of reliability, sources, popups
status: stable
last_review: 2026-12-29
cap: 15 KB
---

# Style rules of the Language panels (owner: chat "Interfaccia web")

## A67 — Layers: gap "missing", circle and sources when the layer has them (user decision 2026-12-29, mockup)

- A value of the Layers panel that is not entered (the year; the developers of a layer that is not the core) is the gap `missing`, not the tag "to verify" (which says that a value is not yet checked). Test `check_layers_gaps` (the structure of the panel is checked by `check_layers_panel`, A33).
- The circle of reliability (A54) and the source chips (A57) follow the name of the layer, as in the other panels. The table `layer` has no `evidence`, `verified` or `fact_source` rows yet (requested from Organizzazione, 2026-12-29): until it has them the site shows nothing there. The producer and the developers come from the genealogy and keep their own sources.

## A68 — Summary line of the large tables (user decision 2026-12-29, mockup)

A large table of facts opens with a summary line under its introduction: the circles M, T and I (A54) with the number of rows of each evidence (a letter with no row is left out), a bar, then "verified n of m (p %)", where m is the number of rows that are entered and n those with a filled circle. It replaces the count "n to verify" of the introduction (the rows keep their own circle; the tag "to verify" beside the value is dropped, an empty circle already says it). Macro `ev_summary` in `templates/_evidence.html`, data from `ev_summary()` in `build_site.py`. Today only the panel Features has it; the other large tables (Keywords, Errors, Data types, tokens) get the same line when their rows are redrawn. Test `check_ev_summary`.

## A69 — Keywords: circle, sources and popup on the row (user decision 2026-12-29, mockup)

- The panel opens with the summary line (A68) under "n keywords". After each keyword come the circle (A54) and the source chips (A57, from `fact_source`, as `[n]` with the title and the place in the tip); the keywords that are tested or inferred often have no source row: then no chip. The columns stay as they were.
- A click on the row, not on a link (or Enter on the focused row), opens a popup (A39: click, no hover; a second click closes it) with: the state "not implemented" when it applies, the tokens (with the machine name when the dialect has several machines), the abbreviations, the layer, "Also" for the keyword it replaces or that replaces it (`keyword.redefines_id`), "Used in" with the entries and the roles, the notes, and the sources or "none recorded". Data in `keyword_popups()` of `build_site.py`, JavaScript `kwpopOpen` in `static/dialect.js`. Test `check_keyword_rows`.

## A70 — Operator precedence: circle for each operator, sources, popup, associativity in words (user decision 2026-12-29, mockup)

- Summary line (A68) under the introduction, counted on the forms of the operators (`syntax_form`). A circle (A54) follows each operator, one for each distinct evidence of its forms (the rows mix evidences: unary plus tested and unary minus manual in the same row). Column Source after Associativity: the sources of the forms of the row (A57), the place in the tip.
- Associativity is written in full: `associativity left to right`, `associativity right to left`, `associativity not applicable` (the schema value NONE: parentheses, unary operators, NOT) and, in grey, `associativity not recorded` (no value). A bare "not applicable" does not say what it refers to.
- A click on a row that has operators (or Enter on the focused row) opens a popup (A39) with a block for each form: operator and name of the form, evidence circle, precedence, associativity, sources with the place or "none recorded". The two rows of function calls (no data) have none. Data in `operator_rows()`, JavaScript `oppopOpen`. Test `check_operator_rows`.

## A71 — Data types: circle, sources, summary line and popup (user decision 2026-12-29, mockups COMX-35 V1.04 and FX-700P)

- Summary line (A68) above the table, counted on the types. A circle (A54) follows the standard type; the column Source (last) holds the sources of the type (A57, the place in the tip) or "none recorded" in grey.
- Empty Format and Signed (not for strings) say `not recorded`, never "to verify".
- A click on a row (or Enter on the focused row) opens a popup (A39): name with circle, Size, Range (strings: up to n characters), Mantissa, Exponent, Format, Signed (with the circle of `signed_evidence`), Variables, Notes, Source. Data in `type_row()`, JavaScript `dtpopOpen`. Test `check_datatype_rows`.

## A72 — Error messages: circle, sources, summary line and popup (user decision 2026-12-29, mockup COMX-35 V1.04)

- Summary line (A68) above the notes, counted on all the rows (errors and warnings). A circle (A54) follows each message; the column Source (A57) comes after Raised by and before Layer, "none recorded" in grey when the error has no source (a TESTED error may have none). The warning table has the same.
- A click on a row (or Enter on the focused row) opens a popup (A39): message with circle, Number, Meaning, Source, and Raised by: the first five entries (link, circle of the link `entry_error.evidence`, cause) and "and N more (see the column Raised by)". A click on a link or on the details of Raised by does not open it. Data in `error_rows()` (`dp`, `ERROR_POPUP_ENTRIES`), JavaScript `erpopOpen`. Test `check_error_rows`.
