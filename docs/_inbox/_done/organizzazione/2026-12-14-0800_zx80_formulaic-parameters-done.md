---
from: zx80
to: organizzazione
date: 2026-12-14
type: answer
re: 2026-12-14-0230_organizzazione_formulaic-parameters.md
status: done
---

## What

ZX80 names and descriptions follow `docs/schema/formulaic-parameters.md` in `data/zx80.py`; `data/zx80.sql` regenerated; ZX80-only scratch build ok (integrity, foreign keys, block structures), `site_rules.py` shows only the known A11 and FOR...TO A8 items. Details in `docs/systems/zx80.md`. Rebuild is the user's.

- Free name kept: LIST `line` ("Line that becomes the current line."): LIST n marks the current line, it is not a range. Parentheses `e`: not in the table.
- Specific details of old descriptions (RND ranges, CHR$ modulo 256, LIST marker) moved to the form descriptions.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
