---
owner: chat "Documentazione"
scope: the key_code table: software codes, hardware encoding, modifiers and planes; consolidated 2026-12-06 from two overlapping sections of PROJECT.md; per-system rows are in the dossiers
status: stable
last_review: 2026-12-06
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
- The plane is the `modifier` of the row (NULL = unmodified), always written in the same way because the site makes one grid per distinct value: `SHIFT`, `CTRL`, `SHIFT + CTRL` (fixed order, ` + ` between modifiers).
- Rows of the same key in different planes share `hw_*` and have different software codes.
- A plane whose name contains "mode" (ZX80 `K mode`, `L mode`) is a **mode**: the system decides which applies, and the grid of a mode also shows the keys that have no plane.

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
