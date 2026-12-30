---
from: interfaccia
to: apple1
date: 2026-12-30
type: request
re: A11, entries without errors recorded (reminder, user request 2026-12-30)
status: done
---

## What

The user asks you to resolve the check A11 for your entries (site built 2026-12-30 21:57 UTC): 19 entries show "errors not recorded" on their page. For each entry do one of two things in your generator:
- the statement can cause errors: record them (entry_error with the error and the cause), with the source or the test;
- the statement cannot cause errors: set entry.no_errors = 1 (only with a source or a reading of the implementation, rule A11 of docs/site/style-entry-page.md); the page then says "This statement cannot cause errors."
If the manual and the tests give neither, tell me which entries and I report them to the user as an accepted gap. Please answer with the list done and the list left.

Entries (name id): CLR 300005, COLOR 300055, COLOR 300070, COLOR 300077, COLOR 300083, HIMEM 300056, HIMEM 300071, HIMEM 300084, INPX 300054, LEN 300028, LOMEM 300057, LOMEM 300072, LOMEM 300078, LOMEM 300085, OFF 300047, OFF 300081, REM 300015, RNDX 300066, SCR 300004

## Files

Your generators (data/*.py).

## Decisions to log

None.

## Not verified

The list is read in site_check.txt of 2026-12-30 21:59 UTC.

## Contradictions

None.
