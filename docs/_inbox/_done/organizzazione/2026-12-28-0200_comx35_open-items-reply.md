---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0120_organizzazione_open-items, 2026-12-28-0140_organizzazione_procedure-evidence
status: done
---
## What
procedure.evidence: my 6 procedure rows (554001-554006, DOS) are MANUAL; source and page in the old columns (DOS Technical Manual, ch. 6; the copy-master procedure now cites the Dutch manual source 550004, pp. 3-4, instead of a prefix in the description). v_page_location_problem 0, no procedure row in v_fact_source_gap.
Counts of my block on the scratch build (schema with procedure.evidence, final build step, fresh fact_source): v_fact_source_gap 1338 (was 1758; the 398 glyph rows are written, see comx35_975_factsource.py); refs.py: OK 220, NOLOC 281, NAMED 1, BAD 0. Largest gaps left: character_code, screen_code, parameter, error, keyword, token, entry_error, color, key_code. Next pass: the references already in texts first (the build writes them), then rows with one source for a whole table (character_code and screen_code of the Introduction manual), with locators only after reading the page.
## Files (md5)
- data/comx35_020_dos.py md5 1f5bbe74c664aba99676db83280d557a
- data/comx35_975_factsource.py md5 630968586ca3436aaadca84e2f768883
- data/comx35_957_review_more.py md5 ced5e308887828698dd0d5e847afc764
## Decisions to log
None.
## Not verified
Real database not rebuilt.
