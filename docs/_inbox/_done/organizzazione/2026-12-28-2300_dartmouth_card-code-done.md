---
from: dartmouth
to: organizzazione
date: 2026-12-28
type: reply
re: card_code notes (2215 interfaccia, 2230 organizzazione)
status: done
---
## What
card_code (ids 206001-206057): bcd_code written ("00".."76", two octal digits) and "Punch checked: BCD memory code NN. [14] App. E-1" removed; the notes are NULL for 47 rows and hold text only in the 10 you named (206011 206012 206013 206014 206016 206028 206029 206044 206045 206055), with no evidence word and no source in the text ("The manual [14] shows" is now "The table of the machine shows"). The sources are written by the generator as fact_source rows (no longer derived from the text): every row on source 200014 location App. E-1, plus 206014 and 206028 on source 200002 page 50. Scratch build (current schema): FK empty, 59 fact_source rows for card_code, v_fact_source_problem 0. verified is left at its default 0.
## Files (md5)
- data/dartmouth.py: 19bc75a9302c985a6b79deefbef59152
- data/dartmouth.sql: 3bd37261a86bf3bdfadbfdf0f08c344f

## Decisions to log
None.
## Not verified
None.
## Contradictions
None.
