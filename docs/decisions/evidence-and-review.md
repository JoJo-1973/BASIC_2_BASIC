---
owner: chat "Documentazione"
scope: Evidence, verified, Rule T and the review of entries, decisions from D-0417 moved from docs/DECISIONS.md; the rules are in docs/rules/project-rules.md and docs/rules/rule-t.md
status: stable
last_review: 2026-12-27
cap: 15 KB
---

D-0417 | 2026-12-26 | user | evidence and verified exist only on the tables that hold facts that can be wrong, not on structural or taxonomy tables (dialect, layer, firmware, charset, machine, source, lineage...); verified = 1 is set by the user in the generators, Claude writes 0; added to keyword, token, entry, error, key_code, color, screen_code, editor and block tables, abbreviation, attribute, character_mode and more | schema.sql
D-0419 | 2026-12-26 | user | every owner brings all the evidence of the rows of their generators to INFERRED, TESTED or MANUAL (no NULL left except where a value does not apply); the chats Test and Emulatori are the tool to get TESTED | all generators
D-0420 | 2026-12-26 | Organizzazione | examples carry evidence like the other facts: example.evidence (MANUAL / TESTED / INFERRED, NULL = not assessed) says how the expected_result is known (asked by comx35) | schema.sql
D-0421 | 2026-12-26 | Dartmouth | evidence rules of the Dartmouth and ASR-33 rows: stated by a manual or listing = MANUAL; run on DTSS-Win = TESTED; written without a run or only from a secondary source (Wikipedia page) = INFERRED; no NULL left; 146 INFERRED examples wait for a run on DTSS-Win | data/dartmouth.py, data/asr33.py
D-0422 | 2026-12-26 | Organizzazione | blank glyphs with no code point keep NULL in glyph.unicode_evidence (not applicable: there is no match to assess); evidence is complete on altair, apple1, comx35, dartmouth, fx700p, zx80 (rebuild needed) | data/*.py
D-0423 | 2026-12-26 | user | MANUAL, TESTED and INFERRED say where a fact comes from, not a scale of reliability; no extra value for machine against emulator tests | docs/rules/project-rules.md
D-0427 | 2026-12-26 | COMX-35 | all COMX rows get MANUAL, TESTED or INFERRED (D-0419), then verified by the user; the generator data/comx35_900_evidence.py sets them by rule, with the Emma results read from data/sources/comx35/coverage_*.csv | data/comx35_900_evidence.py
D-0428 | 2026-12-26 | user | Rule T: a fact becomes TESTED only after the review of all the properties of its entry (syntax, parameter types, limits, return type, errors, effect, state dependence, version differences) with a mandatory battery of cases; a result counts only for the same dialect, version and configuration; default check for every dialect of every machine, past, present and future | docs/rules/rule-t.md
D-0429 | 2026-12-26 | Organizzazione | Rule T is checkable by default: table entry_review (entry, one of 8 properties, CONFIRMED / CORRECTED / NOT_COVERED, date, source) and view v_entry_review_gap (entries with a TESTED fact and fewer than 8 review rows), valid for every system | schema.sql
D-0431 | 2026-12-27 | Organizzazione | generators never refer to rows by a generated id (autoincrement), because in the full build it depends on the load order: explicit ids in their own block or a selection by natural key (entry_id, form_id, position); found with the Rule T view | docs/rules/id-blocks.md
D-0441 | 2026-12-27 | user | glyph.evidence says where the bitmap comes from: ROM = MANUAL (dump and md5 in the source of the charset), RECONSTRUCTED = INFERRED, TESTED only for a whole charset after a pixel comparison of an emulator or machine screenshot with the stored bitmaps; the check proves code-to-glyph mapping, dot order and inversion, not the dump; a glyph that differs is a correction | schema.sql, unicode generators
