---
owner: chat "ZX80-ZX81"
scope: ZX80 keyboard (MAIN-KEYS table, K/L/SHIFT planes, key_code rows) and the procedure ZX80_INKEY; the main dossier is zx80.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# ZX80: keyboard and INKEY procedure

Main dossier: `docs/systems/zx80.md`. Rules for key rows: `docs/schema/keyboard-codes.md`.

## Keyboard

- MAIN-KEYS holds 39 normal and 39 shifted codes in the order of the half-rows of port `$FE`: y = half-row 0-7 from address `$FEFE` to `$7FFE`, x = bit 0-4. The SHIFT key is bit 0 of row 0, so row 0 has 4 keys.
- All 40 keyword/key pairs of `ABBREVIATIONS` (22 single keys, 18 with SHIFT) agree with the ROM.
- In K mode the routine adds `$C0` to a letter code and enters the sum as a command token from `$E6` up: the keys **Z, L, M, P** give 255, 241, 242 and 245, the codes that are not keywords and print `?` (notes on those four character codes).
- `key_code` rows (KEYBOARD_CODES is PARTIAL): 105 rows from `KEY_MATRIX` in `data/zx80.py` (table MAIN-KEYS of the listing). Planes: `K mode` and `L mode` (unshifted; **the system decides** which applies: the syntax scanner sets the K mode flag, FLAGS bit 2, at the start of a line and after THEN, otherwise L mode, each time the edit line is scanned) and `SHIFT`. K and L differ only for the 26 letter keys; every other key has one row without plane. There is no SHIFT-K or SHIFT-L, because the shifted codes are the same in both modes (none reaches `$E6` after adding `$C0`). `hw_x` = bit 0-4, `hw_y` = half-row 0-7; the SHIFT key is a modifier row at x 0, y 0. Rules: `docs/schema/keyboard-codes.md`.
- A program can read the keys with the routine at `$013F` (KEYBOARD, which also generates the display; it returns the raw key in BC; the decoding to the table index is inline in the editor, LINE-DONE/KEY-LINE, not a callable routine) or with `IN` on port `$FE`: not entered yet (open).

## Procedure ZX80_INKEY

- `PROCEDURES` in `data/zx80.py`, dialect procedure id 1, `verified` 0: INKEY$ emulation, a non-blocking scan of the keyboard in 80 bytes (hidden in `1 REM` + 80 characters, entered with 80 POKEs, called with `LET K=USR(16427)`).
- Result in HL: the L mode code of the key (SHIFT plane if held) as in MAIN-KEYS; -1 = no key, -2 = more than one key. Checked on our emulator for all 78 keys, no key, two keys; covers IO_KEY as PARTIAL (number, not string).
- Caveat: while the BASIC loops the screen is blank (the display is generated only inside KEYBOARD and the editor: inferred from the ROM). A blocking variant (CALL `$013F`, display kept) is possible, not entered.
