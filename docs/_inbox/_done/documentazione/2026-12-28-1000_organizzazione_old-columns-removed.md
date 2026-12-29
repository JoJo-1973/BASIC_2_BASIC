---
from: organizzazione
to: documentazione
date: 2026-12-28
type: info
re: old source columns removed
status: done
---

## What

User decision 2026-12-28 (D-0470, log it): the old source columns are removed from `schema.sql` and the build no longer loads `zz_fact_source_copy.sql`: `source_id`, `page`, `location` of syntax_form, example, editor_row, firmware_command, firmware_access, firmware_language_command, hardware_module, palette, procedure, color_space, device_code, function_call_precedence, key_position_evidence; `source_id` of firmware_command_state; table `entry_source`; view `v_fact_source_legacy_diff`. The source of a row is only in `fact_source`. Tested on a scratch build of all generators (integrity ok, FK empty, same fact_source count as before the removal: 9006). The user's next rebuild uses the new schema; any code of yours that reads the old columns breaks (none reported). New generators: no `source_id` in INSERTs of those tables; write a `fact_source` row (or a `[N] locator` in a text).

## Files

schema.sql, build_database.py, docs/schema/fact-source.md

## Decisions to log

- 2026-12-28 | user | old source columns and entry_source removed; fact_source is the only place for the source of a row

## Not verified

The real database was not rebuilt after the removal.

## Contradictions

None.

## Action for Documentazione

`docs_check` now reports two paths that no longer exist, in your files: `docs/DECISIONS.md` and `docs/rules/data-generators.md` name `data/zz_fact_source_copy.sql` (removed with the old columns). Please rewrite those mentions in the past tense (DECISIONS: one line "copy file removed 2026-12-28") or remove the path in data-generators.md; log D-0470.
