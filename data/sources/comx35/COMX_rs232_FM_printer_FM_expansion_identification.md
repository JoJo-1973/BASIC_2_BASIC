# COMX-35: identification of rs232.bin, f&m.printer.1.2.bin, f&m.expansion.3.1.bin and f&m.expansion.3.2.bin

Files in the Emma 02 folder (`data/Comx`, not copied into the project). Method: byte comparison with `printer.bin` and
`expansion.bin`, strings, ROM entry tables (16 bytes per entry: `LBR addr`, `$01`, name) and a short disassembly of one
region. Nothing was run. Evidence: INFERRED from the ROM images unless stated.

| File | Size | md5 | What it is |
|---|---|---|---|
| `rs232.bin` | 2,048 | 742d71f8acb8e5c2f0e394a9ddc0d009 | Serial (RS-232C) printer interface card, `SERIAL INTERFACE  V1.00` |
| `f&m.printer.1.2.bin` | 4,096 | 094626fa4b684973cc5616a8d87ba8d9 | F&M version of the parallel printer card: same code as `printer.bin` plus a selection menu and turbo tape routines |
| `f&m.expansion.3.1.bin` | 4,096 | 85da98a2924bfb0448babf77d06af635 | Expansion box EPROM of F&M, banner `F&M BASIC V3.10` |
| `f&m.expansion.3.2.bin` | 4,096 | e6bc01ff42b3f24db638f7546f48b28b | Same, banner `F&M BASIC V3.20` (15 bytes differ from 3.1) |

## rs232.bin (serial printer card)
- Card header as every printer card: `$C000` = `00 01 0B`, so the card number (`$C001`) is **1**, the same as the parallel
  card. Title `001 RS-232C SERIAL OUTPUT INTERFACE`.
- Same entry table as `printer.bin` (`PSEL` at `$C040`, `PMODE0`-`PMODE5` at `$C050-$C0A0`) with the same names; the slots
  that are `DUMMY` or `MDUMP` in the parallel card are `PSET` (`$C0B0`, address `$C54C`), `DUMMY` and `PTEST` (`$C0E0`).
  The table has no `MDUMP`: the memory dump, copy and modify programs are not in this ROM (they are in `printer.bin`).
- `PSET` asks the settings on the screen: baud rate (A 1200, B 600, C 300, D 110), data bits (8-5), parity (even, odd,
  none), suppress line feed (N/Y), stop bits (0-63), CR pause (0-255). Messages `<DEVICE NOT READY>`, `<NO SUCH COMMAND>`.
- **The last four bytes of the ROM, `$C7FC-$C7FF`, are `02 16 08 05`**: 2 stop bits, 600 baud (`$16`), 8 data bits,
  pause 5 (50 ms). They are exactly the defaults that the printer interface manual (version V2.00) gives for `$41B0-$41B3`.
  In `printer.bin` those four bytes are `$FF`, which is why the parallel ROM has no serial settings. So `rs232.bin` is the
  serial half that the manual describes. The version text is `V1.00` while the manual describes V2.00 (the manual's V2.00
  covers both interfaces; not checked if the code is the same).
- Layer: the printer layer (`COMX35_PRINTER_layer`) describes the manual's two interfaces; `rs232.bin` is the ROM of the
  serial one. Hardware module: same card number 1 as the parallel card, so one module or two modules with the same number
  is a modelling decision (the manual treats it as one card that detects the printer type).

## f&m.printer.1.2.bin (F&M parallel printer card with turbo tape)
- 4 KB (`$C000-$CFFF`); title `001 PARALLEL OUTPUT INTERFACE`, card number 1. The first 2 KB are `printer.bin` with these
  changes: the table has `TABELSEL` (`$C030` and `$C0B0`, address `$C987`), `CHARACTER` (`$C0D0`, `$C933`) and `RECALL`
  (`$C0F0`, `$CF8F`) in the slots that were `DUMMY`; the unused end of the first 2 KB is filled with `$C4` (NOP).
- `TABELSEL` shows a menu `CHOICE ?` with the letters A-K: A PR OFF, B PR ON, C PR ON TV ON, D NORMAL CHAR, E SMALL CHAR
  UNDER SHIFT, F CAPS UNDER SHIFT, G RECALL, H TURBO PSAVE, I TURBO PLOAD, J TURBO PSAVE+, K TURBO PLOAD+.
  (The Dutch name: *tabel selectie*.)
- Second 2 KB: an entry table at `$C800` with `PSAVE+` (`$CDDC`), `PLOAD+` (`$CE3B`), `DSAVE+` (`$CEAB`) and `DLOAD+`
  (`$CEFA`), then the tape code (`TAPE ERROR` messages). These are the turbo tape routines (the F&M manual calls the
  system TOS: `TOS PSAVE`, `TOS PLOAD`, `TOS DSAVE`, `TOS DLOAD`, `TOS NEW`).
- Link with F&M BASIC V2.00: its message `NO PRINTER CARD` and the printer and TOS words need this card (the manual says
  the printer and TURBO commands are new words). Which word calls which entry was not traced.
- The version text inside is `PARALLEL INTERFACE  V1.00` although the file is called 1.2.

## f&m.expansion.3.1.bin and 3.2.bin (expansion box EPROM of F&M)
- Same layout as `expansion.bin` (the image is the BASIC ROM `$1000-$17FF` followed by the box firmware `$E800-$EFFF`, see
  `COMX_expansion_box_analysis.md`). The banner of the BASIC ROM is changed from `BASIC V1.00` to **`F&M BASIC V3.10`**
  (and `V3.20`): so F&M BASIC V3 is the COMX BASIC with this EPROM, not a program loaded from tape like V2.00.
- 1,134 bytes differ from `expansion.bin`:
  - `$1011-$102C` banner; `$104A-$1051` the prompt `READY` becomes `OK`;
  - `$13C6-$13DB`, `$1400-$142A`, `$17F2-$17F4`: code and table changes in the BASIC ROM part (not traced);
  - the message `PREV FILE CLOSED` is gone;
  - in the box firmware the messages `NO DOS CARD`, `NO THERMAL PRINTER CARD`, `NO PRINTER CARD`, `NO RAM CARD` and
    `EMPTY SLOT` are gone, `SYNTAX ERROR` is shortened to `ERROR`, and the memory-compare messages `O.K.`, `MEMORY MATCH`,
    `MEMORY NOT MATCH` are gone: the box routines `$ECA0-$EFFF` (864 bytes) were rewritten.
  So V3 is a smaller, rewritten box firmware with terse messages. What it adds to the language is **not known**: the
  word table was not compared.
- 3.1 -> 3.2: the version digit (`$0024`) and 14 bytes in the routine at `$EF55-$EF97`. In 3.1 the routine computes
  `M($41C3) OR 1` into register RE.0 but does not store it; in 3.2 the instruction `STR RC` writes the value back, so bit 0
  of `$41C3` is now set. It looks like a bug fix (flag never set in 3.1). What `$41C3` means is not known.

## Open questions
1. Is the serial card a module of its own (same card number 1)? Is `rs232.bin` the V2.00 of the manual?
2. Which F&M BASIC V2.00 words call the entries of `f&m.printer.1.2.bin`?
3. What do the changed regions of `f&m.expansion.3.x` do in the language (word and handler tables)? Is V3 a dialect of its own?

## Answers to the open questions (2026-12-05, evening; INFERRED from the code, nothing run)
1. **Serial card, V1.00 or V2.00?** `rs232.bin` has everything the manual says of the serial card: the settings program `$C0B0` with the prompts `BAUD RATE`, `DATA BIT (8-5)`, `PARITY`, `SUPPRESS LF (N/Y)`, `STOP BIT (0-63)`, `CR PAUSE (0-255)`, and the defaults `02 16 08 05` at `$C7FC`. The text `SERIAL INTERFACE  V1.00` is the driver's own; the manual's `V2.00` cannot be tied to it. The prompt says `C)300`: the 200 baud of the manual is a misprint. It is the same card number (1) as the parallel ROM.
2. **F&M BASIC V2.00 words and the printer card.** The handler addresses of the word table are run-time addresses; in the image the code of the words from `MON` to `CDUMP` lies `$8D` higher. The handlers are small stubs: MON `CALL $C10F`, PTEST `$C0E0`, P-OFF `$C050` (thermal: `$C106`), P-ON `$C060`, PLIST `$C080` + LIST + `$C050`/`$C106`, CLIST (thermal) `$C0D0`, PT-ON `$C080`, PC-ON (thermal, card id 2) `$C0D0`, DUMP `$C0C0`, CDUMP `$C1D7` (thermal), CARD `$E817`. TEXT jumps into the colour code (video chip `OUT 3`, shadow `$41C0`). The entries TABELSEL, CHARACTER, `$C800-$C830` of `f&m.printer.1.2.bin` are not called by any of the 34 words (no `D4 C0xx`/`C8xx` in the image): they belong to the card's own menu and to the TOS words by another route (not traced).
3. **`$43F8` in F&M V3.** The box routines at `$E89A` and `$EA53` test it: when it is not zero the character goes through the ROM routines `$0010` (output) or `$000D` (input) and on to `$ECF3`, otherwise through the old path (`$ECD4` / `$EE63`). The Superboard manual calls these sites "F&M Screen editor adaptation" and keeps the flag at `$42A8` (screen editor active); so `$43F8` is the **screen editor flag of F&M V3** (INFERRED by the match of the sites).
4. **`$41C3` in F&M V3.2.** `$41C3` and `$41C4` are the 16-bit command that the routines at `$0C88` (BASIC) and `$EF55` (box) send to the video chip with `OUT 5` (RE is the pointer; reset puts `$88` in `$41C3`). The 3.1 routine ORs `$01` into the copy in RE.0 only; 3.2 also stores it back in `$41C3`, so bit 0 stays set after the call. Bit 0 is the MEM ACCESS MODE bit (data sheet `cdp1869.pdf`, page 5, OCR; INFERRED): the low-order byte of the OUT 5 command (MA0-MA7) is the screen format, and a high MA0 enables the character-memory access mode (used together with OUT 6 to read/write the character memory); MA3 selects 8 or 9 lines per character. `$41C3` is the low-order byte: the reset value `$88` has bit 3 set, which fits the 8-line NTSC format of `COMX_charsets.md`. So 3.1 sets the access mode only in the copy used during the call, while 3.2 leaves the chip in character-memory access mode after it (reading of the OCR to be checked on the page image for the polarity of MA3).
