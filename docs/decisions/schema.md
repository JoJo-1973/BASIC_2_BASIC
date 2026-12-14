---
owner: chat "Documentazione"
scope: Schema and database: tables, vocabularies, glyphs and Unicode (decisions D-0010 to D-0174 moved from docs/DECISIONS.md, one line each)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Schema and database: tables, vocabularies, glyphs and Unicode

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0010 | 2026-11-27 | - | feature catalogue extended with STRING_STORAGE and ARRAY_BASE (from the Apple I analysis); later kinds in data/base.sql | docs/schema/features-and-examples.md
D-0011 | 2026-11-29 | user | every entry of every dialect must have at least one usage example from the start; examples by Claude are verified = 0 | docs/schema/features-and-examples.md
D-0015 | 2026-11-27 | - | usage mode (DIRECT/PROGRAM/BOTH) replaces the COMMAND category; per dialect | docs/schema/entry-usage-and-implementation.md
D-0016 | 2026-11-27 | - | context tokens: a keyword may have several tokens per machine, one per context (Apple I analysis) | docs/schema/lexicon-and-syntax.md
D-0017 | 2026-11-28 | user | unimplemented tokens become entries with implemented = 0; unused slots stay notes (proposal of the web chat) | docs/schema/entry-usage-and-implementation.md
D-0018 | 2026-11-28 | user | key_code holds hardware encoding (hw_code or hw_x/hw_y), is_modifier, and planes (modifier column) | docs/schema/keyboard-codes.md
D-0019 | 2026-11-28 | user | control-code names: shared vocabulary ascii_control, machine.char_encoding says whether they apply | docs/schema/control-codes.md
D-0025 | 2026-12-04 | database | colour modes, palettes and rgb_source rules (proposal of the COMX-35 chat) | docs/schema/colour-and-palettes.md
D-0026 | 2026-12-04 | database | type of variables fixed by suffix, DEFxxx declarations, dialect default; numeric constants with base marks | docs/schema/variable-types-and-base-marks.md
D-0045 | 2026-12-05 | database | hardware_module, machine_hardware_module, layer.hardware_module_id, dialect_layer.presence, layer_relation and module firmware; dialects are families, never one per subset of modules | docs/schema/hardware-modules.md
D-0046 | 2026-12-05 | database + COMX-35 | firmware_access (via CARD/CALL/CALL_SELECT, outcome RUNS/ERROR/NOT_ASSIGNED/UNDEFINED, UNIQUE (firmware_id, syntax)) and v_firmware_alias replace the custom printer tables; CARD Pm = CALL (@C040,m-1) | docs/schema/firmware.md
D-0047 | 2026-12-05 | database | machine_peripheral has automatic ids (no row refers to it) | docs/schema/machine-page.md
D-0048 | 2026-12-06 | database | the extraction checklist has item 13 (modules) and item 14 (machine data: video, sound, peripherals, colours, notes) | docs/rules/extraction-checklist.md
D-0049 | 2026-12-04 | user | glyphs with no Unicode shape get a private-use code point of ours (plane 15, registry pua-b2b.txt): never reassigned, same bitmap = same code point; names (prefix B2B) may change until the first public release | docs/schema/unicode.md
D-0050 | 2026-12-04 | user | shape rule: a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an approximation is NONE with the nearest code point in the reason | docs/schema/unicode.md
D-0051 | 2026-12-04 | user | cell edges follow the scan-line convention (U+23BA, U+23BB, U+23BD for rows 1, 3, 9 of nine); columns and corners of the 6x9 cell are private | docs/schema/unicode.md
D-0052 | 2026-12-04 | user | blank glyphs on unused codes stay NONE (only the space maps); no Bettencourt table exists for FX-700P or COMX-35, ours are used | docs/schema/unicode.md
D-0115 | 2026-12-06 | Organizzazione | new column firmware.state_description (Markdown, nullable) for the site text "What the firmware remembers"; firmware.rom_range may carry the content in brackets for the ROM range | Content table | docs/schema/firmware.md
D-0132 | 2026-12-11 | Organizzazione | new table firmware_language_command for the commands of a pseudo-language read by a firmware (COMX-35 plotter PL-80: Text and Graphics), separate from firmware_command (entry points); the section title of a firmware is its name alone when it starts with the module name, otherwise module name - firmware name | docs/schema/firmware.md
D-0139 | 2026-12-12 | Organizzazione | actions of storage and devices reorganised: TAPE_/DISK_/LINK_ x PROG/DATA/MEMORY x SAVE/LOAD/VERIFY (27), DOS_*, HW_* (printer, joystick), FILE_* unchanged; group renamed Storage and devices; action.family and v_equivalence_near for the same operation on different media; old codes deprecated (action.deprecated, v_deprecated_action_use) and deleted when unused; Dartmouth (DTSS) is DISK; a command that prints is not HW_ | docs/schema/syntax-forms-types-tree.md
D-0140 | 2026-12-12 | Organizzazione | actions for what prints on the printer: PRINTER_PRINT, PRINTER_LIST, PRINTER_DUMP, PRINTER_COPY_SCREEN (ids 293-296), not HW_*; the storage and device actions are migrated by all system chats and the old codes are deleted when v_deprecated_action_use is empty; syntax-forms-types-tree.md split, storage actions moved to storage-actions.md | docs/schema/storage-actions.md
D-0141 | 2026-12-12 | Organizzazione | storage and device actions migration complete: the 11 old codes are deleted (TAPE_SAVE, TAPE_LOAD, TAPE_VERIFY, TAPE_SAVE_DATA, TAPE_LOAD_DATA, DISK_SAVE_MEMORY, DISK_DELETE, DISK_RESET, PROG_RENAME, IO_PRINTER, IO_JOYSTICK_ENABLE); DISK_DIRECTORY became DOS_DIRECTORY; 52 actions added (ids 257-351); a RAM disk or bank is DISK_; counts unchanged on a scratch rebuild (701 form links, 286 firmware command links, 7 procedure links) | docs/schema/storage-actions.md
D-0142 | 2026-12-12 | Organizzazione | dialect names: name = product, version = version plus diversifier in parentheses, no V prefix unless a manual or banner prints it; several dialects can share a name; names adopted by the community count | docs/schema/levels-and-dialects.md
D-0146 | 2026-12-12 | Organizzazione | module kind ROM of hardware_module (the Apple-1 and the Replica 1 share the monitor) | docs/schema/levels-and-dialects.md
D-0161 | 2026-12-11 | Organizzazione | new optional column firmware_command.entry_id (the BASIC entry that a firmware command implements, ON DELETE SET NULL, partial index idx_firmware_command_entry) | docs/schema/firmware.md
D-0165 | 2026-12-13 | Organizzazione | D-0142 applied to the dialect names: the four Apple I dialects are "Apple I BASIC" with version C, D, "D (Huston Version)", "D (Nelson's Patch)" (Title Case, rule M20 of D-0129; corrected 2026-12-13); Dartmouth is "Dartmouth BASIC" with version "1st Edition" to "4th Edition" (the name part of D-0135 is superseded, its other parts stand); the four COMX-35 dialects follow the same rule (see D-0154); the layers carry the same titles | docs/schema/levels-and-dialects.md
D-0168 | 2026-12-13 | Organizzazione | block structures (keywords on several lines that open and close a block or a choice) are recorded in the new tables block_structure and block_structure_part; an entry only for a keyword that can start a statement; one-line and block forms are forms of one entry; entries in the same position are alternatives; the 11 OPENS_BLOCK references are converted by data/block_structures.py (transitional), then OPENS_BLOCK is removed | docs/schema/control-structures.md
D-0169 | 2026-12-13 | user | every ON statement is an entry of its own (ON...GOTO, ON...GOSUB, ON ERROR GOTO, ON KEY GOSUB...), not a form of one ON entry; computed GOSUB has its own action FLOW_ON_GOSUB | docs/schema/control-structures.md
D-0173 | 2026-12-13 | Organizzazione | the kind OPENS_BLOCK is removed from reference (kind is only SEE_ALSO); block structures live in block_structure and block_structure_part; data/block_structures.py and block_structures.sql are removed (to _to_delete/), the id block 700000 is no longer used and is not reused, 800000 stays for the next dialects; a rebuild is needed (schema change) | docs/schema/control-structures.md
D-0174 | 2026-12-13 | user | the name of an entry is the full form of the statement as the manual of the dialect gives it (FOR...TO...STEP, IF...THEN), with the optional keywords the manual shows in the title and the dialect's spelling; with no manual, the keywords of the full syntax in order; the system chats check and rename their entries | docs/schema/control-structures.md
