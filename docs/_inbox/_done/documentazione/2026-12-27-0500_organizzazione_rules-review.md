---
from: organizzazione
to: documentazione
date: 2026-12-27
type: request
re: rules-review
status: done
---

## What

Review of the rules against the two rules approved on 2026-12-27 (adding a dialect: a source read and an `evidence` on every row written, never NULL, only the tables that apply; coverage = completeness, reliability raised separately: INFERRED -> MANUAL/TESTED, Rule T). I read PROJECT.md (rules), docs/rules/project-rules.md, rule-t.md, test-suites.md, types-filling-order.md, data-generators.md, shared-files.md, extraction-checklist.md and searched docs/rules and docs/schema by keyword. Not read in full: chat-messages.md, files.md, id-blocks.md, rights-and-licence.md, the files of docs/schema owned by others. Nothing was deleted or archived.

Your files, proposals (each needs your decision; superseded text goes to docs/archive/ with the date, user confirms):
1. Duplicated: the evidence/Rule T text is in PROJECT.md rule 6, project-rules.md ("Evidence"), rule-t.md and extraction-checklist.md ("General rules"). Keep ONE text (the "Evidence" paragraph of project-rules.md, from which the site explains the three values) and turn PROJECT.md rule 6 into a one-line pointer.
2. Out of date, project-rules.md "Evidence": it says dialect, layer, firmware, charset, machine, source have neither `evidence` nor `verified`; today firmware, machine, glyph, feature and 22 more tables have `evidence` (list in schema.sql); NULL is "not assessed" but the rule is now no NULL; "An error from parameter.error_code counts as verified only if the parameter is TESTED" to re-check now that entry_error and error_rule have their own `evidence`.
3. rule-t.md: add the scope for the tables without entry_review: a row is TESTED only if the test covered that very row. Add the glyph rule (ROM = MANUAL, RECONSTRUCTED = INFERRED, TESTED per whole charset after a pixel comparison).
4. features-and-examples.md: "NULL = not assessed" (example.evidence) to remove; features now have `evidence` (value_mode FREE / LIST / MULTI, closed lists in table feature_value, kinds with several values at once = MULTI with one row per code; view v_feature_value_problem, v_feature_multi_problem); the paragraph on STRING_STORAGE and ARRAY_BASE answers is "to verify" content that belongs in the dossiers.
5. shared-files.md: step "(2) delete the doc from the Project with project_delete" conflicts with "nothing is deleted without the user's confirmation"; PROJECT.md rule 1 and shared-files "Where the files live" repeat each other (a fact in two files drifts).
6. types-filling-order.md and data-generators.md: no contradiction; add one line that every row written carries its source and `evidence` (rule 1 of the general rules).
7. keyboard-codes.md, colour-and-palettes.md, lexicon-and-syntax.md, entry-usage-and-implementation.md, operators-keywords-notation.md, variable-types-and-base-marks.md, control-codes.md (yours): only the keyword search was done; no evidence statement found that contradicts the new rules, except that `color`, `palette_entry` and `palette_selector` evidence is not described in colour-and-palettes.md (see machine-page.md, which I updated).
Done by me (docs/schema, mine; last_review 2026-12-27): machine-page.md, hardware-modules.md, firmware.md, fixed-tables.md (evidence of entry_error/error_rule; new section "Sources: page and location"), parameter-types-and-returns.md, syntax-forms-types-tree.md, character-model.md (glyph.evidence rule).
Still to do on my side: lineage.md, editing.md, levels-and-dialects.md, control-structures.md, storage-actions.md, typical-queries.md, action-rules-and-special-entries.md, formulaic-parameters.md (read for stale evidence statements; none found by keyword search).

## Decisions to log

None new (the proposals above wait for the user's confirmation).

## Not verified

Files not read in full are listed above.

## Contradictions

See the list in What.
