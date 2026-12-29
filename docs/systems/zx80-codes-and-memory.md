---
owner: chat "ZX80-ZX81"
scope: ZX80 character sets, character codes, token codes, table states, random numbers, edge cases checked on an emulator, memory layouts; the main dossier is zx80.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# ZX80: character sets, codes and memory

Main dossier: `docs/systems/zx80.md`. ROM check of the memory layouts: `docs/systems/zx80-rom-check.md`.

- 128 glyphs and 128 screen codes (0-63 and 128-191, the second half in inverse video), each screen code showing the glyph with the same number; bitmaps taken from `data/sources/zx80/zx80_charset.png` and written in `data/zx80.py`. The image confirms the order `=` `>` `<` of codes 22-24.
- 256 character codes: 128 printable, 2 control, 39 tokens (213-254, except 241, 242, 245), 87 unused printed as `?` (64-127 except 118, 192-211, 241, 242, 245, 255). Printable codes show the screen code with the same number (0-63 and 128-191), except two: **the order of the glyphs in the ROM is not the internal character code** of the ZX80 (a proprietary encoding, not ASCII). Glyph 1 is the quote, but code 1 is not printable (`PRINT CHR$(1)` prints nothing): it is the string terminator (control) and the byte with which typed quotes are stored in the program, so the keyword `"` has token $01 (checked on an emulator: `10 PRINT "ABC"` is stored as `0 10 244 1 38 39 40 1 118`; the manual's token table lists $D4). The printable quote is code 212 (screen code 1): it cannot be typed from the keyboard but can be put in string variables. Code 118 ($76) is NEWLINE (control, end of a program line).
- Table states: glyphs, screen codes, character codes, errors, operator precedence, program in memory, variables in memory complete; keyboard codes PARTIAL (the ZX80 BASIC has no key reading statement; the 105 `key_code` rows come from the ROM key table, see `docs/systems/zx80-keyboard.md`); colors (black and white display) and musical notes (no sound) not applicable.
- Random numbers (notes of RND, the first text written in Markdown: a numbered list, one step per line, formulas as inline code): seed n (read as an unsigned 16-bit number, so -5 is 65531; 0 counts as 65536), `m = (n*77) MOD 65537` (65536 counts as 0), `RND(x) = u*m/65536 + 1` where `u = x AND 65535` (x as an unsigned 16-bit number), result read as a signed 16-bit integer, then n = m. So RND(n) with n<0 gives 1 to 32767 or -32768 to n (the manual says -32768 to n-1). Checked against the first 23 values of `RANDOMISE 5` with `RND(100)` and with `RND(-10)` on an emulator and of `RANDOMISE -5` with `RND(100)` (all entered as verified examples).
- Edge cases checked on an emulator (each also entered as a verified example): `PRINT 1/0` → `6/-2`; `DIM A(-10)` → `3/-2` (a direct command reports line -2, now also in the notes of the error table); `ABS(-32768)` cannot be typed (the syntax check rejects 32768), but `ABS(-32767-1)` wrongly gives -32768 with no error — a ROM bug, kept in the notes of ABS while its returned range stays 0..32767; CHR$ takes its argument modulo 256 (`CHR$(256+38)` = `CHR$(38)` = A; the old 0-255 limit was removed); `CODE("")` gives 1 (the string terminator); `TL$("")` gives the empty string.
- Memory: program line = line number (2 bytes, big endian), tokenized text, NEWLINE ($76); nothing before the program, `$00, $00` after it. Variables area: nothing before, `$80` after. Integer values little endian (also array elements and the loop limit); the line number of a loop control variable (FOR line + 1) is also little endian (corrected after the ROM listing check, `docs/systems/zx80-rom-check.md`).

## Character model (2026-12-20)

- Character codes: 128 PRINTABLE (codes 0-63, 128-191), 39 PRINTABLE tokens (`is_token = 1` + `keyword_id`), 87 UNUSED with `unused_behaviour = DEFAULT_GLYPH` (screen code 15, the glyph `?`), 2 CONTROL (code 1 string terminator, `$76` NEWLINE). The dialect owns all rows (no firmware row: the machine has no Kernal).
- Screen codes: 0-63 and 128-191 map to the glyph with the same number; the inverse is a separate tile of the ROM (`glyph.inverse_of`). `$76` is `hw_interpreted = 1` (NEWLINE of the display file). No `code_attribute` rows: the machine has no attribute other than the inverse tile.
- Charset: one set, `is_default = 1`, no language or country. Unicode matches are `INFERRED`.
- Key codes: `decoded_by = ROM`; K and L mode are `plane_state`, SHIFT is the modifier. Key sequences are not stored.

## PRINT of the codes 112-119 (2026-12-28)

`PRINT CHR$(n)` for n = 112 to 119 prints one `?` (screen code $0F) and ends with report 0/-2, including n = 118 (NEWLINE): PR-STRING at $070C sends every code with bit 6 set to PO-TOKEN ($0584), which prints `?` for codes below $D4. Read from the listing (INFERRED) and seen on MAME 0.289; EightyOne not yet run. The earlier expectation "nothing visible" on the internal emulator was a guess, not a result.
