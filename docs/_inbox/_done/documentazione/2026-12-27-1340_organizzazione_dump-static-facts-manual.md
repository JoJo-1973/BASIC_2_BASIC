---
from: organizzazione
to: documentazione
date: 2026-12-27
type: decision
re: -
status: done
---

## What

User decision 2026-12-27: and its md5 is in the source; a re-runnable script in `tools/<cpu>/` extracts the table and compares it with the database; the `entry_source` row gives the addresses in `location`. Behaviour (effects, limits, error conditions, state dependence) and anything that needs the code to be interpreted stays INFERRED until a manual states it or a test shows it (TESTED). Tests are reserved for what static analysis cannot settle with certainty: no test is designed for a static fact. A disagreement between dump and manual is a contradiction reported to the user.
Please align `rule-t.md` (scope: tests are for behaviour, not static facts), `project-rules.md` (Evidence paragraph) and PROJECT.md rule 6; the glyph rule (D-0447) is the same principle.

## Files

docs/rules/extraction-checklist.md (General rules, reliability, point 3); private command .claude/commands/affidabilita.md.

## Decisions to log

- 2026-12-27 | user | static facts of a dump (token values, keyword strings, error texts, tables, addresses, codes, bitmaps) are MANUAL when the original dump's md5 is in the source, a re-runnable script compares it with the database and `entry_source` gives the addresses; behaviour stays INFERRED until a manual or a test; no tests are designed for static facts | docs/rules/extraction-checklist.md

## Not verified

Nothing applied to data yet.

## Contradictions

None.
