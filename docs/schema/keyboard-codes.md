---
owner: chat "Documentazione"
scope: the key_code table: software codes, hardware encoding, modifiers, planes, drawing of the keyboard and its evidence; consolidated 2026-12-06 from two overlapping sections of PROJECT.md; per-system rows are in the dossiers
status: stable
last_review: 2026-12-22
cap: 15 KB
---

# Keyboard codes

## Software and hardware codes

- `key_code.code` is the **software** code: the character code (ASCII, PETSCII...) returned by GET, INKEY$ or the Apple-1 port. It is already in the character codes.
- The table also holds the **hardware** encoding, the only level at which the press of a modifier (SHIFT, CTRL, ALT...) can be told apart:
  - `hw_code`: a single value (e.g. C64 `PEEK(197)`, 0-63 because of the 8-bit input ports);
  - or `hw_x` and `hw_y`: a matrix position (e.g. Apple-1 MM5740 X/Y).
  - Never both; all values >= 0; `hw_x` and `hw_y` together or none (CHECKs). NULL where unknown: the key then only appears in the full list.
- `is_modifier` (0/1, default 0) marks modifier keys (SHIFT, CTRL, ALT...). A modifier key is a row of its own, with `modifier` NULL and `hw_*` only if the hardware sees it (the Apple-1 SHIFT and CTRL do not).
- `key` is the main legend printed on the key, the same in every plane (the SHIFT plane of the `!` glyph has `key` = `1`).
- `key_code.keyword_id` links a key to the keyword it enters (ZX80 K mode).

## Planes

- A key gives a different code in each **plane** of the keyboard, for the software and the hardware encoding alike. "Plane" is the term chosen by the editor; "layer" is avoided because it is the database level.
- The plane is the `modifier` of the row (NULL = unmodified), written as printed on the keys (CNTL on the COMX-35, CTRL elsewhere), parts joined by ` + ` in a fixed order, because the site makes one grid per distinct value. Each part must be the `key` of a modifier key (`is_modifier` = 1) of the same machine: view `v_key_modifier_problem` must be empty (D-0433).
- Rows of the same key in different planes share `hw_*` and have different software codes.
- A state that changes the plane (ZX80 `K mode`, `L mode`, shift locks...) is a **mode**: the system decides which applies, and the grid of a mode also shows the keys that have no plane. The modes of a machine are a closed list, table `key_plane_state(machine_id, code, text, notes)`; `key_code.plane_state` holds the CODE (upper case, digits, underscore); view `v_key_plane_state_problem` must be empty (D-0434).

## Several keyboards per machine (D-0474)

- Table `keyboard` (machine, code, name, `base_keyboard_id`, `variant_kind` NATIONAL or REVISION, language, country, `charset_id`, `hw_encoding` MATRIX / PORT_CODE / PS2_SET2, `is_default`, description, notes, evidence, verified, `layout_evidence`, `layout_notes`). Same pattern as the national variants of `charset`.
- Two keyboards with a different LAYOUT (Replica 1: Apple II and PS/2; ISO and ANSI) are two independent keyboards. A localised keyboard with the same layout and other keycaps is a VARIANT: `base_keyboard_id` + `language`/`country` (+ the `charset_id` of the localised glyph set); it holds ONLY the keys that differ. The view `v_effective_key` resolves the inheritance: the identity of a key is layer, key, key_instance, modifier, plane_state; a variant row with the same identity replaces the base one; the operation REMOVE hides it.
- `key_code.keyboard_id` is optional: NULL = the only keyboard of the machine (nothing changes for a machine with one keyboard). As soon as a machine has rows in `keyboard`, every key row of the machine names its keyboard (`v_key_keyboard_problem` must be empty: it also checks machine of the key, base and charset).
- PS/2: `hw_encoding` = PS2_SET2; `key_code.hw_code` is the scan code of set 2, the E0 prefix written as the high byte ($E075 = Up arrow); `hw_x`/`hw_y` stay empty. The decoding rules (make/break F0, E0 prefix, Ctrl, keys that give nothing) are firmware behaviour, not keyboard rows.
- The evidence of the drawing of a keyboard of the table is in `keyboard.layout_evidence` and `layout_notes` (not in `key_position_evidence`, which stays for the only keyboard of a machine). The source of a keyboard row is in `fact_source` ('keyboard', id) or in the `[N] locator` of its text.

## Outcome with no key and format of the hardware code (D-0492)

- What a keyboard gives when no key is pressed is in the table `keyboard_no_key` (`kind` VALUE or SILENT, `value`, notes, `evidence`, `verified`; fact_source table name 'keyboard_no_key'). SILENT = the keyboard sends nothing.
- `keyboard.hw_code_format` (HEX or DEC) says how the hardware codes of that keyboard are written in the documentation of the machine; `keyboard.hw_xy_notes` explains the matrix X, Y (for example which is the column and which the row).

## Matrix and drawing of the keyboard

- `hw_x`, `hw_y` and `hw_code` are the MATRIX: what the hardware sees. The drawing of the keyboard that the site shows is separate: `layout_x`, `layout_y` (units of one ordinary key, in steps of a quarter of a unit) and `layout_width` (width in the same unit, NULL = 1; space bar 6, SHIFT 2.5). Both coordinates or none. `hw_width` no longer exists (replaced by `layout_width`).
- `key_instance` (LEFT, RIGHT or a short upper-case word such as EXPONENT or MODIFIER; NULL = the only one) tells apart two physical keys with the same label (left and right SHIFT, the FX-700P E, S, F keys): each has its own rows, the label stays the one printed on the cap, the other keys' planes still say `SHIFT`, and the two may share a matrix point.
- `is_keycap` = 1 marks the main plane: the legend printed on the keycap (letters, digits, some symbols). At most one plane per key and machine; none = the site uses the first plane. `plane_state` is the state of the machine that changes the plane besides the modifiers (Spectrum K, L, C, E, G modes).
- The positions are a SCHEME, not a scale drawing, and their evidence is one row per keyboard in `key_position_evidence` (`machine_id`, `evidence` MATRIX, PHOTO or DIAGRAM, `source_id`, `page`). Without a scheme a key has no position: nothing is invented.
- `v_dialect_key_code` partitions by key, `key_instance`, `modifier` and `plane_state`.
- `machine.keyboard_description` (nullable TEXT): which keyboard the key rows describe (for example the ASCII keyboard of the Apple II for the Replica 1); the site shows it under the title of the keyboard panel, NULL = no line (D-0415).
- Details of the columns and views: `docs/schema/character-model.md`.

## Standard names

- The standard ASCII names of the codes are shown as a secondary label under the code only when the machine's encoding is ASCII: `docs/schema/control-codes.md`.

## Present data (key_code rows, database of 2026-12-06)

| System | Layer | Rows | Planes |
|---|---|---|---|
| ZX80 | 1 | 105 | K mode, L mode, SHIFT (matrix `hw_x`/`hw_y`) |
| Apple-1 | 300001 | 176 (171 with a matrix position) | unmodified, SHIFT, CTRL, SHIFT + CTRL |
| Dartmouth (ASR-33) | 200001 | 106 | see `docs/systems/dartmouth-asr33-keyboard.md` |
| Altair | 400001, 400002 | 106, 35 | none with a hardware position |
| COMX-35 | 500001 | 53 | none with a hardware position |

- System details (ZX80 K/L rule and matrix, ASR-33 rows) are in `docs/systems/zx80-keyboard.md` and `docs/systems/dartmouth-asr33-keyboard.md`.
- How the panel shows the grids: `docs/site/dialect-page-panels.md`.
