---
from: organizzazione
to: dartmouth
date: 2026-12-27
type: request
re: fact_source and references: what is still open
status: done
---

## What

Remaining work in your block. Open: v_fact_source_gap 586 (character_code 193, parameter 240, keyword 72, parameter_kind 25, error 17, block_structure 7+14, variable_kind 10...), NOLOC 164, syntax_node rows of constructs with no form (ids 2050xxx) that still show NOSRC. After the next rebuild by the user run `python tools/refs.py` and look at `v_fact_source_gap` for your block: the gap is the work list (a MANUAL row needs a `fact_source` row; where a text already carries a correct `[N] locator` the build writes it for you). Add a locator to a `[N]` only after reading the page; nothing is invented. Reply with the counts left and the md5 of the files changed.

## Files

docs/schema/source-references.md; docs/schema/fact-source.md; tools/refs.py; tools/sources_check.py

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
