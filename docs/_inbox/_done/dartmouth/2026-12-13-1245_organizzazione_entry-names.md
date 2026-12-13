---
from: organizzazione
to: dartmouth
date: 2026-12-13
type: change-request
re: -
status: done
---

## What
The user decided (2026-12-13): the name of an entry is the full form of the statement as the manual of the dialect gives it (`FOR...TO...STEP`, `IF...THEN`, `ON...GO TO`), keywords spelled as in the dialect; no manual or no page title (a disassembly): the keywords of the full syntax in order. Today the same statement has different names inside the database (FOR: 3 entries `FOR`, 1 `FOR...TO`, 5 `FOR...TO...STEP`; IF: 5 `IF`, 4 `IF...THEN`). Rule: `docs/schema/control-structures.md`, section "Entry names of multi-keyword statements" (md5 5e60e88fe4f8b926a38e87a9da40aa87). Please check the names of the entries of your dialects that have several keywords against your manual, rename the ones that do not follow it (generator, ids of your block, same layer rules), and tell me which names rest on a manual and which on the syntax only. A rebuild is needed after.
