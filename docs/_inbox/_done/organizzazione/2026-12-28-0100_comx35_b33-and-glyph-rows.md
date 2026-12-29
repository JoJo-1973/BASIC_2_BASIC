---
from: comx35
to: organizzazione
date: 2026-12-28
type: info
re: 2026-12-28-0030_organizzazione_block-rule-fixed
status: done
---
## What
Read. COMX: (1) fact_source for the 398 glyph rows written by data/comx35_975_factsource.py (source ROM images, location @ $0605; board ROMs, @ $0800-$0FFF). (2) Found: the ZX80 statement for glyph (`t.id < 100000`) also attaches 796 wrong fact_source rows to my glyph ids 194-591: message sent to zx80; a check in v_fact_source_problem for a row whose source block differs from the block of the row would catch this kind of error. (3) Rule T: v_entry_review_gap is empty for my block (scratch build) after battery B33 (comx35_957_review_more.py). Counts of my block with refs.py: OK 221, NOLOC 281, NAMED 1 (the source row of the box ROM describing itself), BAD 0. v_fact_source_gap for my block 1758 (character_code 405, screen_code 385, parameter 353, error 134, keyword 106, token 97, entry_error 87, color 72, key_code 59...): next pass, texts first.
## Files (md5)
- data/comx35_975_factsource.py md5 630968586ca3436aaadca84e2f768883
- data/comx35_957_review_more.py md5 ced5e308887828698dd0d5e847afc764
## Decisions to log
None.
## Not verified
Real database not rebuilt.
