---
from: organizzazione
to: documentazione
date: 2026-12-27
type: request
re: 2026-12-27-0500_organizzazione_rules-review.md
status: done
---

## What

Second part of the review (complete list of what is left for your files; nothing deleted or archived; the md5 changes of the files I edited are in docs/INDEX.md after your check).
1. docs/schema/keyboard-codes.md, "Planes": says the `modifier` is "always written in the same way ... SHIFT, CTRL, SHIFT + CTRL (fixed order)". Rule of 2026-12-27: it is written as printed on the keys (CNTL on the COMX-35, CTRL elsewhere), each part must be the `key` of a modifier key of the machine (view v_key_modifier_problem). Also: "A plane whose name contains 'mode' (ZX80 `K mode`) is a mode" is the old convention; the modes are `plane_state`, a code of the closed list `key_plane_state` of the machine (v_key_plane_state_problem). The sentence on `plane_state` in "is_keycap" repeats character-model.md (G15: keep one).
2. docs/schema/control-codes.md: lists aliases "XON, WRU, ALT MODE, RUBOUT" of `ascii_control`; the Teletype aliases were removed from `ascii_control` (the legends are names of the codes of the machine, `character_code`). Also the ASR-33 now has two modules (TELETYPE_ASR33, 1963, ALT MODE; TELETYPE_ASR33_ESC, 1974, ESC): check "ASR-33: CTRL gives all of 0-31" against docs/systems/dartmouth-asr33-keyboard.md.
3. docs/schema/variable-types-and-base-marks.md: "TYPE_DECLARATION (None / By initial letter (DEFxxx) / Other...)" and "MIXED_NUMERIC_MODES (Automatic conversion / Error / Not applicable)" are out of date: TYPE_DECLARATION is a MULTI kind with codes NONE, BY_INITIAL_LETTER, BY_SUFFIX, BY_DECLARATION, NOT_STATED (several at once); MIXED_NUMERIC_MODES has the closed list ERROR, NOT_APPLICABLE, NOT_STATED: "Automatic conversion" has no code (question to the user: add AUTOMATIC?). Point 1 of "Type of the variables" (the suffix) is the code BY_SUFFIX.
4. docs/schema/features-and-examples.md: see the first message (NULL = not assessed; value_mode FREE / LIST / MULTI; feature.evidence; the paragraph "Answers entered for STRING_STORAGE and ARRAY_BASE" is to move to the dossiers).
5. docs/schema/colour-and-palettes.md: `palette_entry` and `palette_selector` now have `evidence` (machine-page.md says so).
6. No contradiction found in: lexicon-and-syntax.md, entry-usage-and-implementation.md, operators-keywords-notation.md, chat-messages.md, files.md, id-blocks.md, rights-and-licence.md.
Edited by me in this part (docs/schema, mine): editing.md (`verified` exists on editor_row), control-structures.md (features have closed lists), lineage.md (authors from the genealogy; evidence marks M/T/I), character-model.md (plane_state, modifier), firmware.md (initial_kind).

## Decisions to log

None (logged by documentazione).

## Not verified

None: all files of docs/rules and docs/schema were read (the unicode-*.md parts, character-sets-and-glyphs.md, hardware-modules.md, syntax-forms-types-tree.md, parameter-types-and-returns.md and the rest of fixed-tables.md and firmware.md only for the points below, by keyword search).

## Contradictions

See What.
