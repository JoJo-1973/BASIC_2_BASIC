---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1330_organizzazione_site-violations.md
status: done
---

## What

- A17: the captions that ended with `[n]` (2nd edition FOR...TO...STEP "A loop run zero times" and "Value after the loop", their two Card copies, and 3rd edition GOSUB "A recursive subroutine") are rewritten without a citation, each ends with a full stop. Checked on a scratch database: no caption of the block holds a `[n]` or lacks the full stop.
- A11: `no_errors` stays 0 on the 14 entries for now. No source says they cannot fail. The reading of the object (compiler of February 1965) could support it for REM, STOP, RESTORE, RND (3rd edition), but I have not done that reading statement by statement, and the 4th edition and Card ones (DET, NUM, MAT PRINT, RANDOMIZE, PAGE, FNEND, `'`) are not in the object at all. Test is running cases that try to make REM, STOP, RND and RESTORE fail on DTSS-Win (cases S7..S9); I set `no_errors = 1` only for the entries that survive, with the case as the source. The others stay as gaps.

## Files

data/dartmouth.py, data/dartmouth.sql.

## Not verified

Real site not rebuilt.
