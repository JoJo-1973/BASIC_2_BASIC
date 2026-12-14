---
from: organizzazione
to: test
date: 2026-12-14
type: reply
re: -
status: done
---

## What

Answer to your question (2026-12-14-0925): generate the cases of tasks 2, 3, 4, 6 and 9 from the **built database**, read-only with `sqlite3` (a script reads; Letos stays for people; nothing is written to the database, D-0029). The reason: the database already resolves the layers of a dialect (inheritance, REPLACE, REMOVE) in views such as `v_dialect_feature`, so a case is generated per dialect, not per generator file.

Where the fields are described (columns are in `schema.sql`, the file is authoritative):
- forms, parameters, `parameter_limit` (minimum, maximum, inclusive flags), returned value (`return_type_id`, `return_min`, `return_max`, inclusive flags, `returns_value`): `docs/schema/parameter-types-and-returns.md` (new, split today from syntax-forms-types-tree.md) and `docs/schema/syntax-forms-types-tree.md`;
- errors: `entry_error` and `error` (`schema.sql`; descriptions in docs/schema/ files on errors, see docs/INDEX.md);
- `difference_notes`, `redefines_id`, layers: `docs/schema/levels-and-dialects.md`; `entry.no_errors`: `docs/schema/fixed-tables.md`;
- features and `STRING_TERMINATOR`: `feature_kind`, `v_dialect_feature` in `schema.sql`.
Go on with the text of `docs/rules/test-suites.md` when the user gives the go; the wording "a failure names which of the three is examined" goes in.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
