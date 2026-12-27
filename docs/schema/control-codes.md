---
owner: chat "Documentazione"
scope: control codes 0-31, the standard ASCII names (ascii_control) and machine.char_encoding; consolidated 2026-12-06 from PROJECT.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Control codes and standard names

Three separate things:

1. `character_code` says what the dialect does with each code (unchanged by this rule).
2. The standard ASCII names (NUL ... US, DEL, with the ASCII aliases only; the legends printed on a teletype or a keyboard are names of the codes of the machine, in `character_code`) are one shared vocabulary, the table `ascii_control` (33 rows, `data/base.sql`), never copied into the dialects.
3. The attribute `machine.char_encoding` (`ASCII` / `ASCII_BIT7` / `PROPRIETARY` / NULL = not entered) says whether the names apply.

## When the names apply

- Only for ASCII and ASCII_BIT7, computed on `code & $7F`. Apple-1: `$8D` shows as `CR`, with `$8D` still the real value; the always-set bit 7 is a property of the hardware, not a second alphabet.
- For PROPRIETARY machines no ASCII name is ever shown: code 0 of the ZX80 is not NUL.
- Present values (database of 2026-12-06): ZX80, FX700P, PB100, TRS80_PC4 and COMX35 are PROPRIETARY; GE225, GE235, GE635 and ALTAIR_8800 are ASCII; APPLE1 and REPLICA1 are ASCII_BIT7.

## Keyboard and output differ

- The keyboard can emit a code (CTRL + key) that the output device ignores or treats differently. The notes of each code say both. Apple-1: the codes the keyboard can give are the real ones, the others duplicates. ASR-33 (two modules: TELETYPE_ASR33, 1963, ALT MODE; TELETYPE_ASR33_ESC, 1974, ESC): CTRL gives all of 0-31 (check against `docs/systems/dartmouth-asr33-keyboard.md`), but in print only BEL, LF, CR, DC1-DC4 and WRU do something.
- The key code table shows the standard name as a secondary label under the code only when the encoding is ASCII; the legend printed on the key (`RUBOUT`, `ALT MODE`, `RETURN`) stays in `key`.

## See also

- `docs/schema/keyboard-codes.md`, `docs/schema/control-structures.md` (loops and subroutines; the site display of the ASCII names is in this file), `docs/systems/dartmouth-asr33-keyboard.md`.

## Site display of the names

For machines with `machine.char_encoding` ASCII or ASCII_BIT7 the dialect page shows the standard name from `ascii_control`, computed on `code & $7F`. Character codes: CONTROL cells show the abbreviation as the label; other cells get it as a small secondary label under the code; tooltip: abbreviation, full name, aliases. Keyboard codes: abbreviation as a secondary label under the software code (the key legend stays primary), also in the "Keys without a hardware position" list. PROPRIETARY or NULL encodings never show it. Without the table or the column the site is unchanged (`SiteData.ascii_name`, `templates/dialect.html`, `style.css` `.ascii-ab`, `.kn`).
