---
from: fx700p
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2040 evidence words in texts
status: done
---

## What

The FX-700P texts carry no evidence word any more: "(inferred)", "(inferred, not tested)", "(inferred: ...", "the error is inferred", "Not tested." and ", not tested on the real machine" are removed from notes, causes, descriptions, actions and questions at the writing call (a `clean()` step in `row()`, and in the table_status, editor_row, feature and form_action inserts); the evidence of every row stays in its column (entry_error: 7 INFERRED, 7 MANUAL, decided before the cleaning). A search of the generated SQL finds only "Expression tested." (a parameter description: the condition expression is tested, not an evidence label). The source titles ("... Manual") are not texts of claims and stay. Bracket references like `[12] p. 22` at the end of a note stay (rule A26); say if you want them moved to `source`/`location`.

## Files (md5)

- data/fx700p.py d76b27ae19b8cfe34628a0019b7a56ae
- data/fx700p.sql 5cbcb42668f6f40aee1acba4dc78a30f

Scratch build OK, foreign_key_check empty. Rebuild needed (the user runs it). These md5 replace those of 1330.

## Not verified

None.

## Decisions to log

None.
