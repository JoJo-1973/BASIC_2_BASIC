---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: character sets and glyphs: charset, national variants, glyph bitmaps, machines without video output; Unicode rules are in unicode.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Character sets and glyphs

- `charset`: one or more sets per machine (e.g. the two C64 sets), with glyph width and height in pixels.
- **National variants** (e.g. C128 it, de, fr, es): a set with `base_charset_id` and `language` holds **only the glyphs that differ**; the others are inherited from the base set, also over several levels. `v_effective_glyph` returns all resolved glyphs for each set, with `source_charset_id`. A variant is defined for each base set (e.g. upper case/graphics and lower/upper case on the C128, each with its own variants). Example in use: the ASR-33 UK print head (`docs/systems/dartmouth.md`).
- A national variant of a keyboard (`keyboard.charset_id`) points to the localised charset: the keyboard and the character set are linked by language (`docs/schema/keyboard-codes.md`, D-0474).
- `glyph`: bitmap in hexadecimal, one pixel row per byte, bit 7 on the left (8x8 = 16 digits). A trigger checks that the length matches the dimensions of the set. Extra columns: `inverse_of` (glyph of the same shape in normal video), `name`, and the Unicode columns (`unicode`, `unicode_name`, `no_unicode`, `unicode_pua`, `pua_name`: `unicode.md`). In `data/zx80.py` the Unicode names are written out, so they do not depend on the Python version.
- Chain key -> character code -> screen code -> glyph -> Unicode, roles, intrinsic attributes, who owns the law: `character-model.md` (decisions of 2026-12-20). Fixed tables: `fixed-tables.md`.
- **Machines without video output**: the Altair 8800 has no video of its own; its BASIC writes to a serial terminal chosen by the user (typically a Teletype ASR-33), so there is no machine character ROM to extract. Its per-machine glyph tables stay empty (no constraint requires them); `table_status` for GLYPHS, SCREEN_CODES, COLORS and FIRMWARE_COMMANDS is `NOT_APPLICABLE` on ALTAIR_8800 with that reason (`data/altair.py`). The Teletype font of the project (`data/sources/dartmouth/teletype.ttf`) is a visual reference only. Case: Altair BASIC 3.2 (4K) accepts upper case only, from 4.0 also lower case. (Decision of Tassonomia, 2026-11-28.)
- Site display of the Unicode status and private code points: `unicode.md`.
- `charset_dialect` (charset, dialect): ties a set to the dialects it belongs to (COMX-35: one set per ROM version). No row = the set is shown on every dialect of the machine. The dialect must be hosted by the machine (`v_charset_dialect_problem`, must be empty). `charset.selection` already says how another set is chosen (key, register, video mode, ROM swap, print head, board).
- Owner of a set and of a screen code (user decision 2026-12-23): `charset` and `screen_code` belong to exactly one of a machine (`machine_id`) or a hardware module (`hardware_module_id`): a device that is the same on every machine that hosts it (Teletype ASR-33: one pair of sets, US and UK print head, and one set of 64 screen codes on the module `TELETYPE_ASR33`, 290001). The views `v_machine_charset` and `v_machine_screen_code` (`source` MACHINE or MODULE) give a machine its own and those of its modules; `v_character` reads them. A screen code defined by both the machine and one of its modules is a problem (`v_screen_code_problem`). A glyph of a module set cannot have a colour of its own (`color_id` needs a machine).
- Inverse glyphs (user decision 2026-12-23): a glyph with `inverse_of` is classified like any other: `unicode` (the complement exists as a character; the inverse of a blank is U+2588) or `unicode_pua` + `pua_name` (`B2B INVERSE <name of the original>`), never both. `v_glyph_unicode_todo` lists the inverse glyphs not yet classified.
