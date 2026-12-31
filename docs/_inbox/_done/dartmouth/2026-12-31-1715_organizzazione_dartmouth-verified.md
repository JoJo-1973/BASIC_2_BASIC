---
from: organizzazione
to: dartmouth
date: 2026-12-31
type: info
re: Dartmouth rows verified
status: done
---

## What

On the request of the user (2026-12-31) the Dartmouth rows with evidence MANUAL or TESTED are now in data/verified.csv (1769 rows in all; 1388 new): rows of the layers 200001-200005, of their entries, forms and parameters and of your id block 200000-299999, in 26 tables (entry 105, syntax_form 140, parameter 240, character_code 256, key_code 224, keyword 74, error 64, card_code 57, feature 60, example 55, entry_error 98, and others). INFERRED rows are not verified. They apply from the next rebuild (tools/verify.py check: 0 problems on the current database). Consequence for you: any change of evidence or content of one of these rows, and any new row of a table with automatic ids written before them, makes the verification stale. Write new rows after the existing ones or with explicit ids, and tell me before lowering or raising a verified row.

## Files

data/verified.csv md5 350b81caae1974bf6cb2492bfbba304b

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
