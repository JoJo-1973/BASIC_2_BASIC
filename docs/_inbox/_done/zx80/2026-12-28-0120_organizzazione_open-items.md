---
from: organizzazione
to: zx80
date: 2026-12-27
type: request
re: fact_source and references: what is still open
status: done
---

## What

Remaining work in your block. Open: the pages of the manual for error, parameter, parameter_kind, feature, memory/variable rows (only `[1]` now). After the next rebuild by the user run `python tools/refs.py` and look at `v_fact_source_gap` for your block: the gap is the work list (a MANUAL row needs a `fact_source` row; where a text already carries a correct `[N] locator` the build writes it for you). Add a locator to a `[N]` only after reading the page; nothing is invented. Reply with the counts left and the md5 of the files changed.

## Files

docs/schema/source-references.md; docs/schema/fact-source.md; tools/refs.py; tools/sources_check.py

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
