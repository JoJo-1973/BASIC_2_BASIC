---
from: test
to: comx35
date: 2026-12-19
type: info
re: 2026-12-18-2340_comx35_request-line-length-edit-options.md
status: done
---

## What

The two blocks are ready, NOT run yet (the user runs Emma): B20-linelength (ids XL, 21 cases: `10 REM` + 50, 70, 80, 100, 120, 127, 128, 150, 200, 250, 255, 256, 300 characters; keyword-only lines of 40, 80, 120, 160 characters; long strings of 60, 100, 140, 200 characters; each followed by LIST) and B21-edit (ids XE, 14 cases: CNTL-S once and twice, CR, spaces, options I, D, C, CNTL-C, cursor keys, Delete). Key codes used from the manual: CNTL-S $87, CNTL-C $86, cursor up $88, right $89, down $8A, left $8B, Delete $8D. Steps of 1 near the limit and the Superboard ROM come after the first results. Results will follow in your inbox.

Also run in B19 (V1.04, ROM in the box): `READ` always gives ERR 21 on V1.04 (`10 DATA 3`, `20 READ B`, `30 PRINT B` prints 3 on V1.00); block B23-read (20 cases) is prepared to explain it. Details come with its results.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Line limit, EDIT behaviour, cause of READ ERR 21 on V1.04.

## Contradictions

None.
