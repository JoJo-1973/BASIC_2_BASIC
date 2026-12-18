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
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 34 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 28 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 26 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 46 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 9 |

## Newest decisions

D-0227 | 2026-12-14 | docs | a message with decisions to log is closed only after the decisions are written in docs/DECISIONS.md and checked; tools/inbox.py lists such messages when it shows the inbox and reminds when closing them | docs/rules/chat-messages.md
D-0228 | 2026-12-14 | Interfaccia | A24 container entries: section Entries instead of Syntax/Examples, line Part of on the children; test check_containers | docs/site/style-entry-page.md
D-0229 | 2026-12-14 | user | the dialect names stay (Apple I BASIC C, D...): the relation between the revisions of a dialect (Apple I BASIC A, B -> C -> D) is shown on the dialect page from the lineage and in a fixed sentence in the notes of the dialect, not by renaming (the word "Revision" is in no source) | data/apple1.py
D-0230 | 2026-12-14 | Interfaccia | A25 header of the dialect page (kind, description, facts); new field dialect.description requested; test check_dialect_header | docs/site/style-entry-page.md
D-0231 | 2026-12-14 | Interfaccia | A26 source reference after the full stop ("text. [1]"), never "(source [1])"; link_refs rewrites the old form; test check_reference_placement | docs/site/style-entry-page.md
D-0232 | 2026-12-14 | Interfaccia | A25b header rows Predecessors/Successors from lineage_edge VERSION (message of Organizzazione 1640 done) | docs/site/style-entry-page.md
D-0233 | 2026-12-14 | user | G14 when in doubt, ask: show the case, propose alternatives, wait for the user choice, then change and report (valid for everything) | docs/STYLE_SITE.md
D-0234 | 2026-12-14 | Interfaccia | A27 section Ancestors and descendants of the dialect page: Family line, groups Parents/Earlier and Children/Later, kind tag, no known copy | docs/site/style-entry-page.md
D-0235 | 2026-12-14 | Interfaccia | A28 entry list of the dialect page: header row, count per category, "Showing n of N", tag container, legend of the tags | docs/site/style-entry-page.md
D-0236 | 2026-12-14 | Interfaccia | the rules of the dialect page (A25, A25b, A27, A28) move to docs/site/style-dialect-page.md; style-entry-page.md was at 90% of its cap | docs/site/style-dialect-page.md
D-0237 | 2026-12-14 | user | the custom tables (custom_table, 28 rows, all COMX-35 layers) are no longer shown on the dialect page; their information is in the firmware cards of the machine page | templates/dialect.html
D-0238 | 2026-12-14 | user | the custom tables are removed from the diagnostics page too (they were shown on no other page: the machine page uses only the ROM layout table to compute the address range of the firmware card) | templates/diagnostics.html
D-0239 | 2026-12-14 | Interfaccia | A29 table bar of the dialect page: groups Language/Codes/Memory/Optional, mandatory tables grey when missing, Color codes panel from the machine data, no Tokens with no effect panel, no custom tables; Variables in memory and Structures in memory as panels of their own | docs/site/style-dialect-page.md
D-0240 | 2026-12-14 | user | formal model of data types, variable types and parameter types (nine standard types, generic and specific literals, rule expression > literal > specific literal): request sent to Organizzazione; open points asked to the user | docs/_inbox/organizzazione/2026-12-14-2045_interfaccia_types-formalization.md
D-0241 | 2026-12-14 | user | parameter natures FUNCTION_NAME and PROGRAM_AREA, variable kind role FORMAL_PARAMETER (implemented by Organizzazione; rebuild needed) | docs/schema/parameter-types-and-returns.md
D-0242 | 2026-12-17 | user | table kind DEVICE_CODES is optional: excluded from the table_status gap check | docs/_inbox/organizzazione/2026-12-17-1155_interfaccia_device-codes-check.md
D-0243 | 2026-12-14 | Organizzazione | formal model of types (user specification): nine standard types shared by all dialects (standard_type); data_type gets standard_type_id, is_bcd, point_kind, mantissa fields and is_signed (to verify); parameter_kind.data_type_id for specific literals; parameter.is_line_number; form_conversion for conversion functions; variable_kind.role; fill order in docs/rules/types-filling-order.md | docs/schema/parameter-types-and-returns.md
D-0244 | 2026-12-14 | user | FX-700P real type: floating point with a decimal mantissa | docs/systems/fx700p.md
D-0245 | 2026-12-14 | Organizzazione | parameter natures FUNCTION_NAME (DEF FN, DEF FUNC, DEF PROC) and PROGRAM_AREA (Casio FX-700P P0-P9); variable role FORMAL_PARAMETER | docs/schema/parameter-types-and-returns.md
D-0246 | 2026-12-14 | Organizzazione | new table kind DEVICE_CODES (dialect scope, table device_code); the name of CONTROL_STRUCTURES becomes "Structures in memory" | docs/schema/fixed-tables.md
D-0247 | 2026-12-14 | user | Dartmouth 4th-edition STRING is STRING_DYNAMIC | docs/systems/dartmouth.md
D-0248 | 2026-12-14 | user | Dartmouth line-number parameters are Long literals (lines up to 99999, more than 65535) | docs/systems/dartmouth.md
D-0249 | 2026-12-17 | Test | behavioural checks of data types, variable kinds, parameter kinds and conversions are task 10 of the test suites (items type:, variable:, parameter:, conversion: in tests/coverage/<DIALECT>.json); the static gap and problem views of docs/rules/types-filling-order.md remain the form check | docs/rules/test-suites.md
D-0250 | 2026-12-17 | user | optional table kinds: column table_kind.is_optional = 1 for DEVICE_CODES (user), COLORS and MUSICAL_NOTES (as in the approved mockup); no gap when a dialect has no rows | docs/schema/action-rules-and-special-entries.md
D-0251 | 2026-12-14 | user | Altair FLOAT32 is signed with a 24-bit mantissa and is SINGLE; ASC gives SINGLE; the 2.0 string is STRING_DYNAMIC | docs/systems/altair.md
D-0252 | 2026-12-17 | user | Dartmouth REAL is signed; COMX-35 INT32 and FLOAT are signed | docs/rules/types-filling-order.md
D-0253 | 2026-12-18 | user | Dartmouth data type LONG (line numbers) has no variable kind: accepted (1st-edition layer, only line-number literals; the row stays in the gap list v_data_type_variable_gap) | docs/systems/dartmouth.md
D-0254 | 2026-12-18 | Dartmouth | no_errors = 1 for Dartmouth REM and STOP (1st edition REM; 2nd edition and Card STOP; tests of DTSS-Win, INFERRED) | docs/systems/dartmouth.md
D-0255 | 2026-12-18 | user | Dartmouth: the overflow results of DTSS-Win (T351, T353, T569-T572: no message, wrong value) are most likely an inexactness of the simulator; the OVERFLOW error of the manual (3rd edition, p. 37) stands, with the observation in its text; not checked on the real machine | docs/systems/dartmouth-types-and-logs.md
D-0256 | 2026-12-18 | Test | COMX-35 test blocks: the examples of the layer COMX35_V100_core run in blocks (B01 functions, B02 operators, B03 programs, B04 commands, B05 hardware, B06 RENUMBER, B07 colours, B00 errors), one folder and one RUN_ALL.ps1 each; a block is run and read alone | tests/PROCEDURE.md
D-0257 | 2026-12-18 | Test | COMX-35 errors are read from the screenshot with no printer card: with the printer on, an error switches the printer off, eats the next keys and its text never reaches the printer file | tests/PROCEDURE.md
D-0258 | 2026-12-18 | Test | the timeout of RUN_ALL.ps1 is 30 s (a normal case takes about 11 s); COMX-35 cases count as coverage only for COMX35_BASIC_V100 and COMX35_BASIC_V100_EXPBOX | tests/PROCEDURE.md
D-0259 | 2026-12-18 | Test | DTSS-Win T568..T572 (overflow of *, +, -, /): no message, wrong value (0, first operand, dividend); the GE-235 emulator v5 follows DTSS-Win (see D-0255 for the OVERFLOW error of the data) | tests/dartmouth/CHECKLIST.md
