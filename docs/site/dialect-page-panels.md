---
owner: chat "Interfaccia web"
scope: the panels of the dialect page that show tokens, screen codes, character-code typing, keyboard codes, memory structures, card codes and unimplemented entries
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Dialect page: panels

## Token codes panel

- One grid per machine: bytes `$00-$FF` in 16 columns, like the character codes; only the rows in use; the keyword in the cell (a link to its entry when it has one).
- `x n` when the byte is used n times depending on the context; the contexts are in the tooltip.
- The site shows all the tokens of a keyword, one per line, each with its context (keywords table of the dialect, keywords of an entry, search index).
- A cell whose keyword is used only by entries with `implemented = 0` is hatched with a dashed red border (legend). Such entries also have a "not implemented" tag and a note in the entry, the entry list and the keyword table, and the keyword page marks them.

## Screen codes panel (`#screens`)

- For each machine that hosts the dialect and each of its character sets: a grid of the `screen_code` codes (decimal, 16 columns, only the rows in use) with the glyph (hardware inversion applied), the glyph number and notes in the tooltip; empty cells for codes not used; the state of the SCREEN_CODES table with its notes.
- The tables-in-use links of an entry to SCREEN_CODES open this panel.

## How to type a character

- In the "Character codes" panel, a cell whose code is given by a key of the keyboard codes (`key_code`, same machine or all machines) has a dot in the corner and "Typed as" in the popup of the glyph (e.g. `RETURN`, `CNTL + M`).
- For a token cell, also the keys that enter its keyword (`key_code.keyword_id`, ZX80 K mode).
- A cell without a dot only means that the keyboard codes of the dialect do not list a key for it. Keyboard codes exist today for ZX80, Apple I, Dartmouth (ASR-33), Altair and COMX-35.

## Keyboard codes panel

- One grid per machine and per plane (order: unmodified, SHIFT, CTRL, then the combinations), by hardware code (16 columns) or by matrix X/Y. Modifier keys that have a matrix position are shown, dashed, in every grid.
- Cell layout: the **glyph shown on the screen** (code -> screen code -> glyph of the first character set of the machine; control codes with their name), the **main label of the key** (`key_code.key`) and the software code. Apple-1: four planes, each a matrix with Y rows and X columns.
- A plane whose name contains "mode" is a mode: its grid also shows the keys without plane, and there is no "Unmodified" grid when modes exist. The ZX80 has three grids (K mode, L mode, SHIFT), 40 keys each; in K mode the cell shows the keyword, as the character table does for tokens.
- Below the grids, only when some keys have no hardware position, the list "Keys without a hardware position" (no full list when the grids cover every key, as on the ZX80; the Apple-1 keeps it).

## Other panels

- **Program in memory** (`#program`): the program area and `memory_pointer` rows of area PROGRAM or OTHER; a pointer in memory (`address`) is tagged "pointer" with address, size and byte order, a fixed boundary (`fixed_value`) is tagged "fixed" with a coloured left border. The Variables panel shows the pointers of area VARIABLES the same way.
- **Loops and subroutines in memory** (`#control`, `control_structure` + `control_structure_field`): storage, where, entry size, nesting, overflow and underflow error, the fields of one entry; the entries link to it through `action_table_kind`.
- **Tokens with no effect** (`#noeffect`, only when there are rows): one row per form of the dialect's entries with `SYS_NO_EFFECT`: entry link, rebuilt syntax, the note of the form action (what happens; the last layer's note wins).
- **Punched-card codes** (`#cards`, only when the dialect has them): a grid like the character codes, one cell per value read by the card reader (16 per row, one grid per machine): character, punches and software code, with name, value, machine, notes and "to verify" in the tooltip; rows without `value` and the notes are listed under the grid.
- **Procedures** (`#procedures`): the procedures of the dialect with their numbered steps (at most 4) or only the description (`MENTION_ONLY`).
- **Musical notes** (`#notes`): the notes of the dialect; the machine page links here.
- **Character codes** (`#characters`): the grids, with colour, base sets and revisions described in `docs/site/design-rules.md`, the popup of a glyph and the table Control codes (rules A39-A41 in `docs/site/style-dialect-panels-codes.md`).

## See also

- `docs/schema/keyboard-codes.md`, `docs/schema/lexicon-and-syntax.md`, `docs/schema/entry-usage-and-implementation.md`.
