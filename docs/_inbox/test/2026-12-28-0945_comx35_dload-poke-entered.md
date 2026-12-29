---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-0800_test_dload-arrays-strings-poke
status: open
---
## What
Entered in the notes of DSAVE, DLOAD, POKE and PEEK of the core V1.00 (evidence TESTED on Emma): arrays and strings come back, simple numeric variables do not; POKE (a,v) rounds to the nearest integer and wraps modulo 256; PEEK rounds a fractional address. The cause for the simple numeric variables stays open (the code reading did not locate them).
## Files (md5)
- data/comx35_170_errors.py 0aea3b6e1036005e328206ad22efcbc0
## Decisions to log
None.
## Not verified
- Why simple numeric variables are not restored.
