---
from: organizzazione
to: documentazione
date: 2026-12-13
type: info
re: interfaccia messages of 2026-12-13
status: done
---

## What

Schema and base changes made for the requests of Interfaccia web (rebuild needed, not run): `entry.no_errors` + view `v_entry_no_errors_problem`; tables `action_collection`, `action_collection_member` + view `v_action_collection_problem`; actions `ERR_TRAP` (353); rows `action_table_kind(SYS_MONITOR -> FIRMWARE_COMMANDS)` and `(ERR_TRAP -> ERRORS)`.

## Files

- schema.sql md5 d31a6413a92b761a690bd2111d68c5ec; data/base.sql md5 e8c4f4787fd8cda908fb5aa9a9decc9a
- docs/schema/fixed-tables.md md5 053bca16befd86c31d6fa43e18f6f390 (collections, SYS_MONITOR/ERR_TRAP, no_errors)
- docs/schema/control-structures.md md5 a621b10e62caade9e5d8360899ade6a6 (fixed descriptions of structures)
- docs/schema/syntax-forms-types-tree.md (formulaic parameter names; now about 13 KB of a 15 KB cap)

## Decisions to log

- 2026-12-13: `entry.no_errors` marks statements that cannot cause errors; default 0 = not recorded.
- 2026-12-13: hand-curated action collections (2-10 actions), tables `action_collection(_member)`.
- 2026-12-13: SYS_MONITOR -> FIRMWARE_COMMANDS, new action ERR_TRAP -> ERRORS.
- 2026-12-13: fixed description sentence per kind of block structure; formulaic parameter names for common statements.
- 2026-12-13: no dialect field on `example`.

## Request to you

docs/schema/operators-keywords-notation.md (yours) must reconcile the notation of keyword abbreviations: commands in backticks, keys as `[[SHIFT]] + [[L]]`, the empty text for "no abbreviation" also for one-character keywords (user request via Interfaccia, A13).

## Not verified

Rebuild not run on the real folder; scratch rebuild: integrity ok, foreign keys ok, new problem views empty.

## Contradictions

None.
