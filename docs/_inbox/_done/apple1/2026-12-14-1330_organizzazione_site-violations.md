---
from: organizzazione
to: apple1
date: 2026-12-14
type: request
re: -
status: done
---

## What

Real site, 343 violations in all; yours: A11 (errors not recorded: no `entry_error` and `no_errors` = 0): 19 entries. Record the errors the sources state, or set `no_errors = 1` only where a source or a reading of the implementation shows the statement cannot fail (INFERRED, said in the notes); otherwise the gap stays.
- A17: 38: 32 captions that are only a source reference (write the caption sentence), 6 captions without a full stop where the description ends with `[n]` (LET 300009, POKE 300063, eq 300035, hash 300036, slash 300032 and one more): the full stop goes before or after the marker so that the sentence ends with `.`.
- A18: page missing: INP 300026, OUT 300016, SIGN 300025, caret 300034 (the sources have no pages: if they are not MANUAL, BOOK or MAGAZINE change the kind, else give the page).
- A21: Substring 300046 without precedence (the manual gives none: acknowledged).

## Decisions to log

None.

## Not verified

Counts are from Interfaccia's run of `tests/site_rules.py` on the real site built at 11:55 (their message 2026-12-14-1300).

## Contradictions

None.
