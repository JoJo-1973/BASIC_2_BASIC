---
owner: chat "Documentazione"
scope: newest decisions (one line each) and the index of the decision files by topic; the older decisions are in docs/decisions/
status: stable
last_review: 2026-12-12
cap: 40 KB (append-only log)
---

# Decision log

Format, one line each, newest at the bottom:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision moves to `docs/archive/DECISIONS_superseded_*.md` with the decision that replaces it. **Newer decisions win**: the ones below are newer than every decision in `docs/decisions/`.

New decisions are appended here. When this file passes 12 KB, Documentazione moves the oldest ones to the topic file they belong to (nothing is dropped).

## Decisions by topic: read the file of your topic besides this one

| File | Topic | Decisions |
|---|---|---|
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 51 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 28 |
| `docs/decisions/site-panels.md` | Site: dialect page panels and keys (D-0230 to D-0289) | 20 |
| `docs/decisions/schema-editing-characters.md` | Schema: editing, operators, characters, markets (D-0240 and later) | 23 |
| `docs/decisions/schema-editing-characters-2.md` | Schema: characters, glyphs, keyboards, errors, newer (D-0316 and later) | 23 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 31 |
| `docs/decisions/schema-editing-characters-3.md` | Schema: characters, glyphs, Unicode and character sets, newer (D-0358 and later) | 24 |
| `docs/decisions/rights.md` | Rights, licences and third-party material (D-0378 and later) | 8 |
| `docs/decisions/schema-editing-characters-4.md` | Schema: characters, names of codes, ASR-33, newer (D-0398 and later) | 10 |
| `docs/decisions/evidence-and-review.md` | Evidence, verified, Rule T and review of entries (D-0417 and later) | 11 |
| `docs/decisions/schema-features-and-sources.md` | Schema 2026-12-27: feature lists, keys, parties, page and location, evidence, control names, sources, SIMH (D-0432 to D-0452) | 20 |
| `docs/decisions/schema-sources-keyboards.md` | Schema and process 2026-12-27/28: control names, fact_source, references, source register, SIMH, glyph evidence, keyboards (D-0453 to D-0485) | 33 |
| `docs/decisions/site-evidence-ceiling.md` | Site panels A61-A78, music, ceiling of the evidence (D-0486 to D-0519) | 34 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 32 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0520 | 2026-12-26 | user | every COMX-35 test point is closed before Apple I and ZX80 start; Dartmouth may run in parallel (one emulator run at a time) | [test-run-practice](rules/test-run-practice.md)
D-0521 | 2026-12-28 | user | tests and emulators never run at the same time; the COMX queue goes first and Dartmouth takes the free slots (Run queue in `tests/PROCEDURE.md`) | [test-run-practice](rules/test-run-practice.md)
D-0522 | 2026-12-29 | user | automatic key feeding of USB MON and USB DMON is deferred to a future session (debugger sessions D07-D09 in `tests/PROCEDURE.md`); the plotter investigations (graphics commands draw nothing in the plotter window) are on hold | [test-run-practice](rules/test-run-practice.md)
D-0523 | 2026-12-29 | user | hand-run (`-Hold`) cases print in the PowerShell window what to press before the case is declared finished; control passes to the user after 15 s; a photo of the whole desktop is taken after Enter | [test-run-practice](rules/test-run-practice.md)
D-0524 | 2026-12-30 | user | a test generator removes only the cases of its own block and takes a free id prefix (rule proposed by Test; older generators sharing a prefix are to be aligned by Test) | [test-run-practice](rules/test-run-practice.md)
D-0525 | 2026-12-30 | user | G8: a key is written as on its key cap (a letter alone in capital, a shifted one `SHIFT + S`) and the code is told in the text | [STYLE_SITE](STYLE_SITE.md)
D-0526 | 2026-12-30 | user | an operator that no source gives a precedence gets one deduced from its behaviour, evidence INFERRED (Apple-1 substring subscript: highest level, to be tested on POM1; Altair 8K 2.0 unary plus: same as the unary minus); check A21 is unchanged | [style-other-pages](site/style-other-pages.md)
D-0527 | 2026-12-30 | user | section "Ready for your verification" (rule A77) in the Gaps page and a line in Progress, derived from the data: manual facts need a source, inferred facts are not listed by themselves | [style-other-pages](site/style-other-pages.md)
D-0528 | 2026-12-30 | user | only Organizzazione writes `verified = 1`, and only when the user asks, in `data/verified.csv` applied last by `build_database.py` through `tools/verify.py`; every other chat keeps `verified = 0`; a row whose evidence changed since the verification is reported stale and not applied | [project-rules](rules/project-rules.md)
D-0529 | 2026-12-30 | user | the blocks B16-words (43 cases), B21-edit (28) and B22-constants (13) are regenerated in `tests/comx35/tests.json` with the same ids and Cnnnn (results in the block folders intact; `tests.json` 2785 to 2869 cases) | [test-run-practice](rules/test-run-practice.md)
D-0530 | 2026-12-30 | user | the literal cases of B06-renumber (5), B07-colour (3) and B00-errors (4) are restored in `tests.json` (2881 cases); B19-v104 is not regenerated (a rerun would replace 64 current cases with new ids); 378 ids of `names.json` still have no case | [test-run-practice](rules/test-run-practice.md)
D-0531 | 2026-12-30 | user | 326 ids of `tests/comx35/names.json` with no case and no reference elsewhere are removed (52 referenced ones stay); `names.json` keeps a `next` counter (3260) so that a removed id is never reused; the files of the removed ids moved to `_to_delete/test/orphan_ids/` | [test-run-practice](rules/test-run-practice.md)
D-0532 | 2026-12-30 | user | the ZX80 block uses the explicit id range 90001-99999 for example, feature, entry_error and error_rule; a row of `data/verified.csv` is keyed by id and by a content fingerprint (every column except id, verified and notes), so shifted ids are reported stale and never applied to another row | [id-blocks](rules/id-blocks.md)
D-0533 | 2026-12-30 | user | a view lists the facts whose evidence is above their ceiling (`v_above_ceiling`), created at build by `tools/ceiling.py` from `fact_table`, `machine.test_means` and `test_limit` | [evidence-ceiling](schema/evidence-ceiling.md)
D-0534 | 2026-12-30 | user | facts with evidence above their ceiling are an anomaly shown in the Gaps page (section Above ceiling) and in Progress, not counted in the total (rule A78); the key shown for a letter code is the capital letter of the key cap, never the lower-case character | [style-other-pages](site/style-other-pages.md)
D-0535 | 2026-12-30 | user | classification of the 81 tables in `fact_table` approved as is (BEHAVIOUR 57, STATIC 14, DOCUMENT 10); anomalies are corrected in the data of the owner chats, not by changing the nature of a table | [evidence-ceiling](schema/evidence-ceiling.md)
D-0536 | 2026-12-30 | user | the programs of the chat GE-235 are archived by Test in `tests/dartmouth/ge235/` (`Gnn-slug.bas`, index `INDEX.csv`); probes for DTSS-Win are cases of `tests/dartmouth/tests.json` (block `Z-ge235`, generator `tools/testsuite/gen_dartmouth_ge235_cases.py`) with Tnnn names; emulator results are INFERRED, DTSS-Win logs are outcome OBSERVED | [test-run-practice](rules/test-run-practice.md)
D-0537 | 2026-12-28 | user | the map SOURCE_BLOCKS of `build_site.py` and `tools/refs.py` is replaced by the column `source_block` of `machine` and `dialect` (block of the ids of the sources the rows of the system cite, only when it differs from the block of its own ids; NULL = the block of the id) | [id-blocks](rules/id-blocks.md)
D-0538 | 2026-12-30 | user | the ceiling of the evidence is also computed per dialect, counting only the machines that host it (`v_fact_ceiling_dialect`, `v_above_ceiling_dialect`, used by the Gaps page of a dialect) | [evidence-ceiling](schema/evidence-ceiling.md)
D-0539 | 2026-12-30 | user | accepted gaps of the site check: A11 for 11 Dartmouth entries (the manuals name no error) and G13, the year of the COMX Expansion Box Manual (empty until a source gives it); the checks keep reporting them | [generator-rules-status](site/generator-rules-status.md)
D-0540 | 2026-12-30 | comx35 | COMX-35 rows without a readable source are INFERRED, not MANUAL (12 rows lowered; 77 `fact_source` rows added for the rest) | [project-rules](rules/project-rules.md)
D-0541 | 2026-12-31 | apple1, organizzazione | in a generator with verified rows (`data/verified.csv`), a new row of a table with automatic ids is written after the existing rows (explicit ids where possible), so that the ids of verified rows do not shift | [data-generators](rules/data-generators.md)
D-0542 | 2026-12-31 | dartmouth | the compiler of February 1965 does not tokenize (listing BA-1: characters read one per word, blanks outside quotes deleted, statement classified by its first letter); `LINE_MAX_TOKENS` = "Not applicable" for the 2nd and 3rd edition layers (200002, 200003), no row for the 1st and 4th edition | [dartmouth-limits-and-errors](systems/dartmouth-limits-and-errors.md)
D-0543 | 2026-12-31 | user | the test suites run in `C:\B2B_runs` (outside Documents, so the ransomware protection of Windows does not block the emulator copies); volatile, organized freely by Test and Emulatori, results archived in the project by the usual procedures; each chat asks the user for access | [test-run-practice](rules/test-run-practice.md)
D-0545 | 2026-12-31 | dartmouth | examples, entry errors, features and procedures of the Dartmouth block raised to TESTED from seqJ (DTSS-Win) | [dartmouth-limits-and-errors](systems/dartmouth-limits-and-errors.md)
D-0546 | 2026-12-31 | dartmouth | Rule T reviews of the 47 Dartmouth entries written; `v_entry_review_gap` of the Dartmouth block closed | [rule-t](rules/rule-t.md)
D-0547 | 2026-12-31 | user | general rule: the owner chats ask Test (and possibly Emulatori) for the test suites, and write the conclusions themselves once they have the results from Test or Emulatori | [test-suites](rules/test-suites.md)
D-0548 | 2026-12-31 | dartmouth | `LINE_MAX_CHARS` answered for the layers 200002 and 200003 ("No limit seen up to 200 characters", TESTED; the characters 82-84 are special at RUN); layer 1 not answered; HELLO is not ignored on DTSS-Win (it asks USER NO.--) and UNSAVE deletes only the program in memory | [dartmouth-limits-and-errors](systems/dartmouth-limits-and-errors.md)
D-0549 | 2026-12-31 | dartmouth | the rule D-0544 (TESTED only if the manual and DTSS-Win agree) is applied to the Dartmouth rows raised from DTSS-Win in seqJ | [rule-t](rules/rule-t.md)
D-0550 | 2026-12-31 | user | for ALL the Dartmouth layers (1st to 5th edition) a row raised from DTSS-Win (compiler of February 1965, matching no documented edition) is TESTED only when the manual of that edition states the fact and DTSS-Win agrees; otherwise MANUAL or INFERRED with the difference in the notes (replaces D-0544) | [rule-t](rules/rule-t.md)
D-0551 | 2026-12-31 | user | all the Dartmouth rows (layers 200001-200005 and their entries, forms and parameters, id block 200000-299999) with evidence MANUAL or TESTED are verified = 1 through `data/verified.csv` (1388 new rows, 1769 in all); INFERRED rows are not | [project-rules](rules/project-rules.md)
