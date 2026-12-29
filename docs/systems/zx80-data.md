---
owner: chat "ZX80-ZX81"
scope: ZX80 data entered in the database (entries, forms, examples, errors, features, types, editing, evidence); the main dossier is zx80.md
status: stable
last_review: 2026-12-20
cap: 15 KB
---

# ZX80: data entered

- Dialect **Sinclair ZX80 BASIC (4K)**: 42 entries (commands, statements, functions, operators), 48 keywords with their token codes and key combinations, 2 data types, 4 variable types, 12 parameter types, errors 0-9, 256 character codes, 128 screen codes and glyphs. All 28 features of the catalogue are answered (22 verified: see `docs/schema/features-and-examples.md`). Main source: H. Davenport's manual (1980), appendices I-III.
- Entry `( )` is the grouping operator.
- Entry names rest on the manual (rule of `docs/schema/control-structures.md`, "Entry names of multi-keyword statements"): `IF...THEN` (title in the language summary of chapter 2, "IF ...THEN..."), `FOR...TO` (Appendix II, "FOR a = n TO n"; no STEP). `GO TO` and `GO SUB` are single keywords, spelled with a space as the ROM keywords and the chapters of the manual do (the chapter 2 summary and Appendix II print GOTO and GOSUB). The other 38 entries are one keyword or an operator.
- Block structures: `STRUCTURES` in `data/zx80.py`, ids 1 and 2 (`FOR_NEXT`, kind FOR, `FOR...TO` / `NEXT`, no STEP; `GOSUB_RETURN`, kind GOSUB, `GO SUB` / `RETURN`). `IF` is one line only, so it has no structure. Rules: `docs/schema/control-structures.md`, section "Block structures".
- Storage actions: SAVE and LOAD are linked to `TAPE_PROG_SAVE` and `TAPE_PROG_LOAD` (medium TAPE, object PROG; SAVE also writes the variables, said in the form note). No other storage or device action is used.
- AND, OR and NOT are **bitwise** (85 OR 170 = 255, 85 AND 170 = 0). They behave as conditional operators only because comparisons give -1/0 and the only numeric type is the signed 16-bit integer. This is explained in the entry notes, with examples; the notes start with the one-bit truth table in Markdown.
- Precedence belongs to the form: unary `-` 9, binary 6. In `data/zx80.py`: `F(..., prec=10)`; the operator class is written `F(..., op="ARITHMETIC")`.
- Keyword abbreviations (source: the photograph `data/sources/zx80/zx80_keyboard.jpg`, source 4; the older drawing `zx80_keyboard.png` is no longer cited): 40 keywords with a key combination (22 single keys, 18 with `SHIFT +`); the 8 functions have the empty string. The keyboard shortens some legends: RET = RETURN, CONT = CONTINUE, GOTO = GO TO, GOSUB = GO SUB, RAND = RANDOMISE. Rule: `docs/schema/operators-keywords-notation.md`.
- Examples: 77, at least one for each of the 42 entries, all `verified` (see "Test status"); 4 come from the manual (`source_id`). In `data/zx80.py` they are `EXAMPLES`, written `X(title, code, expected, description, form=..., manual=..., verified=...)`.
- Id block: no offset (ids 1, 2, 3...); see `docs/rules/id-blocks.md`.
- Evidence in `data/zx80.py`: parameters with facts `MANUAL` by default (`ev=` in the parameter dict overrides it: CHR$ n and RND n `TESTED`), parameters without facts NULL; forms with a returned range `MANUAL` (`F(..., ev=...)`: the relational operators, -1/0, `TESTED`); character codes `MANUAL` except 1, 212 and 118 `TESTED`; memory rows follow `MEMORY_EVIDENCE` (`MANUAL`: from the manual, not yet checked on an emulator).
- Open questions of the dialect: `OPEN_QUESTIONS` in `data/zx80.py` (one: compare the `original_syntax` headings with the printed manual).
- Machine facts: `MACHINE` in `data/zx80.py` (video, sound) and one `machine_peripheral` row (cassette; its id is automatic, as for the COMX rows).
- Unicode: inline `ZX80_UNICODE` and `UNICODE_NAMES` in `data/zx80.py` (no source file read); rules in `docs/schema/unicode.md`. Reading Bettencourt's table instead is a decision of the chats Unicode and GitHub/SQL.
- Keyword abbreviations are not stored (2026-12-20): the `key_code` rows carry the keyword and say which key types it; all 40 former abbreviations were checked one by one against them. `trappable` stays 1 on every error: no statement traps errors.

## Glyphs and key reading

- The 64 glyphs and their inverses equal the char-set table at `$0E00` of the ROM image `zx80.rom` (4096 bytes, md5 e03bd725f98be45aac39c85f7fd41ce4; the files of the EightyOne and ZEsarUX emulators are identical; source 5). `python tools/z80/zx80_charset_check.py` compares them (0 differences); glyph evidence is MANUAL. The ROM listing [2], assembled with `tools/z80/asm_z80.py`, equals the image byte by byte.
- A program reads the keyboard only with INPUT (`key_read_method` INPUT). Rows linked to it: the printable keys and NEWLINE (71 rows); not SHIFT, the editor keys and the K-mode keyword keys. `read_with` is no longer written.

## Key positions (2026-12-28)

`key_position_evidence` is PHOTO, source 4 (photograph of the keyboard, Sinclair Collection Site). Measured on the keycaps (left edge, one key = 107 pixels; all keys have width 1): row 1 (digits) starts at x 0, row 2 (Q-P) at 0.5, row 3 (A-L, NEWLINE at 9.75) at 0.75, row 4 (SHIFT, Z-SPACE) at 0.25. The previous values (0, 0.25, 0.5, 0) came from the drawing and were wrong. The legends of the photo (keywords above the keys, symbols on the keys, arrows on 5-8, HOME on 9, RUBOUT on 0, EDIT above NEW LINE) agree with the `key_code` rows; BREAK printed above SPACE is not entered as a key row.
