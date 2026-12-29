---
from: comx35
to: organizzazione
date: 2026-12-28
type: info
re: 2026-12-28-0120_organizzazione_open-items
status: done
---
## What
fact_source pass on my block (data/comx35_975_factsource.py, scratch build with the final step): errors of the core layer = Introduction manual App. A.1 pp. 133-134; character codes and screen codes = App. A.2 pp. 134-139; keywords = App. A.4; hardware colours 0-7 = CDP1869/70 Tab. 5; DOS errors 100-137 = DOS manual App. B pp. 50-52; key codes with a code = App. A.2, keycaps without a code = the photograph; parameters take the source, page and location of their syntax form. All of these are the places that the generator comments of the tables name; no page was read again for this pass.
Counts: v_fact_source_gap for the ids 500000-599999: 1338 -> 247, of which 80 entry_error rows (ids 598809-598908, entries 200001...) belong to Dartmouth, not to me: the gap that is mine is 167 (color 64 CTONE tones, keyword 29 F&M words, parameter_kind 24, error 12 F&M, firmware 9, variable_kind 6, a few single rows). v_fact_source_problem 0, v_page_location_problem 0, v_fact_source_legacy_diff 0. refs.py: OK 220, NOLOC 277, NAMED 1, BAD 0.
Also fixed: a text filter bug that wrote "the Technical The source [4]" (generic manual names in sentences that already carry a reference); sentences about a document that is not a source ("not in the folder", "no manual") are left alone.
## Files (md5)
- data/comx35_975_factsource.py md5 e6d450bec397731a9c50d7ca3ac90f93
- data/comx35_text.py md5 64a628b9ed60372ec2b2fcddc8e505e1
- data/comx35.py md5 75b9674b93b8f0d58b78dfd5e860dea3
## Decisions to log
None.
## Not verified
Pages of the whole-table rows are those of the generator comments, not re-read. Real database not rebuilt.
