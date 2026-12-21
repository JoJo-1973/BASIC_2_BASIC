# COMX BASIC V1.00 — token dispatch table, video chip colours, new sources (2026-12-04)

Addendum to `COMX_BASIC_V1.00_analysis.md`. Evidence: INFERRED (ROM) unless marked.

## 1. New sources found in `data/sources/comx35`
- `data/sources/datasheets/cdp1869.pdf`: 19-page scan of the RCA data sheet CDP1869C / CDP1870C / CDP1876C (video interface, colour generator, RGB bond-out). No text layer; OCR with `tesseract` (two-column layout, errors). Tables below were read on the OCR text: **check them on the page image** (page 11).
- `Superboard_V1_2_Manual.pdf` (99 pages): manual of the **COMX-35 Superboard V1.2** (Ed Keefe and Marcel van Tongeren, 2013-2016; firmware build 200, PC software build 91): a modern expansion board with USB, NVRAM and RAM banks. It is **not** the manual of the 80-column card. It does contain: the `USB ...` command set; `GO40`/`GO80` to switch to/from the 80-column card and 80-column auto-start; a commented address-by-address list of the Superboard system ROM (an altered COMX ROM) and of its memory map (appendix "Super Board EPROM Content"); and **appendix E**, a table of every BASIC command with token, jump-table slot and handler address (original COMX, expansion/DOS and Superboard). Secondary source (third party, modern hardware): used only to cross-check the ROM, never as primary evidence.

## 2. Token dispatch (solves the open point of the first analysis)
- The interpreter finds the handler of a statement or function through a table of **16-bit big-endian addresses at `$1500`**, indexed by `token - $80`: slot = `$1500 + 2 * (token - $80)`. Checked on the ROM for REM, RUN, PRINT, PSAVE, CTONE, DOS, POUT, TOUT, CHAR, PEEK, KEY (all equal to the Superboard appendix E addresses for the original ROM).
- Slots of operators, punctuation and a few tokens (`AND XOR OR`, `CHR$`, `MID$`, `^`, `TAB`, comparison operators...) hold other addresses or data: the Superboard table gives no handler for them, so the column is meaningful only for statements `$80-$B4` and for the function tokens that have a handler.
- Handler addresses read from the ROM (V1.00):

| Token | Keyword | Table slot | Handler address (ROM) |
|---|---|---|---|
| $80 | `REM` | $1500 | $31F9 |
| $81 | `CLS` | $1502 | $321E |
| $82 | `NEW` | $1504 | $1A47 |
| $83 | `RUN` | $1506 | $1F76 |
| $84 | `END` | $1508 | $10CC |
| $85 | `LET` | $150A | $2500 |
| $86 | `PRINT` / `PR` | $150C | $2800 |
| $87 | `GOTO` | $150E | $312A |
| $88 | `IF` | $1510 | $2600 |
| $89 | `INPUT` | $1512 | $26C8 |
| $8A | `LIST` | $1514 | $1570 |
| $8B | `GOSUB` | $1516 | $2F3C |
| $8C | `RETURN` | $1518 | $2F30 |
| $8D | `WAIT` | $151A | $31D2 |
| $8E | `DIM` | $151C | $2100 |
| $8F | `FOR` | $151E | $2300 |
| $90 | `NEXT` | $1520 | $2F00 |
| $91 | `FIXED` | $1522 | $2EE7 |
| $92 | `POKE` | $1524 | $2ABD |
| $93 | `DEG` | $1526 | $33FA |
| $94 | `RAD` | $1528 | $33FD |
| $95 | `MUSIC` | $152A | $41CC |
| $96 | `DEFINT` | $152C | $38E4 |
| $97 | `PSAVE` | $152E | $1672 |
| $98 | `PLOAD` | $1530 | $0E00 |
| $99 | `DEFUS` | $1532 | $3EFE |
| $9A | `EOP` | $1534 | $25DA |
| $9B | `DATA` | $1536 | $3234 |
| $9C | `READ` | $1538 | $3D00 |
| $9D | `RESTORE` | $153A | $25F4 |
| $9E | `EOD` | $153C | $25DD |
| $9F | `CLD` | $153E | $2BE9 |
| $A0 | `DSAVE` | $1540 | $1675 |
| $A1 | `DLOAD` | $1542 | $0E03 |
| $A2 | `TIMOUT` | $1544 | $0EE9 |
| $A3 | `NOISE` | $1546 | $41D4 |
| $A4 | `SCREEN` | $1548 | $0BC8 |
| $A5 | `COLOR` | $154A | $0BFC |
| $A6 | `CTONE` | $154C | $0D63 |
| $A7 | `TRACE` | $154E | $2E00 |
| $A8 | `CALL` | $1550 | $2C00 |
| $A9 | `VOLUME` | $1552 | $0D37 |
| $AA | `TONE` | $1554 | $41D0 |
| $AB | `SHAPE` | $1556 | $0A85 |
| $AC | `DOS` | $1558 | $0DD9 |
| $AD | `POUT` | $155A | $0DD4 |
| $AE | `EXIT` | $155C | $32D0 |
| $AF | `TIME` | $155E | $1600 |
| $B0 | `CPOS` | $1560 | $0F00 |
| $B1 | `RENUMBER` | $1562 | $221C |
| $B2 | `EDIT` | $1564 | $1808 |
| $B3 | `FORMAT` | $1566 | $32F0 |
| $B4 | `TOUT` | $1568 | $14D4 |
| $B5 | `AND` | $156A | $0DA7 |
| $B6 | `XOR` | $156C | $41D8 |
| $B7 | `OR` | $156E | $41DC |
| $B9 | `CHR$` | $1572 | $BA4F |
| $BA | `MID$` | $1574 | $AA4F |
| $BB | `^` | $1576 | $BC0F |
| $BC | `TAB` | $1578 | $AC2C |
| $BD | `>=` | $157A | $0BFB |
| $BE | `<=` | $157C | $0D32 |
| $BF | `<>` | $157E | $E6FB |
| $C0 | `STEP` | $1580 | $C032 |
| $C1 | `TO` | $1582 | $E6D4 |
| $C2 | `,` | $1584 | $1DC4 |
| $C3 | `;` | $1586 | $D41D |
| $C4 | `)` | $1588 | $A68C |
| $C5 | `THEN` | $158A | $AA9C |
| $C6 | `<` | $158C | $BAD4 |
| $C7 | `>` | $158E | $1D90 |
| $C8 | `+` | $1590 | $0BFB |
| $C9 | `-` | $1592 | $C23A |
| $CA | `*` | $1594 | $E61B |
| $CB | `/` | $1596 | $D41D |
| $CC | `=` | $1598 | $C4D4 |
| $CD | `:` | $159A | $1DA6 |
| $D4 | `SIN` | $15A8 | $2999 |
| $D5 | `COS` | $15AA | $299C |
| $D6 | `(` | $15AC | $2DF3 |
| $D8 | `ATN` | $15B0 | $299F |
| $D9 | `EXP` | $15B2 | $29A2 |
| $DA | `LOG` | $15B4 | $29A5 |
| $DB | `SQR` | $15B6 | $29A8 |
| $DC | `INT` | $15B8 | $1F00 |
| $DD | `PEEK` | $15BA | $30E8 |
| $DE | `ABS` | $15BC | $3FA5 |
| $DF | `RND` | $15BE | $2900 |
| $E0 | `USR` | $15C0 | $2C03 |
| $E1 | `INUM` | $15C2 | $2B03 |
| $E3 | `FNUM` | $15C6 | $27C1 |
| $E4 | `ASC` | $15C8 | $28B2 |
| $E5 | `LEN` | $15CA | $306D |
| $E6 | `\` | $15CC | $1BCA |
| $E7 | `SGN` | $15CE | $2A74 |
| $E8 | `MOD` | $15D0 | $1A80 |
| $EA | `NOT` | $15D4 | $19ED |
| $EB | `PI` | $15D6 | $24E2 |
| $EC | `FVAL` | $15D8 | $28AF |
| $ED | `STR$` | $15DA | $246E |
| $EE | `MEM` | $15DC | $3037 |
| $F0 | `KEY` | $15E0 | $163F |

- Internal tokens: the Superboard list gives handlers for `$D1` (named CHAR there, `$2C6A`), `$D2` (INT, `$2BB8`), `$D7` (string variable, `$2400`) and `#` (`$E2`, `$2D00`), but the V1.00 keyword table has **no word** for `$D1`, `$D2`, `$D7`, `$E2`: they are internal token values (variable and number references) that the interpreter creates when it tokenises a line; `INT` is `$DC` in V1.00. To confirm with the tokeniser.
- Differences against the Superboard list: it names the token `TIMEOUT` (the ROM table spells it `TIMOUT`), and shows `INT` twice (`$D2`, `$DC`) — in the ROM `$D2` and `$DC` both exist: to check which one is `INT` and what the other is (the manual index lists `INT`, `INUM`, `FNUM`). `FORMAT` (`$B3`) has no slot in the Superboard list but the ROM has an entry. `CARD` has no token in the base ROM (it exists only in the expansion/DOS and Superboard ROMs, handler `E817`). `USB` is a Superboard token (handler `F816`).
- The DOS statement (`$AC`) handler is `$0DD9`; the expansion/DOS ROM takes over at `$E817` (Superboard `E010`). `POUT` (`$AD`) is `$0DD4`; `TOUT` (`$B4`) is `$14D4`.

## 3. Colours and the video chip (CDP1869 / CDP1870, OCR of page 11 of the data sheet)
- Three colour data bits drive red/blue/green: **PCB** (pixel colour bit, 1 = dot), **CCB0**, **CCB1** (character colour bits; on the COMX they are bits 6 and 7 of each glyph row). The control bits **COLB1 COLB0** (set with `OUT 3`) choose how they map: 

| COLB1 COLB0 | RED | BLUE | GREEN |
|---|---|---|---|
| 0 0 | CCB0 | CCB1 | PCB |
| 0 1 | CCB0 | PCB | CCB1 |
| 1 0 | PCB | CCB0 | CCB1 |
| 1 1 | PCB | CCB0 | CCB1 |

(The OCR gives identical text for rows 10 and 11, which is suspicious: both rows must be re-read on the page image before use. Row 10 agrees with the BASIC manual: keyboard echo, bits `01` = magenta = red + blue.)
- Table "COLOR SELECT" (colour data bits RED BLUE GREEN -> colour, luminance as % of maximum): 000 black 0; 001 green 59; 010 blue 11; 011 cyan 70; 100 red 30; 101 yellow 89; 110 magenta 41 (OCR: "4"; the BASIC manual says 41); 111 white 100. These luminances agree with Table 2.3.1 of the BASIC manual.
- **Only on/off colour bits are specified; the data sheet gives no RGB values.** For the database: store the 3-bit RGB code and the luminance %, and derive display RGB (0/255 per channel) as a rule, not as measured data. The RGB bond-out version (CDP1876) outputs these bits digitally.
- Table 4, **CFC** (colour format control): with CFC = 0 the dot luminance follows the colour bits and the background luminance follows the background colour; with CFC = 1 the background and the dots take different bit groups for chrominance and luminance (OCR of the table is unreliable: re-read the image).
- **CTONE** in the ROM: the handler at `$0D63` evaluates the argument, and at `$0D7C-$0D94` clears bit 3 of the copy of the `OUT 3` byte (kept at `$41C0`) and sets it to 1 when the argument is non-zero, then re-sends `OUT 3`. `SCREEN` (`$0BC8`) changes the three low bits of the same byte (background colour `(X-1)`), `COLOR` (`$0BFC`) the colour bits. The Superboard comments list the `OUT 3` value at reset as `F0` ("normal pixel width, COLB = 11, display off, no CFC, black background") and during display as `40` ("double pixel width, COLB10 = 01, display on, no CFC"). So **CTONE = the CFC bit of the video chip (INFERRED)**, which fits the manual's "same hue as the screen, a shade brighter". The exact luminance/chroma effect must be read from the data sheet page image.

## 4. Consequences for the plan
- The Superboard ROM comments give a second, independent map of ROM routines (start-up `$0018-$0246`, SHAPE routine `$0C80`, glyph table `$0605-$0A84`, jump table, system parameters at `$41C0-$41D7`...). It confirms the glyph table found in `COMX_charsets.md`.
- Superboard adds `USB ...` statements: **question for Tassonomia**: modern-hardware variant (excluded by the inclusion criterion) or an extension of the language (new statements)? The user decides; the COMX base work does not depend on it.
- Dispatch table known: next, per-statement disassembly of the handlers gives syntax checks (argument counts, errors raised) for each keyword.

## 5. Handler analysis (first automatic pass, `tools/1802/handlers1802.py`)
- Output: `COMX_BASIC_V1.00_handlers.csv` (token, keyword, handler, errors raised directly, errors raised in local helpers, main subroutines called, I/O ports). Method: follow the code reachable from each handler through branches; a `CALL $1076` followed by one inline byte is the **error routine** (76 call sites in the ROM, codes 0-72 decimal, the numbering of manual appendix A.1).
- The error codes found agree with the manual wording in every case checked: PRINT 30 (unacceptable last character in PRINT), INPUT 17, DIM 3, FOR 11 and 12, GOSUB 13, POKE 29, COLOR 67, SCREEN 68, CTONE 69, VOLUME 70.
- Limits: static scan; data after a CALL with inline arguments may be misread as code; statements implemented behind a RAM stub (MUSIC, NOISE, TONE: handler addresses `$41CC`, `$41D4`, `$41D0` are in RAM, initialised from ROM at reset) show no data until the stub is followed.

## 6. RAM stubs and expansion hooks (read from the ROM, INFERRED)
- At reset the bytes `$0057-$0077` are copied to the system parameters `$41C0-$41E0`. Part of that block is **code**: `$41CC` MUSIC = `CALL $0B0B; RETURN`, `$41D0` TONE = `CALL $0B11; RETURN`, `$41D4` NOISE = `CALL $0B82; RETURN`, `$41D8` = `CALL $C4C4; RETURN` and `$41DC` another call into the expansion area. They are hooks that an expansion ROM can overwrite. The jump table entries of MUSIC, TONE and NOISE point at these stubs, so the real routines are `$0B0B`, `$0B11` and `$0B82` (their argument-count errors, 72, 72 and 71, agree with the manual).
- **`DOS` (`$0DD9`) and `POUT` (`$0DD4`)** are not interpreters: each stores a card type (1 for DOS, 2 for POUT) and scans the three expansion slots (OUT 1 selects the slot, the ROM window is `C000`), looking for a ROM whose byte at `C001` equals that type; the code then continues in the card at `C002`. If no card answers the BASIC raises error 62 "ROM or ROM CARD not present". This agrees with the Emma 02 configuration (`C001` = 1 for the disk ROM) and explains why the sub-commands of DOS are not in the base ROM. The printer card (type 2) is reached by `POUT`; the 80-column card by `CARD` in its own ROM.
- **`TOUT` (`$14D4`)** toggles the Q output with timing loops: it is a cassette tone generator (tape output), not documented in the manuals read; to confirm with the cassette routines.

## Tokeniser (ROM `$1E30-$1EDC`, read 2026-12-04, INFERRED from the disassembly)
The line is copied from the input buffer to `$42D0`, skipping spaces, and each element is converted:
- `!` (and the REM word) -> token `$80` (REM) followed by the rest of the line up to CR: **`!` is a one-character synonym of REM** (the V1.00 `!` glyph dot is then irrelevant to the language).
- `"` -> `$CF`, the characters up to the closing quote or CR copied verbatim, the closing quote replaced by `$CE`: **`$CF`/`$CE` are the opening/closing string-constant markers**.
- `@` -> `$D0` followed by the 4 hex digits copied as typed (16-bit hex constant, manual `@1F23`); `#` -> `$E2` followed by 2 hex digits (8-bit hex constant, manual `#FF`). Both agree with the manual.
- `\` -> `$E6` (token table: binary delimiter) and the text up to the closing `\` copied, the closing `\` becoming the internal marker `$B8` (8-bit binary constant `\10011010\`).
- other text: identifier parser (`CALL $1EBF` area): a name not in the keyword table -> `$D1` + name (numeric variable), `$D7` when it ends with `$` (string variable); keywords are found by scanning the table at `$1100`. Decimal numbers are not converted at this stage (kept as typed text; to confirm in the emulator).
So the table values `$B8`, `$CE`, `$CF`, `$D0`, `$D1`, `$D7`, `$E2` are internal markers. Open: how decimal numbers are stored, to check with the emulator.

## CDP1869/70 datasheet page 11 re-read on the image (2026-12-04) - colour tables
- **Table 5 (colour select)**, bit order **RED, BLUE, GREEN** (code = R*4 + B*2 + G): 000 black 0 %, 001 green 59 %, 010 blue 11 %, 011 cyan 70 %, 100 red 30 %, 101 yellow 89 %, 110 magenta 41 %, 111 white 100 %. (The colours list in the notes above is by luminance; this is the hardware code order.)
- **Table 3 (character colour control)**, COLB1 COLB0 -> (RED, BLUE, GREEN): 00 -> (CCB0, CCB1, PCB); 01 -> (CCB0, PCB, CCB1); 10 -> (PCB, CCB0, CCB1); 11 -> (PCB, CCB0, CCB1). Rows 10 and 11 are **identical on the image too** (datasheet as printed; keep as printed, note the oddity).
- **Table 4 (colour format control)**, CFC: with CFC = 0 background chroma and luminance come from the background R,B,G, dot chroma from CCB0/CCB1 and dot luminance from PCB; with **CFC = 1** the chroma of background **and dots** comes from the background R,B,G and only the dot luminance varies (CCB0/CCB1 and PCB): a single-hue "tone" mode. This matches `CTONE` (the CFC bit): the CTONE variants are not another set of eight colours but the same hue as the background at different luminances. (The datasheet does not state numeric luminance steps for it: INFERRED.)
- No RGB values in the datasheet: `rgb` = 0/255 per bit by rule, `rgb_source` DERIVED.

### Numeric constants (ROM $3440-$34FD, $3109, read 2026-12-04, INFERRED from the disassembly)
Correction to the tokeniser section above (which said decimals are kept as typed): a decimal number typed in a line is converted at once. The code at `$3440-$34E8` is a digit state machine (digits, decimal point, exponent); the result is stored by `$34EA` as the marker **`$D2`** (or `$D3`, `$34ED`) followed by **4 bytes**, then control returns to the tokeniser loop at `$1E4F`; a zero constant is stored by `$3109` as `$D2` followed by zero bytes. The choice between `$D2` and `$D3` follows bit 0 of R8.1 (mode register); the meaning is not established. This leaves `$D2`/`$D3` as internal markers, and the V1.00 handler `$2BB8` that the Superboard list names INT is probably the evaluation of the constant. Not yet run in the emulator: the attempts (`tok.py`..`run5.py`) stop in the keyboard wait loop before the tokeniser.

### Tokeniser run in the emulator (tools/1802/comx35_tokenise.py, 2026-12-04, TESTED in emulator, not on the machine)
Entering the tokeniser at `$1E37` from a snapshot at the BASIC idle loop (`$039A`) with the line at `$4200` gives (output at `$42D0`):
- `FOR I=1 TO 3` -> `8F D1 49 CC 31...`; `LET A=...` -> `85 D1 41 CC...`; `IF I>=3` -> `88 D1 49 BD 33...`; `DEFINT B` -> `96 D1 42 0D` (keyword tokens and `$D1` for a variable name: confirmed).
- `PRINT "HI";A+B$:GOTO 10` -> `86 CF 48 49 CE C3 D1 41 C8 D7 42 CD 87 31...`: string `$CF..$CE`, `;` = `$C3`, `+` = `$C8`, string variable `$D7`, colon `$CD`.
- `X=@1F3+\1001\` -> `D1 58 CC D0 31 46 33 2B E6 31 30 30 31 B8 0D`: `@` takes the **next four characters as typed** (here `1F3+`: the manual's `@1F3` is therefore not a valid form of exactly four digits unless the digits are padded, to test with `@01F3`) and `\1001\` is `E6`, the digits and `B8`.
- A decimal digit ends the run after it is copied raw: the code reached at `$3500` (number conversion) uses the software floating-point calls (`SEP RD`) and RAM vectors (`$428A`, `$4291` call `$1409`/`$1406`, which go to the `$000D` service) that the snapshot does not provide. Format of the 4-byte constants (`$D2`/`$D3`): still open.

## RAM hooks at $4280-$42A6 (read from the ROM, 2026-12-04, INFERRED from the disassembly)
- `$4281`/`$4283`/`$4292`/`$4294`/`$4299` are the memory pointers of the Technical Manual (see memory_pointer), not hooks.
- **Stubs in RAM**, copied from ROM at start-up (the copy at `$1ABE` moves 8 bytes from `$1ACF` to `$428A`): `$428A` = `CALL $1409; RETURN` and `$428E` = `CALL $1406; RETURN`. The two routines save RE and RC, take their entry from RF.0 (`$16` or `$1C`) and call the ROM vectors `$000D` (`LBR $037D`: **console character input**, keyboard routine) and `$0010` (`LBR $0258`: **console character output**, the print routine of the character-code table). So `$428A` is "get a character" (called from `$1845`, `$1919`, `$19A5`) and `$428E` is "put a character" (called from `$194D`, `$1983`, `$2CFC`); an expansion (80-column card, DOS) can redirect them by overwriting the RAM stubs.
- **Indirect call trampolines**: the routine at `$145B` copies 9 bytes from `$1476` to `$429E`: `$429F` and `$42A3` are each `CALL $0000; RETURN`. The code stores a target address in the operand (`$42A0-$42A1` and `$42A4-$42A5`) just before calling, so these are self-modified indirect calls: `$429F` is used at `$1C61` (token table lookup in the `$1C3A` routine), `$42A3` at `$1BB6` and `$2C45` (token to handler address tables, as in the function dispatch at `$2999`).
- Not identified: the flag byte `$4298` (`$FF` set at `$054D`, `$00` at `$163D`) and the byte `$429E` (`$44`).
- The RAM stubs `$41CC`, `$41D0`, `$41D4` of MUSIC, TONE and NOISE were already followed (section 6): they only call `$0B0B`, `$0B11` and `$0B82`.
