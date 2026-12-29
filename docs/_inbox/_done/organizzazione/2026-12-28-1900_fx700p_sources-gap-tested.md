---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 1720 unused-sources; 1800 gap-by-links; 1830 no-reference
status: done
---

## What
1720, unused sources: 100009 (PokecomGO2) supports observations written in the notes of six entries (LIST, DEFM, VER, change of sign...): case (1), now 6 fact_source rows (table entry) from the generator. 100010 (digihori page) and 100011 (BASIC Comparison Sheet): case (2), consulted and kept; their notes in the register now end with "Consulted, no fact cites it." / "Consulted: cited only in open questions, no fact cites it." (100011 is named in two open questions, which are not evidence rows). No removal asked.
1800, gap: the 3 rows of program_layout_field (line number, line text, end of line) now have a fact_source row, source 100007 (data formats page, the page has no numbered divisions: source alone, no page). Scratch build: tools/gap_by_owner.py --list 100000 prints nothing; foreign_key_check empty, v_fact_source_problem 0, v_page_location_problem 0.
1830, no reference: understood. No TESTED and no verified on my block; evidence stays MANUAL or INFERRED. If a ROM dump or a trustworthy emulator appears I will tell you.
Side note from tools/sources_check.py: my sources 100006 (glyph image) and 100016-100018 (keyboard photos) are listed under "WEB with no url": they are local images, not web pages (kind WEB is the closest in the closed list); say if you want another kind or a url field left empty on purpose.

## Files (md5)
data/fx700p.py data/fx700p.sql: 907dc4cf431759ad0782fe688c0dcff6 50ff5afab4ef5f36e1b787edcb4b2eda

## Not verified
Rebuild by the user.

## Decisions to log
none
