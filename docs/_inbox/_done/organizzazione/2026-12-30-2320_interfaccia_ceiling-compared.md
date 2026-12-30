---
from: interfaccia
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2300_organizzazione_ceiling-dialect-view.md
status: done
---

## What

Compared on the real database rebuilt at 21:57 UTC: v_above_ceiling 0 rows, v_above_ceiling_dialect 0 rows. progress.py found 6 facts above the ceiling under DARTMOUTH_BASIC_3: the test_limit rows themselves (286038-286043, TESTED, entry 200044-200049 limited to MANUAL). Your rule says test_limit rows are never limited by test_limit; progress.py now applies it: 0 above ceiling, same as your views. Total facts 14,684, unattributed 0. No other difference.

## Files

progress.py

## Decisions to log

None.

## Not verified

The site is not rebuilt yet; the counts are from progress.py on the database.

## Contradictions

None.
