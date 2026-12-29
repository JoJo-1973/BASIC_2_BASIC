# COMX-35 expansion cards: how BASIC reaches the ROM of a card (CARD and CALL) - analysis (2026-12-05)

Work order of the Web interface chat. Sources: `expansion.bin` (box EPROM, md5 6bf6b4f4bcb51e4691f133eef15e68b1, firmware
`$E800-$EFFF`) disassembled by hand with the SCRT convention (`D4 hh ll` = call, the one `dis1802.py` does not know);
`printer.bin`, `rs232.bin`, `f&m.printer.1.2.bin`, `thermal.bin`, `fdc.bin`, `80column.1.0.bin`, `usb_super.bin` (Emma 02 folder);
the printer interface manual (Dutch, 4 sheets, page images `_pagine/prn-1..4.png`, quoted as "sheet n") and the expansion box manual
(`expansionboxmanual.pdf`, p. 4). Nothing was run. Evidence tags: MANUAL where the manual says it; INFERRED where it comes from the code.

## 1. What the box does for `CARD`
Tokenised form: `CARD` (`$AD`), then `$D1` and the letter (`S T P B M V Q`), then for `T`, `P`, `B`, `S` the number as `$D2` + a 32-bit
integer (big endian). Dispatch at `$E817` (as in COMX_expansion_box_analysis.md). Every handler first sets the card id it wants in
`$BF41`; the other variables are `$BF42` (slot byte of the selected card), `$BF43` (slot of the DOS card), `$BF44` (slot of the 80-column card).

**Search of the card** (`$EB19`, used by `T`, `P`, the DOS entry): for each slot bit `$02, $04, $08, $10` the routine writes the bit to the
slot latch (`OUT 1`), reads the card id from `$C001` and compares it with `$BF41`; the first slot that matches is selected and its bit is
stored in `$BF42` and returned in R9.0; no match returns R9.0 = 0, and the handler prints `NO THERMAL PRINTER CARD` (T), `NO PRINTER CARD` (P),
`NO DOS CARD`. The card header is `$00` at `$C000` (a marker: byte 0 of every card ROM), the card id at `$C001`.

**`CARD Tm`** (`$E8FB`): id 2 (thermal). After the letter it needs `$D2` and three zero bytes, so the number must be 0-255 and is
**mandatory**: with no number, a number that is not an integer constant, or m > 8, it jumps to `$EC9D` (SYNTAX ERROR). m = 0 to 8 call the
routine at **`$C040`, `$C050`, `$C060`, `$C080`, `$C0A0`, `$C0C0`, `$C0D0`, `$C0E0`, `$C0F0`** (a table of comparisons, not an arithmetic rule:
`$C070`, `$C090` and `$C0B0` are skipped, which are the gaps of the thermal ROM table). After m = 7 it calls `$E8AF` again (hooks).
Then `$EB50` (skips to the end of the line) and returns to BASIC.

**`CARD Pm`** (`$E9AA`): id 1 (printer, parallel or serial). Same syntax rules (mandatory number); m = 0 to 11 call **`$C040 + 16 x m`**
(`$C040, $C050, ... $C0F0`, one comparison per value); m > 11 is a SYNTAX ERROR. The mapping is regular.

**`CARD Bm`** (`$EA6D`): bank of the RAM card, m = 0 to 3 (4 or more: SYNTAX ERROR); with no number (end of line) it jumps to `$EAF0`
(shows the current bank by printing a character; not traced further). It finds the RAM card **without an id**: for each slot it writes `$5A` at
`$C000` and reads it back; the card whose `$C000` holds `$5A` is RAM. Then the bank number goes into bits 5-6 of the slot latch (`OUT 1`).
No RAM found: `NO RAM CARD`.

**`CARD Sn`** (`$EB57`): n = 1 to 4 mandatory (m = 0 or 5 and over: SYNTAX ERROR). It selects the slot; if `$C000` is writable (a RAM test
with `$0A` and `$A5`) the slot is just selected; if `$C000` is not zero the message is `EMPTY SLOT`; otherwise it reads the card id at `$C001`:
**id 4 (80 columns)**: the slot byte is stored in `$BF44` and **`$C010` of the card is called** (initialisation; the box then hooks the keyboard
and the screen); **id 1, 2, 3**: the slot is selected and nothing else happens (the ROM of those cards has no start-up code that `CARD S` runs);
**id 5 or more**: **`$C010` of the card is called** (the generic start-up of a card; the Superboard, id 33, has `LBR $C742` there).
`CARD Q` (`$EB0A`): clears `$BF44` and restores the hooks (back to 40 columns). `CARD M`, `CARD V` (`$ECB8`, `$ED1E`): memory move and compare of the box itself, not of a card.
`DOS` (token `$AC`, `$E86D`): id 3 (disk), stores the slot in `$BF43` and jumps to **`$D003`** of the card.

## 2. The selector `CALL (@C040,n)` (PSEL)
The BASIC `CALL (@addr,n)` puts n in R8 (the one-argument form does not load R8 in the CALL handler, `$2C00`: the value is whatever R8 held;
the manual does not say what `CALL (@C040)` alone does: **da verificare**, probably an effect of the leftover R8). In the printer ROMs (`printer.bin`,
`rs232.bin`, `f&m.printer.1.2.bin`) PSEL (`$C3CF` / `$C429`) is **`CALL (@C040,n)` -> `$C050 + 16 x n`** for n = 0 to 10 (R8.1 must be 0 and R8.0 < 11;
otherwise the ROM message `<NO-SUCH-COMMAND>` / `<NO SUCH COMMAND>`). So **`CARD Pm` = `CALL (@C040,m-1)` for m = 1 to 11** exactly, and **`CARD P0` = `CALL (@C040)`**, the
selector itself (the box calls `$C040` without loading R8 either). The manual's "P = 0 to 10" and "1 to 11" are both right for different things:
P1-P11 are the entries `$C050`-`$C0F0`; the printer card has 11 slots n = 0-10, the box accepts m = 0-11 (m = 11 and n = 10 are the same routine).
Where a slot of the table is `DUMMY` (`$C0B0` n = 6, `$C0D0` n = 8, `$C0F0` n = 10 in the parallel ROM) the entry prints the "no such command" message.

**The thermal card is different**: its PSEL (`$C2EE`) is not the same selector: it compares the code with 0, 1, 3, 5, 8, 9, 11 and runs `$C112, $C14D,
$C163, $C13D, $C158, $CDE1, $CB05` (the bodies of PMODE0, 1, 2, 3, 5, 6 and the list of the entries); other codes: `WRONG SELECT CODE`. PSEL n therefore does not equal `CARD Tm` (T3 = `$C080`, PSEL 3 = `$C163` = the body of PMODE2 = T3: the same routine through the entry `$C080`; PSEL 0 = `$C112` = body of PMODE0 = T1, not `$C040`). The
select codes are a list of comparisons in the code (0, 1, 3, 5, 8, 9, 11), not positions in the table; what the codes stand for is not stated in any source (**da verificare**).

## 3. Each ROM: entries and aliases (CALL address; ROM name; target; CARD; PSEL n)
Parallel `printer.bin` (V1.00, card 1) and `f&m.printer.1.2.bin` (same first 2 KB plus TABELSEL, CHARACTER, RECALL):
| CALL | name | target | CARD | PSEL n | function |
|---|---|---|---|---|---|
| `$C040` | PSEL | `$C3CF` | P0 | - | selector (needs n) |
| `$C050` | PMODE0 | `$C115` | P1 | 0 | printer off, text back to the screen only (manual sheet 1 a) |
| `$C060` | PMODE1 | `$C135` | P2 | 1 | printer on, text to the printer only, special characters as `#` + hex (sheet 1 b) |
| `$C070` | PMODE2 | `$C12C` | P3 | 2 | as `$C060`, special characters sent to the printer (sheet 1 c) |
| `$C080` | PMODE3 | `$C12F` | P4 | 3 | as `$C060`, text also on the TV (sheet 1 d) |
| `$C090` | PMODE4 | `$C132` | P5 | 4 | as `$C070`, text also on the TV (sheet 1 e) |
| `$C0A0` | PMODE5 | `$C124` | P6 | 5 | typed keys are not printed (sheet 1 f) |
| `$C0B0` | DUMMY (F&M: TABELSEL) | `$C3F7` (F&M: `$C987`) | P7 | 6 | none in the parallel ROM; settings program in the serial ROM (sheet 1 g) |
| `$C0C0` | MDUMP | `$C444` | P8 | 7 | memory dump (also `$C109`; appendix, sheet 4) |
| `$C0D0` | DUMMY (F&M: CHARACTER) | `$C3F7` (F&M: `$C933`) | P9 | 8 | none (F&M: character set choice) |
| `$C0E0` | PTEST | `$C55E` | P10 | 9 | self test of the card (sheet 1 h and 3) |
| `$C0F0` | DUMMY (F&M: RECALL) | `$C3F7` (F&M: `$CF8F`) | P11 | 10 | none (F&M: recall) |
| `$C100`, `$C103`, `$C106` | - | `$C2F4`, `$C2B2`, `$C2EC` | none | none | unnamed jumps, **CALL only** (not traced) |
| `$C109` | - | `$C444` | none | none | memory dump, second entry (**CALL only**; same routine as `$C0C0`) |
| `$C10C` | - | `$C66E` | none | none | memory copy, 256 bytes at a time (**CALL only**; sheet 4) |
| `$C10F` | - | `$C70F` | none | none | look at and change memory (**CALL only**; sheet 4) |
F&M extras (CALL only, no CARD form, no PSEL code): `$C030` TABELSEL (-> `$C987`, the menu A-K), `$C800` PSAVE+ (`$CDDC`), `$C810` PLOAD+ (`$CE3B`), `$C820` DSAVE+ (`$CEAB`), `$C830` DLOAD+ (`$CEFA`).

Serial `rs232.bin` (card 1, `SERIAL INTERFACE  V1.00`): same table with other targets: PMODE0..5 `$C115, $C136, $C12D, $C130, $C133, $C125`; **`$C0B0` PSET -> `$C54C`** (settings program; also P7, PSEL 6; manual sheet 1 g and 2: `CALL (@C0B0)`); **`$C0E0` PTEST -> `$C44F`** (P10, PSEL 9); DUMMY (`$C0C0`, `$C0D0`, `$C0F0`) -> `$C4A6`; PSEL `$C429`. The memory programs are **not in this ROM** (no `$C0C0` MDUMP; no strings `SOURCE=`, `MODIFY ADDRESS`), although the manual (V2.00) lists `$C109`, `$C10C` and `$C10F`; here the jump table holds five jumps `$C216, $C1CA, $C20F, $C4C0, $C7A5` (not identified). Defaults of the settings at `$C7FC-$C7FF`.

Thermal `thermal.bin` (card 2): table `$C040` PSEL, `$C050, $C060, $C080, $C0A0, $C0C0, $C0D0, $C0E0, $C0F0` = PMODE0..7 = **`CARD T1`..`T8`**; `CARD T0` = `$C040`; PSEL codes above. CALL only: `$C100` (`$C1D7`), `$C103` (`$C2BB`), `$C106` (printer off, no line feed), `$C109` (same as `$C0C0`), `$C10C` (memory move), `$C10F` (memory modify). PSEL-only: none (its bodies are the same routines).

## 4. Other cards
- **80-column** (`80column.1.0/1.1.bin`, id 4): `CARD Sn` stores the slot in `$BF44` and calls `$C010` (the code starts there: `SEX R2` ...; the manual says `CALL (@C011)` for the same start-up: one byte different, to check); `CARD Q` restores the 40-column hooks; no other entry is called by BASIC (the hooks `$C0E9` input, `$C24A` output are installed by the start-up). No PSEL, no PMODE table.
- **Disk** (`fdc.bin`, id 3): not CARD/CALL: `DOS` -> box `$E86D` -> `$D003` of the card, which matches the sub-command word in its own table. No PSEL.
- **Superboard** (`usb_super.bin`, id 33; its own SB BASIC ROM contains `CARD` at `$E817`): header `USB CARD V1.0`; `$C010` `LBR $C742` (start-up run by `CARD S4`), `$C013` `LBR $C453`, `$C016` `LBR $CD00` (not identified). The `USB` statement (`$F816`) is in the SB BASIC ROM. `CARD Bx`, `Sx`, `Fx` as statements and functions are in the manual (Superboard notes): **not mapped to addresses here: da verificare**.
- **EPROM programmer** (id 5), **network** (id 6): no ROM available; `CARD S` on such a card would call `$C010` (rule above); nothing else known.
- **F&M EPROM board** (`super.bin`, `eprom_super.bin`, `f&m.eprom.board.1.x.bin`): the ROM header is not a box-card header (`9F 73 8F 73`, no `$00` byte, no id): not reached by `CARD`; entry points not examined.

## 5. The two inconsistencies of the existing data
1. "CARD Pm = CALL (@C040,m-1)" against "P0 = $C040, P1 = $C050": **both true**. `CARD Pm` = `$C040 + 16 m` for m = 0..11, and `CALL (@C040,n)` = `$C050 + 16 n` for n = 0..10, so `CARD Pm` = `CALL (@C040,m-1)` for m >= 1, and `CARD P0` = `CALL (@C040)`.
2. Interval of P: "0-10" is the interval of n for PSEL (11 codes); "1-11" are the m of the entries behind PSEL; the box accepts **0-11**. The unassigned ones in the parallel ROM: m = 7, 9, 11 (n = 6, 8, 10), which print `<NO-SUCH-COMMAND>`.
The expansion box manual's list (P: 0-6, 8, 10; T: 0-8) agrees with the ROM for T and, for P, matches the entries that exist in `printer.bin`: m = 7, 9, 11 are the DUMMY ones.

## 6. Open questions
1. What does `CALL (@C040)` with no n do (R8 is not loaded by the CALL statement)?
2. Where do `$C100`, `$C103`, `$C106` of the printer ROMs lead (the thermal ROM prints a list that names `$C106` printer off without line feed)?
3. The rs232 jump table `$C100-$C10C` and the missing memory programs.
4. `CARD Bx`, `Sx`, `Fx` of the Superboard (addresses).
5. `$C010` or `$C011` as the start of the 80-column board.
6. `CARD B` without a number (`$EAF0`): what it shows.

## Verification of the four open points (2026-12-05, evening)
1. **`CALL (@C040)` and `CARD P0` without n**: the CALL handler (`$2C00`) saves R8 (`$2C06-$2C09`) and loads R8/RA only for the two- and three-argument forms (`$2C28-$2C3F`); with one argument the select code is whatever R8 held, which the ROM alone does not fix. Result: indeterminate without running (INFERRED); the access rows say so.
2. **`rs232.bin` `$C109` / `$C10C`**: `$C4C0` is a memory dump (address, 8 bytes in hexadecimal, 8 characters with a dot for the non-printable ones, range from R8/RA) and `$C7A5` is a memory copy/compare with the inline prompts `S=`, ` D=`, ` Y/N?` and `ERR: `. The modify program (`$C10F`) is not in this ROM. `$C100`, `$C103`, `$C106` (to `$C216`, `$C1CA`, `$C20F`) remain unnamed.
3. **80-column `$C010` / `$C011`**: the title `80-COLUMN V1.x` ends at `$C00F`; `$C010` is `SEX R2` and the code goes on at `$C011`. The CALL handler already has X = R2, so `CALL (@C011)` (manual) and the box's call to `$C010` have the same effect (both ROM versions).
4. **Superboard**: `usb_super.bin` is the old `USB CARD V1.0` (id 33); the V1.2 of the manual is in `tools/emulators/external/Emma_02/data/Comx/Usb FW` (`sb.0000.bin` 16 KB BASIC, `sb.c000-0..7.bin` banks, `sb.e000.bin`, `sb.f800.bin`). The SB expansion ROM (`sb.e000.bin`) dispatches CARD at `$E817`: B `$EA69`, F `$EBD5`, P `$E9AA`, Q `$EB0A`, S `$EB57`, T `$E8FB`, any other letter error 90 (`$EC9D`). Bx puts the bank in the latch (no call to the card); Sx keeps the bank bits, selects the slot and calls `$C010` for an id of 5 or more (bank 0: `LBR $C915`, the USB handler).
