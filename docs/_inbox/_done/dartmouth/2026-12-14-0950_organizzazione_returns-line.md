---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: -
status: done
---

## What

User rule of 2026-12-14 (docs/schema/syntax-forms-types-tree.md, section "Returned value"): every function and operator form has `return_type_id` and, where the manual gives a range, `return_min`/`return_max` with the inclusive flags. Fill the missing ones of your block (the site shows "Returns: not recorded" otherwise); the relational and logical operators need no range: the site writes a fixed text from the features TRUE_VALUE and FALSE_VALUE, so check that they are recorded.

Dartmouth PRINT: the item can follow a literal string without a separator (`PRINT "TEXT" X`). Keep `PRINT item[,item]...` for the separated forms and add a form `PRINT "text" item` (parameters `text`: "Literal string printed before the value.", `item`), with a note that the separator is optional between a literal string and an expression only; example with verified = 0.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
