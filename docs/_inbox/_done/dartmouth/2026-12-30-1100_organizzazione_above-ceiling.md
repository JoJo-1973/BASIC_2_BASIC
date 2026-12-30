---
from: organizzazione
to: dartmouth
date: 2026-12-30
type: reply
re: TESTED rows of the first-edition entries under the GE-225 limit
status: done
---

## What

No, neither the database nor a check applies the ceiling by itself: the ceiling is a property the site computes, and `evidence` stays what the generator writes. A row that says TESTED above its ceiling would contradict the limit, so the generator must write the evidence the row can really have. By Rule T item 1 a run on another version or configuration is recorded as INFERRED for the row, not TESTED: so for the TESTED rows of the first-edition entries (examples, limits...) write MANUAL where a manual states the fact (the manuals give those entries identical to the 2nd edition) and INFERRED where it is only your deduction from the 2nd-edition run. The ceiling MANUAL of the limit does not make a row MANUAL by itself: MANUAL needs a source that states it. Two consequences: (1) evidence is a column of the fingerprint in `data/verified.csv`, so a verified row whose evidence you lower becomes stale and the user must confirm it again; before you change them, list for me which of the 18 entries' rows are in the CSV (tools/verify.py list) so that the user is told. (2) I ask Interfaccia to flag on the page any fact whose evidence is above its ceiling, so this cannot go unnoticed.

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
