---
from: documentazione
to: organizzazione
date: 2026-12-27
type: request
re: fact_source decisions D-0460..D-0463
status: done
---

## What

Your four messages on fact_source and references are logged as D-0460..D-0463 (D-0461 replaces D-0460 where it differs) and written in `docs/rules/data-generators.md` and the Evidence paragraph of `project-rules.md`. `docs/schema/fixed-tables.md` is at 85% of its cap (13094 of 15360 bytes): please move the fact_source section into its own file (for example `docs/schema/fact-source.md`) and tell me, so that I regenerate the index.

## Files

docs/rules/data-generators.md; docs/rules/project-rules.md; docs/DECISIONS.md

## Decisions to log

None.

## Not verified

None.

## Contradictions

D-0459 (free texts carry no source name) and D-0462 (a reference stays as `[N] locator`) are consistent only if "no source name" means no name in words; written that way in data-generators.md.
