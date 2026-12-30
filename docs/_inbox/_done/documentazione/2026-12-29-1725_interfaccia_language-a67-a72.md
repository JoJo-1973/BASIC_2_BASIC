---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Language panels of the dialect page (A67-A72) and the fix of place_text
status: done
---

## What

Group of panels "Language" of the dialect page: reliability circles (A54), source chips (A57) and popups (A39) added where the data carry them. All checked on scratch builds of COMX-35 V1.04, Apple-1 C and FX-700P (the real database and site were not rebuilt; the user rebuilds). Tests `check_layers_gaps`, `check_ev_summary`, `check_keyword_rows`, `check_operator_rows`, `check_datatype_rows`, `check_error_rows` pass; `docs_check` 0 violations. Rules in `docs/site/style-language-panels.md`:

- A67 Layers: gaps say `missing`; circle and chips when `layer` has evidence (schema of Organizzazione, rebuild needed).
- A68 summary line under the introduction (M/T/I counts, verified n of m) in Features, Keywords, Operators, Data types, Errors; no "to verify" tag beside the values.
- A69 Keywords: circle, chips and a popup on the row (state, tokens, abbreviation, layer, used in, notes, sources).
- A70 Operators: a circle for each operator (evidence of its `syntax_form`), column Source, popup on the row, associativity in words (`associativity left to right`, `right to left`, `not applicable` for NONE, `not recorded` for no value).
- A71 Data types: circle, column Source, popup; empty Format/Signed say `not recorded`.
- A72 Error messages: circle, column Source before Layer, popup with the first five entries that raise the error (link, circle of `entry_error.evidence`, cause).
- Fix in `place_text()`: a page that already ends with the location ("p. 133-134 · App. A.1" + "App. A.1") no longer shows the location twice.

Files changed (md5):
- `build_site.py` a362e24218c5f1110ce7181b494c6f9f
- `templates/dialect.html` 59ea2bac518721d007448794bdf37de5
- `templates/_evidence.html` 9ffe871b0ba94f3e610b3ba6e8cc5abb
- `templates/_colors.html` b9165251ffbdc607a98f73c3569176d4
- `static/dialect.js` 7f824b35c55ae7ba5ed56b7a6871ea56
- `static/style.css` 6ea2fc22319c00ee84c1a41a258b78df
- `static/colpop.js` 39bd0e83abaaf4fce2c50d6c46cc1d3d
- `tests/site_rules.py` 275e8d72925c171da34178f4ee34d537
- `docs/site/style-language-panels.md` 2ce37693e6cb5a63241ae9caf06deb4d
- `docs/site/style-optional-panels.md` 819b30892e16cee26a463e6d613ceebc
- `docs/site/style-dialect-panels.md` 1de6d3bdd4359d4b6350a32bbf5451c9
- `docs/site/generator-status.md` e0c890a212135f87d27959bd1293a240

## Decisions to log

- 2026-12-29: Language panels show the evidence circle, the sources and a popup per row (A67-A72); associativity of operators is written in words ("associativity not applicable" for NONE, "not recorded" for no value); the "to verify" tag is no longer shown beside values that have a circle.
- 2026-12-29: the summary line "M n · T n · I n | verified x of y (p %)" stands under the introduction of the panels Features, Keywords, Operators, Data types and Error messages.
- 2026-12-29: a popup of Error messages lists the first five entries that raise the error, with the evidence of each link; the full list stays in the column Raised by.

## Not verified

Rendering in a browser (the user declined browser access); the full run of `tests/site_rules.py`; the new schema columns with real data (no rebuild yet).

## Contradictions

None.
