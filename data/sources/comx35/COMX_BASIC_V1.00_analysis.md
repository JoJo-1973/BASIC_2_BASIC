# COMX-35 BASIC V1.00 — first analysis (2026-12-04)

Chat "COMX-35 (e derivati)". **Preliminary**: nothing here is in the database yet. Evidence marks as in the project:
MANUAL = stated by a manual (OCR text, not checked on the page images), INFERRED = read in the ROM or deduced, TESTED = none yet.

## 1. Sources used
- ROM: `tools/emulators/external/Emma_02/data/Comx/comx35.bin` (16384 bytes, md5 `2abe3e8eca2bda786359e2e6cca432b2`), the BASIC V1.00 ROM of the COMX-35. Not copied into the project (third-party, repository is public).
- Manuals in this folder, read as text extracted with `pdftotext` (the PDFs are scans with OCR): *Introduction to BASIC Programming* ver2 (177 pages) and ver1 (171 pages), *COMX 35 Technical Manual* (66 pages). The two DOS manuals were not read.
- Tool written for this analysis: `tools/1802/dis1802.py` (first-pass linear disassembler of the documented 1802 set; no emulator yet).

## 2. ROM identity
- Banner at `$1017`: `tuvw BASIC V1.00` (the four leading codes `$74-$77` are not letters: probably the logo glyphs, INFERRED), then `READY` at `$1048`; copyright text at `$00D9`: `COPYRIGHT ~ 1983 BY C O M X WORLD OPERATIONS LTD`. Error report format in the ROM: `ERR CODE n AT LINE x` (`$1098`, `$10B1`); the messages themselves are **not** in the ROM (numeric codes only, text only in the manual).
- The ROM is the one the Technical Manual calls "COMX BASIC V1.00 ROM": the manual's listing of the standard call and return routines matches the bytes at `$2E13` (SCRT call, R4) and `$31EA` (SCRT return, R5; R6 = link, R2 = stack): checked.
- Other strings found: `TAPE READ  ERROR`, `PREV FILE CLOSED`, `<MEM WARN>`, `COMP BR` (meanings to be found in the code).
- Emma 02 uses `comx35.1.3.bin` for both PAL and NTSC machines, so V1.00-V1.03 are not video-standard specific; the 1.04 ROMs have separate NTSC/PAL files (banner `NTSC/PAL BASIC V1`). The manual says the machines differ (9/8 raster lines per character, timer 50/60 Hz, parameter `$41CA` = 9 PAL / 8 NTSC): how this is handled by a single ROM is open.

## 3. Token table (read from the ROM at `$1100-$132F`)
Format of an entry (INFERRED from the data): `[attribute byte][name, last character with bit 7 set][token byte]`. The **low nibble of the attribute is the length of the entry up to the token** (name length + 1) in every row; the high nibble (`0`, `2`, `6`, `A`) is a class flag whose meaning is not known yet (statements with fixed parsing vs. free parsing? to find in the interpreter). Statement tokens `$80-$B4` come first in the table, then functions, logical operators and punctuation; the table is **not** sorted by token. A second copy of the operator tail starts at `$1330` (attribute `$FF`): to understand.
- 103 rows, 102 distinct tokens (`PR` and `PRINT` share `$86`). Unused values inside `$80-$F0`: $B8, $CE-$D3, $D7, $E2, $E9, $EF (possibly internal markers; to check in the code).
- Token $C2 `,`, $C3 `;`, $C4 `)`, $C6 `<`, $C7 `>` and the operators are tokens too (as on the Apple I, punctuation is a keyword).

| Token | Keyword | Table attr | ROM offset | Kind (from manual) | Notes |
|---|---|---|---|---|---|
| $80 | `REM` | $A4 | $1100 | statement/command |  |
| $81 | `CLS` | $24 | $110D | statement/command |  |
| $82 | `NEW` | $24 | $1112 | statement/command |  |
| $83 | `RUN` | $04 | $1117 | statement/command |  |
| $84 | `END` | $24 | $111C | statement/command |  |
| $85 | `LET` | $64 | $1121 | statement/command |  |
| $86 | `PR` | $63 | $112D | statement/command | alias of PRINT (same token $86) |
| $86 | `PRINT` | $66 | $1126 | statement/command |  |
| $87 | `GOTO` | $65 | $1131 | statement/command |  |
| $88 | `IF` | $63 | $1137 | statement/command |  |
| $89 | `INPUT` | $66 | $113B | statement/command |  |
| $8A | `LIST` | $65 | $1142 | statement/command |  |
| $8B | `GOSUB` | $66 | $1148 | statement/command |  |
| $8C | `RETURN` | $67 | $114F | statement/command |  |
| $8D | `WAIT` | $25 | $1157 | statement/command |  |
| $8E | `DIM` | $64 | $115D | statement/command |  |
| $8F | `FOR` | $64 | $1162 | statement/command |  |
| $90 | `NEXT` | $65 | $1167 | statement/command |  |
| $91 | `FIXED` | $66 | $116D | statement/command |  |
| $92 | `POKE` | $25 | $1174 | statement/command |  |
| $93 | `DEG` | $64 | $117A | statement/command |  |
| $94 | `RAD` | $64 | $117F | statement/command |  |
| $95 | `MUSIC` | $66 | $1184 | statement/command |  |
| $96 | `DEFINT` | $67 | $118B | statement/command |  |
| $97 | `PSAVE` | $66 | $1193 | statement/command |  |
| $98 | `PLOAD` | $66 | $119A | statement/command |  |
| $99 | `DEFUS` | $26 | $11A1 | statement/command | define start of user space |
| $9A | `EOP` | $24 | $11A8 | statement/command | prints end-of-program pointer |
| $9B | `DATA` | $65 | $11AD | statement/command |  |
| $9C | `READ` | $65 | $11B3 | statement/command |  |
| $9D | `RESTORE` | $28 | $11B9 | statement/command |  |
| $9E | `EOD` | $24 | $11C2 | statement/command | (in manual index) |
| $9F | `CLD` | $24 | $11C7 | statement/command | clear data |
| $A0 | `DSAVE` | $66 | $11CC | statement/command |  |
| $A1 | `DLOAD` | $66 | $11D3 | statement/command |  |
| $A2 | `TIMOUT` | $67 | $11DA | statement/command |  |
| $A3 | `NOISE` | $66 | $11E2 | statement/command |  |
| $A4 | `SCREEN` | $67 | $11E9 | statement/command |  |
| $A5 | `COLOR` | $66 | $11F1 | statement/command |  |
| $A6 | `CTONE` | $66 | $11F8 | statement/command |  |
| $A7 | `TRACE` | $66 | $11FF | statement/command |  |
| $A8 | `CALL` | $65 | $1206 | statement/command |  |
| $A9 | `VOLUME` | $67 | $120C | statement/command |  |
| $AA | `TONE` | $65 | $1214 | statement/command |  |
| $AB | `SHAPE` | $66 | $121A | statement/command |  |
| $AC | `DOS` | $64 | $1221 | statement/command | not in the Introduction manual |
| $AD | `POUT` | $65 | $1226 | statement/command | not in the Introduction manual (emma02: replaced by CARD with the expansion box) |
| $AE | `EXIT` | $65 | $122C | statement/command |  |
| $AF | `TIME` | $65 | $1232 | statement/command |  |
| $B0 | `CPOS` | $65 | $1238 | statement/command |  |
| $B1 | `RENUMBER` | $69 | $123E | statement/command |  |
| $B2 | `EDIT` | $65 | $1248 | statement/command |  |
| $B3 | `FORMAT` | $67 | $1105 | statement/command | token $B3 is out of order (after EDIT $B2, before TOUT $B4) |
| $B4 | `TOUT` | $65 | $124E | statement/command | not in the Introduction manual |
| $B5 | `AND` | $64 | $12D1 | logical operator |  |
| $B6 | `XOR` | $64 | $12D6 | logical operator |  |
| $B7 | `OR` | $63 | $12DB | logical operator |  |
| $B9 | `CHR$` | $05 | $12DF | function |  |
| $BA | `MID$` | $05 | $12E5 | function | manual OCR prints MID? |
| $BB | `^` | $02 | $12EB | operator | exponentiation (manual prints it as an up arrow) |
| $BC | `TAB` | $04 | $12EE | function |  |
| $BD | `>=` | $03 | $12F3 | operator |  |
| $BE | `<=` | $03 | $12F7 | operator |  |
| $BF | `<>` | $03 | $12FB | operator |  |
| $C0 | `STEP` | $65 | $12FF | statement part |  |
| $C1 | `TO` | $63 | $1305 | statement part |  |
| $C2 | `,` | $02 | $1309 | punctuation |  |
| $C3 | `;` | $02 | $130C | punctuation |  |
| $C4 | `)` | $02 | $130F | punctuation |  |
| $C5 | `THEN` | $65 | $1312 | statement part |  |
| $C6 | `<` | $02 | $1318 | operator |  |
| $C7 | `>` | $02 | $131B | operator |  |
| $C8 | `+` | $02 | $131E | operator |  |
| $C9 | `-` | $02 | $1321 | operator |  |
| $CA | `*` | $02 | $1324 | operator |  |
| $CB | `/` | $02 | $1327 | operator |  |
| $CC | `=` | $02 | $132A | operator |  |
| $CD | `:` | $02 | $132D | punctuation |  |
| $D4 | `SIN` | $04 | $1254 | function |  |
| $D5 | `COS` | $04 | $1259 | function |  |
| $D6 | `(` | $02 | $125E | punctuation |  |
| $D8 | `ATN` | $04 | $1261 | function |  |
| $D9 | `EXP` | $04 | $1266 | function |  |
| $DA | `LOG` | $04 | $126B | function |  |
| $DB | `SQR` | $04 | $1270 | function |  |
| $DC | `INT` | $04 | $1275 | function |  |
| $DD | `PEEK` | $05 | $127A | function |  |
| $DE | `ABS` | $04 | $1280 | function |  |
| $DF | `RND` | $04 | $1285 | function |  |
| $E0 | `USR` | $04 | $128A | function |  |
| $E1 | `INUM` | $05 | $128F | function |  |
| $E3 | `FNUM` | $05 | $1295 | function |  |
| $E4 | `ASC` | $04 | $129B | function |  |
| $E5 | `LEN` | $04 | $12A0 | function |  |
| $E6 | `\` | $02 | $12A5 | punctuation | binary-number delimiter (manual: 8-bit binary values) |
| $E7 | `SGN` | $04 | $12A8 | function |  |
| $E8 | `MOD` | $04 | $12AD | function |  |
| $EA | `NOT` | $64 | $12B2 | logical operator |  |
| $EB | `PI` | $03 | $12B7 | function |  |
| $EC | `FVAL` | $05 | $12BB | function |  |
| $ED | `STR$` | $05 | $12C1 | function |  |
| $EE | `MEM` | $04 | $12C7 | function |  |
| $F0 | `KEY` | $04 | $12CC | function | function: ASCII code of the key pressed, 0 if none |

### Keywords against the manual (ver2, A.4 index)
- In the ROM and not in the Introduction manual: `DOS`, `POUT`, `TOUT` (statements; emma02 says `CARD` replaces `POUT` when the expansion box is present and that DOS/CARD start at `@E817`); `EXIT` and `CPOS` are in the index. Their syntax is probably in the expansion/DOS documentation: to look for.
- In the manual and not a keyword: `JOYSTICK` (not a token: the joystick sends key codes read by `KEY`; the text gives 135, 137, 138, 139 but also says up = 136, so one code is an OCR slip), `CNTL` (key, not a word), `RUN +` (index entry; a form of RUN, to read on p. 110).
- The manual lists AND, OR, XOR, NOT as operators with the same priority as `+` and `-`; NOT needs its argument in parentheses.

## 4. What the manuals add (MANUAL, to verify on the ROM)
**Memory map** (Technical Manual): `0000-3FFF` ROM (BASIC interpreter, TV and keyboard system, cassette system); `4000-43FF` system parameters; `4400-BDFF` BASIC program and data, system stack top at `BDFF`; `BE00-BFFF` reserved for the DOS; `C000-DFFF` eight 8 KB banks for expansion; `E000-EFFF` inter-bank; `F400-F7FF` character RAM (128 characters, 9 bytes each on PAL, 8 on NTSC); `F800-FFFF` screen page memory.
**Pointers** (five 16-bit, high byte first): `4281-4282` start of user space; `4283-4284` end of user space (first byte not used by the program; `EOP` prints it); `4292-4293` end of arrays / start of strings; `4294-4295` (text garbled, "... of arrays"); `4299-429A` end of variables. Start of user space is `4400` after reset; `DEFUS expr` moves it (rounded down to a page, never below `4400`); user program text starts at the 12th byte of the user space (the first 11 bytes are reserved).
**Program line** (Technical Manual): line number (16 bits, high first), length (bytes after the number), token, contents, end of line `$0D`.
**Numbers**: integers and floats both stored on 32 bits; integers -2147483647..2147483647 (exact), floats about +-0.170141E39 with six digits of mantissa; a number typed without decimal point or `E` is an integer. `DEFINT [name]`: variables A..name integer (no name = all floating point); `NEW` resets all to floating point; `INUM`/`FNUM` convert; error 07 "MIXED MODE calculation" exists (rule to read in the text).
**Notation**: `@` 16-bit hexadecimal, `#` 8-bit hexadecimal, `\...\` 8-bit binary; `PEEK`/`POKE` addresses in decimal or hex; exponent `^`; inequality `<>`; separators `:` between statements, `;` and `,` in PRINT (`,` leaves 8 spaces); `LET` optional.
**Strings**: up to 127 characters (error 66), string arrays `A$(n)`, concatenation with `+`, substring `MID$(a$,start,len)` (the manual shows LEFT$/RIGHT$ as combinations of MID$), `CHR$`, `ASC`, `LEN`, `STR$`, `FVAL`.
**Errors**: 73 codes, 00-72 (appendix A.1; codes 59-61 RESERVED). The ver1 and ver2 appendices agree code by code; only 5 wordings differ (punctuation, "can not"/"cannot", a line break).
**Other facts**: `FIXED 0..6` digits after the point; `DEG`/`RAD`; `TIME(n)` counts 50/s (PAL) or 60/s (NTSC); `PSAVE` saves from `4200` to end of program space (machine code included) and `PLOAD` restores the start of user space; CNTL C / R / S / I K M L editing keys; self-test at reset (SPACE + RT).

## 5. Open points found so far
1. Manuals ver1 and ver2 are **not** the same text (ver1: cassette in section 2.5, 171 pages; ver2: section 3.13, 177 pages, a new 3.15-3.16): only the error appendix was compared. A section-by-section comparison is needed before choosing the primary source for each entry.
2. The OCR is unusable for exact syntax (OCR slips such as `MID?`, `B1F23`, `A?`): every syntax form must be read on the page images.
3. The Technical Manual mentions a "System Software Bulletin" (issues 1 and 2): check whether it describes ROM revisions (it could explain V1.01-V1.03; the ROMs differ by 2-5 bytes).
4. The 16 KB ROM must be disassembled and run: dispatch tables, error raising points, number format, line editor, cassette format. A table of 33 addresses at `$15A0` and one of 21 at `$1500` look like jump tables but may be SCRT calls with inline addresses; the disassembler must know `D4 hh ll` (CALL) and `D5` (RETURN) first.
5. Hardware/emulation: no 1802 emulator in `tools/`; EMMA-02 (Windows) is the reference emulator, ours would be built on the ROM like the Z80 and 6502 ones.

## DSAVE / DLOAD in the code (INFERRED, first reading, not tested)
- `DSAVE` ($1675) sends two blocks through the byte-send routine at $0FD2: a block of type `$11` that starts with the bytes at $4400 (the system page; the count is derived from R3) and a block of type `$12` that starts with a header of pointer differences and then the data area. `DLOAD` ($0E03) reads a type `$11` block and a type `$12` block, copies the bytes to memory and adds the loaded sizes to the pointers at $4400.
- So the code does not restrict the data blocks to arrays. Whether the simple variables sit inside the saved area was not followed: the allocation of simple variables was not read. The manual (Introduction ver2, sec. 3.13.2 p. 65) says numbers, strings and/or arrays.
- The Emma result (A and B print 0 after DLOAD) is not explained by this reading. Open: where the simple variables live and whether DLOAD resets them after loading.
- Emma test of 2026-12-28 (tape, core V1.00): arrays (one, two, two-dimensional) and string variables come back after DLOAD; simple numeric variables stay 0 even when saved together with an array. The manual text does not exclude them; the reason is not known (TESTED result, cause open).
