---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: generated ids and cross-file UPDATEs
status: done
---

## What

Found with the Rule T view: a generator (comx35) updated examples by a generated id; in the full build the ids belong to other chats. Please add to docs/rules/id-blocks.md: a row of a table whose INSERT gives no id has an id that depends on the load order; no generator may refer to it by number from another statement or file; use explicit ids in the own block or select by (entry_id, form_id, position).

## Decisions to log

- 2026-12-27 | organizzazione | generators never refer to rows by a generated id (autoincrement): explicit ids in their own block or a selection by natural key | data/*.py

## Not verified

Other generators with the same pattern.

## Contradictions

None.
