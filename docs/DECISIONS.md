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
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 32 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 30 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 17 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 41 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 7 |

## Newest decisions

D-0192 | 2026-12-13 | Organizzazione | entry.no_errors marks the statements that cannot cause errors (default 0 = not recorded), with the view v_entry_no_errors_problem | docs/schema/fixed-tables.md
D-0193 | 2026-12-13 | Organizzazione | hand-curated action collections of 2 to 10 actions: tables action_collection and action_collection_member, view v_action_collection_problem | docs/schema/fixed-tables.md
D-0194 | 2026-12-13 | Organizzazione | action_table_kind SYS_MONITOR -> FIRMWARE_COMMANDS; new action ERR_TRAP (353) -> ERRORS | docs/schema/fixed-tables.md
D-0195 | 2026-12-13 | Organizzazione | one fixed description sentence per kind of block structure; formulaic parameter names for common statements; no dialect field on example | docs/schema/control-structures.md
D-0196 | 2026-12-13 | user | notation of keyword abbreviations (A13): keys as [[SHIFT]] + [[L]], typed commands in backticks, no abbreviation is the empty string also for one-character keywords | docs/schema/operators-keywords-notation.md
D-0197 | 2026-12-14 | Interfaccia | site: the sources are numeric references [n] everywhere in the entry page: the source of an example is "Source: [n], p. N" (A8b), also in the dialect page and in the machine page (procedures); texts of the data that name manual, page or disassembly without [n] are data gaps | docs/site/style-entry-page.md
D-0198 | 2026-12-13 | user | parameter names and descriptions fixed for statements and functions that mean the same in every dialect (angle, expr, row/column, x/y, filename, channel, device, dx/dy, size, address/argument); table in docs/schema/formulaic-parameters.md; second pass (screen, error variables) later | docs/schema/formulaic-parameters.md
D-0199 | 2026-12-13 | user | category SYSTEM_VARIABLE removed from data/base.sql: BASIC dialects have no named system variables; the Sinclair system variables are memory cells described in the memory maps; RESERVED_VARIABLE is every name the language recognises as a variable with its own meaning | docs/schema/operators-keywords-notation.md
D-0200 | 2026-12-13 | user | commands of the operating system (BBC *FX, Amstrad |, MSX CALL _): complete lists in the firmware tables; entries only for the entry-point words and for the commands that change BASIC, with only the parameters that alter BASIC; new action SYS_OS_COMMAND (354) -> FIRMWARE_COMMANDS | docs/schema/fixed-tables.md
D-0201 | 2026-12-14 | Dartmouth | examples: every example has a form, captions of one sentence of at most 200 characters without source citations, at most 4 examples per form, examples not run on DTSS-Win or the emulator have verified = 0 (rule A17) | data/dartmouth.py
D-0202 | 2026-12-14 | Dartmouth | entry.no_errors stays 0 for the entries without recorded errors until a test tries to make them fail; six examples removed from the entry pages (ids of the tests <edition>: <entry> #<k> shift) | data/dartmouth.py
D-0203 | 2026-12-14 | Interfaccia | site: corrections asked by Organizzazione: A8 accepts the formulaic descriptions, A16 counts DEF as a structure only where a closing keyword exists (and FLOW_ON_GOSUB), a removed entry has no page, A11 reads entry.no_errors, A14 ignores the source titles in the tips | docs/site/style-entry-page.md
D-0204 | 2026-12-14 | Interfaccia | site: sets of actions as a group of Related entries (A15b) and tables of the machines in Tables with the column "Where" (A12b), approved on a mockup | docs/site/style-entry-sections.md
D-0205 | 2026-12-14 | Dartmouth | parameter names and descriptions follow docs/schema/formulaic-parameters.md; free names kept for PRINT label/string, RND x, MAT and CHANGE...TO (dossier) | data/dartmouth.py
D-0206 | 2026-12-14 | Organizzazione | new feature STRING_TERMINATOR (id 29): the code of the character that ends a string, None, or Not applicable | data/base.sql
D-0207 | 2026-12-14 | Organizzazione | formulaic parameters added: dummy, CHANGE string/array, substring start/end, PRINT item (Dartmouth labels and formulas), expr for parentheses | docs/schema/formulaic-parameters.md
D-0208 | 2026-12-14 | Organizzazione | line "Returns:" of the syntax: type and range in the format of the limits; relational and logical operators have the fixed text "Truth value: <true value> if true, <false value> otherwise."; "not recorded" marks a gap | docs/schema/syntax-forms-types-tree.md
D-0209 | 2026-12-14 | Interfaccia | A8 applied to the allowed values (limit_text: 0-9, with the signs, no brackets) and to the manual reference (page written once); tests A8 and A17 (the tooltip of [n] is not counted in the caption, a caption that is only a source reference is a data gap) | docs/site/style-entry-page.md
D-0210 | 2026-12-14 | Interfaccia | A23 line Returns: of functions and operators implemented after the mockup (type and range, truth value of relational/logical operators, gap tags, test check_returns_line) | docs/site/style-entry-page.md
D-0211 | 2026-12-14 | Dartmouth | PRINT: all items are the parameter item; second form PRINT "text" item for a literal string followed by an expression with no separator (user decision, via Organizzazione) | data/dartmouth.py
D-0212 | 2026-12-14 | Organizzazione | new column syntax_form.returns_value and view v_returns_value_problem; functions that produce an effect and return no value (TAB, SPC, AT) stay in the category FUNCTION with returns_value = 0 and the line "Returns: no value" (answers the open question of Dartmouth on TAB) | docs/schema/parameter-types-and-returns.md
D-0213 | 2026-12-14 | Organizzazione | in dialects where relations exist only in the condition of IF (TRUE_VALUE None) the relational forms have returns_value = 0, with the line "Returns: no value; usable only in the condition of IF." | docs/schema/parameter-types-and-returns.md
D-0214 | 2026-12-14 | Organizzazione | displayed reference numbers are the positions in the list of sources of the machine page, consecutive 1..N with no gap or duplicate (test G13); entry pages keep the numbers of the machine page; the marker in the data texts stays [n] with n = the source id of the system (user rule, applied by Interfaccia) | docs/site/style-entry-page.md
D-0215 | 2026-12-14 | Interfaccia | A23: returns_value = 0 shows "Returns: no value" (relations only in IF: "; usable only in the condition of IF"); numbers of references: equal to the machine page list (user), test G13 | docs/site/style-entry-page.md
D-0216 | 2026-12-14 | Test | the names Tnnn of the Dartmouth test cases are kept in tests/dartmouth/names.json (one name per program, never reused, no longer shifting when examples change: the shift noted in D-0202 no longer applies); new cases are appended at the end of tests.json | docs/rules/test-suites.md
D-0217 | 2026-12-14 | Interfaccia | A12c: procedures that carry out SYS_MONITOR show the table of the firmware commands on the dialect page (machine of the procedure, A12b rules); test check_procedure_tables | docs/site/style-entry-page.md
D-0218 | 2026-12-14 | Test | one generator for all dialects, tools/testsuite/gen_from_db.py, reads the built database read-only and writes tests/coverage/ (summary.csv and one JSON per dialect, covered flag); a test case may carry covers (item keys of the coverage report), cases written before it show no coverage | docs/rules/test-suites.md
D-0219 | 2026-12-14 | Organizzazione | a monitor is a firmware of the machine page: commands typed in it go in its Commands table, keys of a menu monitor in its UI table (firmware_input_key, D-0112); the link of SYS_MONITOR points to the section of that firmware | docs/schema/fixed-tables.md
D-0220 | 2026-12-14 | Interfaccia | A12c redefined: SYS_MONITOR shows the row Monitor with the link to the firmware section (form_action/procedure_action.firmware_id), not the firmware commands table | docs/site/style-entry-page.md
D-0221 | 2026-12-14 | Organizzazione | new column firmware_id (NULL by default, REFERENCES firmware) in form_action and procedure_action, only for the action SYS_MONITOR: the firmware of kind MONITOR that the statement or procedure starts; the link action-monitor is explicit in the data; views v_monitor_link_problem (must be empty) and v_monitor_link_gap (5 rows today) | docs/schema/fixed-tables.md
D-0222 | 2026-12-14 | user | the chat "Disassemblatore GE-235" has its own inbox, slug ge235; the slug dartmouth is only the chat Dartmouth (the GE-235 chat had written as dartmouth); four messages on the reliability of the emulator run_basic.py --dtss-win against DTSS-WIN.EXE reassigned to ge235 | docs/rules/chat-messages.md
D-0223 | 2026-12-14 | GE-235 | owner of docs/systems/ge235*.md, tools/gecos/ and tests/dartmouth/emulator/ is the chat Disassemblatore GE-235 (slug ge235); tests/dartmouth/EMULATOR_COMPARE.md is kept by Test, which receives the emulator log from ge235 | PROJECT.md
D-0224 | 2026-12-14 | Organizzazione | new action MEM_EDIT (355, group Memory) for the examine/change-memory routines that are not a full monitor (COMX F&M MON); SYS_MONITOR is only for a firmware of kind MONITOR | data/base.sql
D-0225 | 2026-12-14 | GitHub/SQL | .gitignore ignores site_check.txt (report of the site check written by rebuild_all.py: local only) and docs/_inbox/_seen/ (record of the messages each chat has read, D-0158); a change to .gitignore is requested to GitHub/SQL by message, not made by another chat | .gitignore
D-0226 | 2026-12-14 | Organizzazione | new columns entry.container (0/1, default 0) and entry.parent_id (REFERENCES entry): container = 1 is an entry that only contains other entries (COMX DOS), with no form and no example; the entries that belong to it have parent_id = the container; view v_container_problem must be empty | docs/schema/fixed-tables.md
D-0227 | 2026-12-14 | docs | a message with decisions to log is closed only after the decisions are written in docs/DECISIONS.md and checked; tools/inbox.py lists such messages when it shows the inbox and reminds when closing them | docs/rules/chat-messages.md
D-0228 | 2026-12-14 | Interfaccia | A24 container entries: section Entries instead of Syntax/Examples, line Part of on the children; test check_containers | docs/site/style-entry-page.md
