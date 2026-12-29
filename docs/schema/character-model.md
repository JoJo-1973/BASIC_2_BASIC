---
owner: chat "Organizzazione del database"
scope: model of the characters: glyph, screen code, character code, key code; roles, intrinsic attributes, who owns the law, Unicode release
status: draft
last_review: 2026-12-27
cap: 15 KB
---

# Model of the characters

User decisions of 2026-12-20. The chain is made of functions, not bijections: several codes can give the same glyph, one code can give different glyphs by state, some codes give none.

```
physical key --(law of the plane)--> character code --(law of the system or of the BASIC)--> screen code --(map)--> glyph --> Unicode
```

## Glyph (machine, character ROM)

- `charset` / `glyph`: only the glyphs of the ROM present at power-up (RAM glyphs and UDG are out of the project).
- A machine can have SEVERAL sets that exclude each other (Commodore, Acorn BBC: the set of mode 7 is the teletext one). `charset.is_default` marks the one active at power-up, `charset.selection` says how another is selected (key combination, register, video mode, control code in video memory, ROM swap). The screen code is the index in the active set: its row does not change, the glyph does.
- **Localisation**: a set for a country has `variant_kind` NATIONAL, `language` ISO 639-1 (two lowercase letters: `it`, `de`, `en`) and, when the machine was sold with a different set by country, `country` ISO 3166-1 alpha-2 (two capitals: `GB`, `US`, `DE`).
- `charset_display`: rows of the glyph shown by the video hardware by standard, PAL or NTSC (COMX-35: the same set, a different number of rows). The standard is a property of the MARKET, not of the software or of a control code: `machine_market` (machine, ISO 3166-1 country, standard) says which standard the machine had in each country. The colour index of each row of the glyph, when the ROM fixes it, is stored in the row byte (`charset.color_mode` row_bits, COMX bits 7-6); the palette that gives it a colour is chosen by software.
- `glyph.source`: ROM; GENERATED when the video chip draws it from a rule (SAA5050 and MC6847 semigraphics; MC6845 is a CRT controller and draws nothing): the bitmap is rendered by the project and `generator` says the rule; RECONSTRUCTED when the original is not a bitmap held by the machine (a type cylinder, a print head) and the project draws it from a documented source (Dartmouth: the Teletype ASR-33 font), `generator` says the source.
- `inverse_of`: the inverse is a SEPARATE tile of the ROM. An inverse made by the hardware is a flag of the screen code (`screen_code.inverse`), not a tile.
- Unicode: `unicode`, `unicode_name`, `unicode_evidence` (MANUAL/TESTED/INFERRED; verified only by the user), `no_unicode`, PUA as before (`unicode.md`). The repertoire in force is the newest row of `unicode_release` (version, date, day of the last check): the chat "Unicode" keeps it up to date; the glyphs are checked against it at each release.
- Bitmap evidence: `glyph.evidence` (MANUAL / TESTED / INFERRED) says where the BITMAP comes from, not the Unicode match (`unicode_evidence`). Rule approved 2026-12-27: source ROM = MANUAL only when there is a dump and its md5 is in the source of the charset; a glyph read or transcribed from an image (a datasheet, a web page) is INFERRED even when the document states the pattern (user decision 2026-12-27: Apple-1 and FX-700P); RECONSTRUCTED = INFERRED; TESTED only for a whole charset, after a pixel-by-pixel comparison of the cells of a screenshot (a BASIC program prints every code, on the emulator or the machine) with the stored bitmaps. The check proves code-to-glyph mapping, dot order and inversion, not the ROM dump itself.

## Screen code (machine)

The screen is a map of glyph indexes; the screen code is the index written in the map. Row: `glyph_code` (glyph number in the active set). `mode_id`: the display mode (40/80 columns) in which the screen code means this, NULL = always.
- Intrinsic attributes: table `code_attribute` with the closed list `attribute_kind` (INVERSE, FLASH, BRIGHT, COLOR, BACKGROUND_COLOR, PALETTE, UNDERLINE, CONCEAL, DOUBLE_HEIGHT, DOUBLE_WIDTH; new ones on request to this chat). Scope CELL = the attribute of the cell that holds the code (Apple II: four blocks of 64 screen codes, INVERSE, FLASH, NORMAL, NORMAL: attribute rows on the screen codes); scope FOLLOWING = set by a hardware control code for the following cells of the row. `screen_code.inverse` is deprecated (stays 0).
- `hw_interpreted` = 1: the hardware interprets the code instead of drawing it (no glyph: `glyph_code` NULL), `hw_effect` says it in words; the attributes it sets are `code_attribute` rows with scope FOLLOWING and the set it selects is `selects_charset_id` (SAA5050: alphanumeric, contiguous graphics and separated graphics are three sets, each GENERATED; a control code of the row selects one of them). ZX80/ZX81: the display file is made of LINES, each ended by NEWLINE (1K RAM: an empty screen is a run of NEWLINEs; expanded RAM: constant size, same organisation by lines). SAA5050: the control codes 0-31 sit in video memory.

## Character code (dialect OR system)

- Owner of the row: exactly one of `layer_id` (the BASIC does it: dialect) or `firmware_id` (Kernal, monitor, terminal hardware: machine). The site joins the rows of the firmware of the machines of the dialect.
- Base role `kind`: PRINTABLE (prints a glyph: `screen_code`), CONTROL (`action`), UNUSED (no representation: `unused_behaviour` DEFAULT_GLYPH with `screen_code`, NOTHING (not even a blank), OTHER with notes).
- Additional role: `is_token` + `keyword_id`: printing the code prints the keyword (no `screen_code` needed). The old value `kind = 'TOKEN'` is deprecated: migrate to PRINTABLE + is_token = 1 (view `v_character_code_legacy`).
- `mode_id`: a row of `character_mode`, the closed list of the dialect or of the system. kind STATE: entered by printing a code (Commodore NORMAL, QUOTE, INSERT; the character after ESC; the parameter bytes of a control code); kind DISPLAY: chosen by the user or by the video setting (40/80 columns of the C128 and of the COMX-35, where control codes mean different things). NULL = always. The old text `mode` is deprecated and stays NULL.
- Intrinsic attributes: `code_attribute` rows on the character code only when the screen code does NOT carry them. If a machine has an attribute that is not in the list, ask this chat.
- The string terminator and the other structural marks of the memory format are not tokens: they stay in the feature (STRING_TERMINATOR) or in the layout of the program.
- Names: the ASCII name of a control code is in `ascii_control`; `name` here is the name the dialect gives; no names that repeat the action.
- Notes do not repeat what the columns say (G15): "Printed as screen code N", "Printed as '?'" are derived by the site.

## Key code (machine and layer)

- The law key -> character code, per plane. The plane depends on the modifiers (`modifier`) and on the state of the machine (`plane_state`: Spectrum K, L, C, E, G modes; SHIFT LOCK). User decisions 2026-12-27: `plane_state` is a code of the closed list `key_plane_state` of the machine (code in upper case, text, notes); `modifier` is written as the legends of the modifier keys printed on the keys, joined by ` + ` (CNTL on the COMX-35, CTRL elsewhere), and each part must be the `key` of a modifier key of the same machine. Views `v_key_plane_state_problem` and `v_key_modifier_problem` must be empty.
- Names of control codes (user decision 2026-12-27, rule A53 of the site): `character_code.name` is the SHORT designation as the source writes it, one spelling per machine (PETSCII: WHT, CRSR DOWN, RVS ON, HOME, DEL, RETURN, CLR); where the source has no official short one it is the long name and `full_name` is NULL; `full_name` is the long name that goes with a short one (popup of the site); the effect stays in `action`. A code with no name in the source keeps `name` NULL (never an invented label); the site names it by `layer.control_name_fallback`: ASCII_ABBREVIATION (EOT, DC1), CONTROL_LETTER (codes 1-26 as CTRL + A..Z, Commodore), NONE (unnamed); NULL = ASCII_ABBREVIATION on machines with an ASCII encoding, else NONE; closed list, a new convention is a decision. A key chord (CTRL + C) is the name of a code when a source writes it as such (user decision 2026-12-27: Altair CTRL + C, CTRL + O; Apple I CTRL + D); otherwise it stays in `notes` or in the key tables.
- How a BASIC program reads the key (user decision 2026-12-27): `key_code_read` (key, method; several ways per key) from the closed list `key_read_method` of the machine (code, text, `evidence`), only ways a program can use (`INPUT`, `KEY`, `PEEK(-12272)`), never the internals of the machine. The old text `key_code.read_with` is deprecated; `v_key_read_gap` lists the rows to migrate, `v_key_read_problem` must be empty.
- `is_modifier`: the key changes the plane. `is_special`: no code and not a modifier (RESET, BREAK, RESTORE).
- `decoded_by`: HARDWARE (decoder) or ROM (scan routine). The law is read from the ROM, never deduced.
- The sequence of keys to type a printable character is DERIVED (view `v_typing_sequence`: no stored sequences; the table `abbreviation` is being emptied of them). A character can have several sequences, or none.
- Keys are written `[[KEY]]` (G16, D-0305).

## Checks

- `v_character_code_legacy`: rows to migrate (TOKEN).
- `v_screen_code_problem`: must be empty (hardware-interpreted code with a glyph; `primary_character_code` that is not a character code printing that screen code).
- `screen_code.primary_character_code`: when several character codes print one screen code (Commodore), the one the popup of the glyph shows first; not necessarily the lowest. NULL = not chosen. Rule A62 (D-0489, D-0490): it matters only when SEVERAL character codes print the screen code. (1) One character code: it is the primary by itself, NULL is no gap (Apple-1 codes that need SHIFT). (2) Several: the primary is the one a key ALONE gives (GET/INKEY$); else the one whose key needs the fewest modifiers (SHIFT before CTRL, one before two); on a tie the owner of the machine chooses and records it. (3) Several and no key gives any (folded codes, POKE only): no primary, no gap; Diagnostics lists them as information. (4) Diagnostics lists as to-decide only: several codes typed by a key alone with no primary chosen; a primary not typable while another code of the same screen code is; a secondary code with a key alone.
- `v_machine_character_code`: the character codes of a machine, from its dialects (layers resolved, `source` DIALECT) and from the firmware of the machine and its modules (`source` FIRMWARE), with `mode_id`. `v_dialect_character_code` has `mode_id` too and resolves the layers per code and mode.
- Keyboard: `hw_x`, `hw_y`, `hw_code` are the MATRIX (what the hardware sees); the drawing of the keyboard is `layout_x`, `layout_y` (units of one key, steps of a quarter unit for staggered rows) and `layout_width`; `key_instance` (LEFT / RIGHT, or a short upper-case word such as EXPONENT) tells apart two physical keys with the same label, which may share a matrix point (left and right SHIFT). `is_keycap` marks the keycap plane. The evidence of the scheme is one row of `key_position_evidence` (MATRIX, PHOTO or DIAGRAM, source, page). Without a scheme the key has none: nothing is invented.
- Names (user rule 2026-12-24, D-0398): every character code, screen code and key code has a name, decided by the owner of the machine: a printable code the printed character, a non-printable one the keycap (CR, ESC, CNTL), a control code the name used for that machine (PgUp, Insert, F5). The columns are `character_code.name`, `screen_code.name` (NULL = the printed character: only needed for hardware-interpreted codes and codes without a glyph of their own) and `key_code.key` (the legend on the cap). One short name, no separate label for the grid cell. Nothing is invented: in doubt the owner asks the user.
