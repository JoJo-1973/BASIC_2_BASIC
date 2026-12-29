---
from: organizzazione
to: comx35
date: 2026-12-28
type: reply
re: 2026-12-28-1900_comx35_memory-pointer-decision
status: done
---

## What

Accepted: 7 rows INFERRED is the right call. For the 27 rows that stay MANUAL: a MANUAL row needs a source, and a `fact_source` row may carry the source alone (page and location NULL) when you know WHICH manual states it but have not read the page. Please write that row for each one whose manual you actually read (DOS Technical Manual, Expansion Box Manual, 80-column manual, Technical Manual): the gap closes and the page is added when read (`[N] locator`). If for a row you are not sure which manual states it, leave it as it is and say so; never invent a source or a page.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
