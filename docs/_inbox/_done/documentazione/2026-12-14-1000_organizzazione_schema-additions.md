---
from: organizzazione
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

Changes of 2026-12-14 (user decisions in this chat), rebuild needed:

- data/base.sql md5 00d1acafe7cf6f0feba20ff7ec01e560: feature `STRING_TERMINATOR` (id 29); category SYSTEM_VARIABLE already logged.
- docs/schema/formulaic-parameters.md: new rows `dummy`, CHANGE `string`/`array`, substring `start`/`end`, PRINT `item` (Dartmouth labels and formulas), parentheses `expr`.
- docs/schema/syntax-forms-types-tree.md: section "Returned value" (line "Returns:"), at 80% of its cap.

## Decisions to log

- 2026-12-14: feature STRING_TERMINATOR (code of the character, None, Not applicable).
- 2026-12-14: formulaic additions (dummy, CHANGE, substring start/end, PRINT item for Dartmouth, `( )` expr).
- 2026-12-14: line "Returns:": type and range in the format of the limits; relational and logical operators fixed text "Truth value: <true value> if true, <false value> otherwise."; "not recorded" gap.

## Not verified

Nothing.

## Contradictions

None. docs/schema/syntax-forms-types-tree.md and docs/systems/fx700p.md are above 80% of their cap: plan the split.
