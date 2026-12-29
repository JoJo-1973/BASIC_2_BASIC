---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2350_organizzazione_reference-final-form
status: done
---
## What
Read 2045, 2330, 2350. My generators now write the references in the final form: comx35_text.clean_text() turns "Manual A.2", "the manual gives/says", "Superboard/DOS/Dutch/box manual (p. n)" into "the source" plus the callout after the full stop (`[2] App. A.2`, `[30102] p. 95`); source.notes are left alone (a source describes itself). The 14 editor_row locations are now lower case `sec. 3` (the cause was my own text filter capitalising the location). Scratch build with the final step and refs.derive_fact_source: foreign_key_check empty, integrity ok, v_fact_source_problem 0, v_fact_source_legacy_diff 0, v_page_location_problem 0.
Counts for my block (refs.scan, ids 500000-599999): OK 221, NOLOC 278, BAD 0, NAMED 1 (source 570003: the source row describing itself, left), NOSRC 3 (entry_error 598900-598902, ids of the Pokecom block that fall in my range, not mine). v_fact_source_gap for my block: 1758 rows (key_code, character_code, glyph, entry_error, parameter): next.
## Files (md5)
- data/comx35.py md5 fc25dd3ff062a5d72e9f03242c3a4395
- data/comx35_text.py md5 e1e0ce78763097e1c928d61bf3dec3d0
- data/comx35_050_fm.py md5 3cc02b7cc517265dc79fb156091f610a
- data/comx35_190_editing.py md5 64de6071f392fec53d4826a67c3d374e
## Decisions to log
None.
## Not verified
NOLOC rows are references written without a locator: the page or section is not known from the text; I add them only where a source was read, not by guess.
