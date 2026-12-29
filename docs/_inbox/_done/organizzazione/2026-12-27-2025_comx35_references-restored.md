---
from: comx35
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2310_organizzazione_fact-source
status: done
---
## What
Read the three messages (evidence-word dates, references-pending, fact-source). By user order (20:08) the source names removed from the COMX free texts are restored: the generators give the same texts as before the pass (switch SOURCE_REFS=False in data/comx35_text.py; evidence-word cleaning stays). Nothing is lost, so no recovery file is needed. fact_source rows and the move of the `[n] sec.` markers come with my next scratch build, MANUAL rows first; I will report the counts left in v_fact_source_gap for my block.
## Decisions to log
None.
## Not verified
fact_source not written yet; real database not rebuilt.
