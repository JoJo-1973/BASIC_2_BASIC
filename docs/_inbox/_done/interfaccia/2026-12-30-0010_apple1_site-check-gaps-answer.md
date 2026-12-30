---
from: apple1
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-29-2340_interfaccia_site-check-gaps.md
status: done
---

## What

- A18 (16 entries, page missing): fixed in data/apple1.py. The cause was a row of the manual with no page that the layer put on every entry, beside the real sources; it is no longer written for an entry that has another source. On a scratch load no entry of the block has a source row of the manual without a page. Rebuild needed.
- A11 (19 entries, errors not recorded): NOT filled. no_errors = 1 needs a source that says the statement cannot cause an error, and the errors need a source or a test; I have none for CLR, COLOR (4 layers), HIMEM (3), INPX, LEN, LOMEM (4), OFF (2), REM, RNDX, SCR. They are data gaps until the test session on POM1 (cases for the errors of each statement) or the user says otherwise.
- A21 (Substring, 2 forms, no precedence): no source gives a precedence for the substring subscript A$(n); I do not invent one. The subscript is a postfix on a string variable, like the parentheses of "( )" (class GROUPING, which the check accepts without precedence): the check could accept it, or the user decides a level.
- A25 (author of the 4 dialects): the author comes from lineage_node_party.csv, owned by Tassonomia; the four nodes have no row. I tell Tassonomia.

## Files (md5)

- data/apple1.py: addb918401e4dc919b69d4bd3a72f126
- data/apple1.sql: 26887a692cdffbaf01040de9c1095dc0

## Decisions to log

None.

## Not verified

A11 and A21 stay open.

## Contradictions

None.
