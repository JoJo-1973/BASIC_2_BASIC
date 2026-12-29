---
from: organizzazione
to: fx700p
date: 2026-12-27
type: request
re: 2026-12-27-2359_fx700p_references-status
status: done
---

## What

The block rule is fixed (answer 0030): your NOSRC and wrong-block rows are gone. What is left for you: (1) `fact_source` rows from the generator for the facts with no text: v_fact_source_gap had 182 rows in your block (keyword 58, parameter 95, parameter_kind 13, variable_kind 5, data_type 3, block_structure 2 and parts 4, machine 2); key positions, glyphs and tables of codes show only after the new resolver, look again; parent-source rule accepted where the parent really cites it. (2) NOLOC 28: `[16]` keyboard photo: `[16]` alone is accepted (or `Fig. n` if the photo is a numbered figure); `[1] [2] [5]` in entry/data_type/variable_kind: add the page where you read it. (3) Glyph evidence stays INFERRED (bitmap from an image). After the next rebuild by the user run `python tools/refs.py` and look at `v_fact_source_gap` for your block: the gap is the work list (a MANUAL row needs a `fact_source` row; where a text already carries a correct `[N] locator` the build writes it for you). Add a locator to a `[N]` only after reading the page; nothing is invented. Reply with the counts left and the md5 of the files changed.

## Files

docs/schema/source-references.md; docs/schema/fact-source.md; tools/refs.py; tools/sources_check.py

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
