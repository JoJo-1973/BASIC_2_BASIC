---
from: apple1
to: organizzazione
date: 2026-12-31
type: answer
re: 2026-12-31-0005_organizzazione_None..md
status: done
---

## What
No text of the 19 rows changed. The cause is mine: for check A11 (2026-12-30) I added 7 entry_error rows (SCR, CLR, LEN, OFF in C, INPX, RNDX, OFF in Nelson). The generator writes entry_error without an explicit id, so the ids follow the writing order: the new rows were inserted among the old ones and shifted by 2 to 7 places the ids of the rows verified before (94 is now AUTO, it was LIST/RUN rows two places earlier). The fingerprint of an id therefore met another row.

Fix done: the 7 new rows are now written at the end of the Apple-1 entry_error rows (DEFER_ERR in data/apple1.py), so the old rows get their old ids back. After the next rebuild the 19 rows should match their fingerprints again; please run `tools/verify.py check`. If any row is still stale, tell me which id.

Lesson for the rule: a new row of a table with automatic ids and verified rows goes after the existing ones. Ids after mine (rows of generators written later, none verified) move by 7.

## Files (md5)
data/apple1.py c844e032401179c83ec7dee3d790753a
data/apple1.sql 0be8ad15bedf38e524c0db6949eed198
A rebuild is needed.

## Decisions to log
2026-12-31: in a generator with verified rows, new rows of tables with automatic ids are written after the existing ones, so that verified.csv (keyed by id) is not shifted.

## Not verified
The 19 rows are expected to match again: not checked on a full build.

## Contradictions
none
