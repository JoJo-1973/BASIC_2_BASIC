---
owner: chat "Documentazione"
scope: Schema and database: tables, vocabularies, glyphs and Unicode (decisions D-0010 to D-0132 moved from docs/DECISIONS.md, one line each; the newer ones, on actions, entries, firmware and types, are in docs/decisions/schema-entries-and-types.md)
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
D-0050 | 2026-12-04 | user | shape rule: a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an approximation is NONE with the nearest code point in the reason | docs/schema/unicode.md [the part on the same letter is superseded by D-0363]
D-0051 | 2026-12-04 | user | cell edges follow the scan-line convention (U+23BA, U+23BB, U+23BD for rows 1, 3, 9 of nine); columns and corners of the 6x9 cell are private | docs/schema/unicode.md
D-0052 | 2026-12-04 | user | blank glyphs on unused codes stay NONE (only the space maps); no Bettencourt table exists for FX-700P or COMX-35, ours are used | docs/schema/unicode.md
D-0115 | 2026-12-06 | Organizzazione | new column firmware.state_description (Markdown, nullable) for the site text "What the firmware remembers"; firmware.rom_range may carry the content in brackets for the ROM range | Content table | docs/schema/firmware.md
D-0132 | 2026-12-11 | Organizzazione | new table firmware_language_command for the commands of a pseudo-language read by a firmware (COMX-35 plotter PL-80: Text and Graphics), separate from firmware_command (entry points); the section title of a firmware is its name alone when it starts with the module name, otherwise module name - firmware name | docs/schema/firmware.md
