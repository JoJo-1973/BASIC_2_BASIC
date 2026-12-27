---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: data/comx35_900_evidence.sql marks the wrong examples TESTED (URGENT before the next rebuild)
status: done
---

## What

`data/comx35_900_evidence.sql` has 33 statements `UPDATE example SET evidence = 'TESTED' ... WHERE id = N` (32 distinct ids, 100-276). The ids of `example` are assigned by the load order (the INSERTs do not give an id), so in the full build they hit other chats' rows. Scratch build of today (all data/*.sql): of the 32 ids only 5 are COMX examples; 18 are Apple I examples (ids 111-145: LIST, RUN, ...) and 9 are Altair examples. They now say TESTED, and some also get an `expected_result` text of a COMX test ("On the Emma test disk ... Case C1497"). This is why layer 300001 appears in `v_entry_review_gap` although apple1 has no TESTED row; same for 400002 (altair).
Please fix now, before anyone rebuilds: identify the examples by (entry_id, form_id, position) or by a subquery on the entry and the title, never by an autoincrement id; same for every other UPDATE/INSERT of your generators that relies on a generated id of a table whose INSERTs give no id (check parameter, syntax_form, form_action, key_code...). Give explicit ids in your block (500000+) wherever you need to refer to a row from another file. Then rerun the scratch build and check `SELECT layer_id, count(*) FROM v_entry_review_gap GROUP BY 1`: only your layers (5xxxxx) may be listed from your TESTED rows. Report the new md5.
Id rule of the project (docs/rules/id-blocks.md): each chat writes only in its own id block; an UPDATE by a generated id breaks it.

## Decisions to log

None.

## Not verified

Whether other statements of your generators do the same.

## Contradictions

Examples of Apple I and Altair carrying TESTED and a COMX expected_result.
