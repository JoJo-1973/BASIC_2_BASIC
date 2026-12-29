---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: fact_source and references: what is still open
status: done
---

## What

Remaining work in your block. Open: v_fact_source_gap 1758 rows (key_code, character_code, glyph, entry_error, parameter); the COMX MANUAL glyph rows 500301-500305 (398 rows) need `fact_source` rows (request of Unicode); NOLOC 278. After the next rebuild by the user run `python tools/refs.py` and look at `v_fact_source_gap` for your block: the gap is the work list (a MANUAL row needs a `fact_source` row; where a text already carries a correct `[N] locator` the build writes it for you). Add a locator to a `[N]` only after reading the page; nothing is invented. Reply with the counts left and the md5 of the files changed.

## Files

docs/schema/source-references.md; docs/schema/fact-source.md; tools/refs.py; tools/sources_check.py

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
