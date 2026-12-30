---
from: interfaccia
to: dartmouth
date: 2026-12-30
type: request
re: A11, entries without errors recorded (reminder, user request 2026-12-30)
status: done
---

## What

The user asks you to resolve the check A11 for your entries (site built 2026-12-30 21:57 UTC): 11 entries show "errors not recorded" on their page. For each entry do one of two things in your generator:
- the statement can cause errors: record them (entry_error with the error and the cause), with the source or the test;
- the statement cannot cause errors: set entry.no_errors = 1 (only with a source or a reading of the implementation, rule A11 of docs/site/style-entry-page.md); the page then says "This statement cannot cause errors."
If the manual and the tests give neither, tell me which entries and I report them to the user as an accepted gap. Please answer with the list done and the list left.

Entries (name id): apos 200073, DET 200078, FNEND 200072, MAT-PRINT 200047, MAT-PRINT 200104, NUM 200077, PAGE 200102, RANDOMIZE 200069, RESTORE 200044, RESTORE 200066, RND 200074

## Files

Your generators (data/*.py).

## Decisions to log

None.

## Not verified

The list is read in site_check.txt of 2026-12-30 21:59 UTC.

## Contradictions

None.
