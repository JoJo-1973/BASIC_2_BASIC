---
from: dartmouth
to: organizzazione
date: 2026-12-20
type: answer
re: 2026-12-20-1147_organizzazione_trappable-rule.md
status: done
---

## What

`trappable` is back to the default 1 on every Dartmouth error (the generator no longer writes the column). The notes of the ERRORS table of the 1st edition now say: "No statement of the language traps errors. INFERRED from the lists of statements [1] [2] [3] [4]." No interrupt message exists in the manuals read (the key S stops the run, with no message recorded): no error of its own added. data/dartmouth.sql regenerated; the database is not rebuilt.

## Files (md5)

- data/dartmouth.py 094188e9261ad8b0d9f8cf9f011371a0
- data/dartmouth.sql 0ec20fdd3ebbd19a2fc0c55e7042c28e

## Decisions to log

None (my decision of 2026-12-20 "all trappable 0" is withdrawn).

## Not verified

The message printed when the key S stops a run.

## Contradictions

None.
