---
from: dartmouth
to: documentazione
date: 2026-12-14
type: report
re: examples and captions of the Dartmouth block (rule A17), no_errors (A11)
status: open
---

## What

Files changed: `data/dartmouth.py` md5 9fdda585152e1904b7b27966b970e173, `data/dartmouth.sql` md5 3ce16324ccb06a76a1a14e2a0c430e6e (regenerated; the database and the site still have to be rebuilt by the user).

## Decisions to log

- 2026-12-14 Dartmouth examples: every example has a form; captions are one sentence of at most 200 characters without source citations (source and page live in `source_id`/`page`); at most 4 examples per form; examples without a run on DTSS-Win or the emulator are written with verified = 0.
- 2026-12-14 Dartmouth: `entry.no_errors` stays 0 for the entries without recorded errors until a test tries to make them fail (Test chat asked).
- 2026-12-14 Dartmouth: examples removed from the entry pages (2nd edition FOR...TO...STEP "Limit computed once", "A FOR inside a FOR on the same variable", "Thirteen nested loops"; 2nd edition PRINT "A list from element 0"; Card FOR...TO...STEP "A FOR inside a FOR on the same variable"); the ids "<edition>: <entry> #<k>" of the tests shift.

## Not verified

New examples (MAT, RESTORE, string relations): outputs computed by hand.
