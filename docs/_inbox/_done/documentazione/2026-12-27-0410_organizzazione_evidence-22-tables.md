---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: evidence column on 22 more tables
status: done
---

## What

User decision 2026-12-27: `evidence` (MANUAL / TESTED / INFERRED; NULL = not assessed, to be removed by the owners) is added to 22 more tables, because their rows state facts about the real system that a source or a test can confirm. schema.sql only; no data changed; rebuild needed.
Tables: entry_error, error_rule, parameter_kind, data_type, variable_kind, form_action, firmware_command_action, procedure_action, procedure_step (expected_result), firmware, firmware_state, firmware_input_key, firmware_ignored_code, firmware_error_command, musical_note, palette_entry, palette_selector, glyph, machine, machine_hardware_module, machine_peripheral, machine_dialect.
Meaning as everywhere: where the fact comes from (a source states it / checked on the machine or an emulator / deduced), not how reliable it is. TESTED follows Rule T (D-0428): only after the review of all properties of the entry; for the new tables, a row is TESTED only when the test covered that very row. `verified` stays 0 (only the user sets 1). entry_error and error_rule already have `verified`; no change to it.
Each owner fills its own rows in its generators (same way as the other evidence columns): errors and limits from the manual (MANUAL) or from the test batteries (TESTED); firmware, machine and module rows from the manuals (MANUAL).
Glyph (owner: unicode; tools: test, emulatori). `glyph.evidence` says where the BITMAP comes from, not the Unicode mapping (that stays `unicode_evidence`). Proposal, to confirm by unicode: source ROM -> MANUAL (a ROM dump is a source; record the dump and its md5 in the charset source); source RECONSTRUCTED (65 ASR-33 glyphs from a TrueType font) -> INFERRED; TESTED only for a whole charset after this check: a BASIC program prints every code of the charset on the emulator (or the real machine), the screenshot is cut into character cells and compared pixel by pixel with the stored bitmaps (a script in tools/<cpu>/, run by emulatori/test). Note: an emulator draws from the same ROM image, so the check proves code-to-glyph mapping, dot order and inversion, not that the ROM dump is right; for that compare the md5 of the dump with a documented one, or a photo of the real screen. If a glyph differs, the outcome is a correction, not TESTED.

## Decisions to log

- 2026-12-27 | user | evidence column added to 22 more tables (errors, limits, data and variable kinds, action coverage, procedure steps, firmware, musical notes, palettes, glyph bitmaps, machine and modules) | schema.sql

## Not verified

Glyph proposal (bitmap evidence rule) awaits the owner's confirmation.

## Contradictions

None.
