---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Checklist: what to extract when a dump or disassembly is known; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Checklist: what to extract when a dump or disassembly is known

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 80,81,82,83; phase 3 consolidates -->

## Checklist: what to extract when a dump or disassembly is known (decision, 2026-11-29; item 10 added the same day)

Applies to every dialect with a ROM dump, a memory dump or a disassembly (and, as far as the manuals say, to the others). Same order as the tables (items 1-9 describe the dialect, item 10 links errors to the statements, item 11 the examples, item 12 the Unicode of the glyphs); where a source does not state a fact it stays "da verificare" (never guessed; Gemini is not a source). Evidence: MANUAL / TESTED (emulator or machine) / INFERRED (listing). Each item also needs a `table_status` row where the table is a "table that always exists".

| # | Information | Where it goes | Notes |
|---|---|---|---|
| 1 | Tokens: every token value with its keyword, per machine; several tokens for one keyword with `context` | `token` (with `keyword`) | Hex value; two-byte tokens (prefix + code); tokens not used as keywords (operators, internal) too. |
| 2 | Keywords, with abbreviations if any | `keyword` (+ `abbreviation`) | Includes functions and operators written as words; the order of the ROM table is kept in the notes when it matters. |
| 3 | Program area: where it starts and ends, and the pointers that say so (start of text, end of text, current line, top of memory...) | `memory_area` (PROGRAM: prologue/epilogue) and `memory_pointer` (area PROGRAM) | A pointer kept in memory has `address`, `size`, `byte_order`; a fixed boundary only `fixed_value`. |
| 4 | Program line: fields in order with offset, size, byte order (link, number, text, terminator...), how the end of the program is marked | `program_layout_field` | Link pointer or length byte; line-number format. |
| 5 | Variables area: where it starts and ends, pointers to the numeric, string and array areas, area of user functions (DEF FN), stack areas | `memory_area` (VARIABLES) and `memory_pointer` (area VARIABLES / OTHER; `variable_kind_id` = the type whose area it marks) | One row per pointer; stacks and display file as OTHER. |
| 6 | Variable types: how a number (integer, float), a string, an array and a function are stored, with the name encoding | `variable_kind`, `variable_layout_field` | Include number format (bytes, exponent bias, byte order) and descriptor vs. data for strings. |
| 7 | Error messages: code or number, exact text, where the table is | `error` | Plus the conditions that raise them in `entry_error`. |
| 8 | Control structures: FOR, GOSUB, WHILE, DO, REPEAT, user function, procedure, ON ERROR, BLOCK (BEGIN/BEND, IF/ENDIF), CASE: storage, frame fields, depth, errors, behaviour features | `control_structure`, `control_structure_field`, features FOR_*, GOSUB_* | See the section above. |
| 9 | Syntax of each statement and function: forms, parameters, tree | `syntax_form`, `syntax_node`, `parameter` | The ROM syntax table or the parser routine is the source when there is one. |
| 10 | Error conditions of each statement and function: which error each one can raise and when (every point of the code that raises an error, followed back to the statement that reaches it) | `entry_error` (one row per entry, form or parameter), `error_rule` (the same error for every parameter of a kind, every form with an action or an operator class) | Needs the code, not only the message table: the disassembly (or the manual's list of errors per statement) is the source. Fill `cause`; `verified` = 1 only if tested or stated by the source. A statement known not to raise an error that a rule would give: `entry_error` with operation REMOVE. Without a disassembly (Dartmouth, FX-700P) only what the manuals state, evidence MANUAL. |
| 11 | Usage examples of every entry (always required, whatever the sources: dump or not) | `example` | At least one per entry, `verified` = 0 when written by Claude, `source_id` and page when taken from a manual; rule in "Examples (decision)". Missing examples show in Diagnostics. |
| 12 | Unicode of every glyph of the machine's character sets, assigned when the glyph tables are created (dialects whose machine has a video character set) | `glyph.unicode`, `glyph.unicode_name`, `glyph.no_unicode`, `glyph.inverse_of`; table `data/sources/unicode/x-<set>.txt` | Rule "Unicode for every glyph" (Character sets and glyphs): ask the user for Bettencourt's table of the machine, or create it by her method (`tools/unicode/classify_<machine>.py`); mapped on the shape of the bitmap, never on the code number; names from the latest UnicodeData.txt through `tools/unicode/unicode_tables.py`. Every glyph mapped, `no_unicode` = 1 (reason in `notes`) or an exact inverse copy (`inverse_of`). Done when `v_glyph_unicode_todo` has no rows for the machine's sets; machines without video (Altair) are NOT_APPLICABLE. |
| 13 | Expansion units, cards, cartridges and devices that can be connected (when the machine has any): one module for each, one layer for each module that changes the language, dialects as families (never one per subset of modules) | `hardware_module`, `machine_hardware_module`, `layer.hardware_module_id`, `dialect_layer.presence`, `layer_relation`, `firmware` of the module | See "Hardware modules". A module known only from a line of a list is entered with its id and a note, nothing else. |

- Also to record when the listing shows them (existing tables): entry-point addresses of the commands (`entry` notes or procedures), character set and keyboard codes, operator precedence.
- Pointers (items 3 and 5): table `memory_pointer` (2026-11-29). Entered for ZX80 (system variables VARS, E_LINE, D_FILE...) and FX-700P (fixed boundaries). Dartmouth: none (the manuals do not describe the memory of the time-sharing system; said in the notes of VARIABLE_LAYOUT). Altair BASIC 1.0 (2026-11-29): TXTTAB, VARTAB, ARYTAB, STREND, MEMTOP, CURLIN, DATPTR and others, read from the disassembly. To do: Apple I (its chat).
- Error conditions (item 10): ZX80 reviewed against the whole ROM listing on 2026-11-29 (the ROM raises errors in nine places only; added: "No room" for PRINT, LIST, CHR$ and STR$, NEXT variable not found, `**` negative exponent). FX-700P: manual only.
