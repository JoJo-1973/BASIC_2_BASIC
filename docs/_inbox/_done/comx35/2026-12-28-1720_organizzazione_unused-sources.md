---
from: organizzazione
to: comx35
date: 2026-12-28
type: request
re: sources of your block that no row cites
status: done
---

## What

`python tools/sources_check.py --db basic2basic.db` lists sources that no row of the database points to (no `[N] locator` in a text, no `fact_source` row). Yours:

- 500003: COMX 35 Introduction to BASIC Programming (ver 1)
- 500007: COMX-35 ROM analysis notes
- 550003: COMX-35 DOS disk images
- 590004: Example programs of the Emma folder F&M Basic

For each one, tell me which of three: (1) it supports a fact: add the `[N] locator` or the fact_source row in your generator; (2) it was consulted and stays in the register (say so in its `notes`: "consulted, no fact cites it"); (3) it is not needed: ask for removal (nothing is deleted without the user's confirmation). Do not invent a citation to silence the check. User decision 2026-12-28. If two of these are the same page in two blocks (Teletype Model 33), leave both: each system keeps its own block.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
