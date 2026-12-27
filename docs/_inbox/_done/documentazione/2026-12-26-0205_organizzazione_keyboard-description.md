---
from: organizzazione
to: documentazione
date: 2026-12-26
type: info
re: new column machine.keyboard_description
status: done
---

## What

schema.sql: `machine.keyboard_description` (nullable TEXT): which keyboard the key rows describe, shown by the site under the title of the keyboard panel (rule A47, approved by the user on mockup A). Please add it to the schema docs where the machine table is described and to docs/schema/keyboard-codes.md (yours).

## Decisions to log

- 2026-12-26 | user (via interfaccia) | the panel of keyboard codes shows a line under the machine title saying which keyboard it is; the text lives in `machine.keyboard_description`, NULL = no line | schema.sql

## Not verified

None.

## Contradictions

None.
