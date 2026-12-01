# GE-235 tools (`tools/gecos/`)

Disassembler for the object code of the Dartmouth BASIC compiler (GE-235), for the analysis planned in PROJECT.md
("GE-235 instruction set and handover for the compiler analysis", 2026-12-01).

| File | What it is |
|---|---|
| `dis235.py` | Disassembler. Input: DTSS-Win `*.TRU` (`octal address|octal word||`). |
| `ge235_table.py` | Instruction table **transcribed by hand** from appendix G of `data/sources/dartmouth/235 CPU Reference.pdf` (PDF pages 335-349, pages G-1..G-15). Replaces `GE235_instruction_set_OCR.csv` (OCR errors). `python dis235.py x.TRU --csv > GE235_instruction_set.csv` writes it as CSV (`;`). |

## Use

```
python dis235.py ../../data/sources/dartmouth/BASICCOMPILER.TRU > BASICCOMPILER.lst
python dis235.py FILE.TRU --from 20000 --to 20100          # octal range
python dis235.py FILE.TRU --data 3262-3361 --data 27521-30104   # known data: printed as DATA with the 3 x 6-bit text reading
python dis235.py FILE.TRU --stats                          # mnemonic counts, undecodable words, branches out of the file
```

## Word format (manual chapter V, pp. V-8..V-10; bit S = msb = 0)

`op` = bits S-4 (5 bits), `X` = bits 5-6 (index word 0-3), `Y` = bits 7-19 (13 bits).
Op 25 (octal) is the general group; bits 7-8 give the variant: `00` input/output (bits 9-13 controller or start
address, bits 14-19 specific operation), `01` data transfer, `10` shift (bit 9 = left, bits 15-19 = count, up to 31),
`11` test-and-branch (bit 9 = 1 branch on negation, bits 10-19 condition).

## Limits (read before trusting a listing)

* Code and data are not told apart: pass `--data A-B` for known data blocks (table s2, messages, constants).
  The column `|ccc|` is the text reading (3 x 6 bits in the low 18 bits, characters of `card_code` / table s2; 48 = blank
  is read from the compiler messages, not from the manual). Words such as `3777777` print as `WRF/WRD` (op 37): constants.
* Peripheral instructions (tape, sorter, disc, printer, DATANET-15) share their codes with core ones: the core
  meaning is printed and the others are listed after "also". Branch on controller state prints `BCS P=<controller>,<cond>`
  with all device mnemonics in the comment (the controller of each device is not stated in the part of the manual read).
* The AAU control words (`3100001` SET TRPMODE, ...) are printed as such with "(or FAD 1 ...)": the manual lists them
  by exact code and does not say how the hardware tells them from a floating-point operation on address 1, 2, 4, 5, 8.
* Y has 13 bits (0..17777 octal) but the file has addresses up to 30104. Branch targets are resolved in the 8K bank
  of the instruction when the word exists there, otherwise in bank 0. **Assumption**, not stated by the manual pages read.
* `BRU Y,X` with X != 0 is a jump through an index word (return from a subroutine entered by `SPB`): no target is shown.
* Op 34 is not in the table (printed `???`).
* Shift count bit positions are the manual's figure (bits 15-19); `K` is printed in decimal.
* Nothing here was run on the simulator: every row of the table is read from the manual scan (evidence MANUAL for the
  table, INFERRED for any meaning given to a listing).

## Emulator (2026-12-01): `emu235.py`, `numfmt.py`, `funcs235.py`

Minimal GE-235 + AAU emulator that runs single routines of the compiler object (BASICCOMPILER.TRU).
Sources: `235 CPU Reference.pdf` (VIII-4..67) and `235aau.pdf` (formats, FLD/FST/FAD/FSU/FMP/FDV, NOX, BAR tests).
Assumptions are listed in the header of `emu235.py` (A1-A6, all INFERRED): bank rules, SPB, BXL/BXH with K stored as
2's complement of the operand, truncation without rounding, AAU control words below address 16.
Validation on the object (observed on DTSS-Win): RND gives 75 then 20 (`INT(100*RND(1))+1`), `5.82077 E-9`, `1.71799 E 8`,
TAN(.785398) prints `1.`, `-44.9999997` prints `-45.`, EXP(1000) = 0 with no message, INT(-7.8) = -7, 4*ATN(1) = 3.14159,
`1/0` leaves the dividend (prints 1): FDV with divisor 0 sets divide check and leaves AX.
* `python numfmt.py`: the number-output routine (`yunf`) on test values.
* `python funcs235.py`: SQR, INT, ABS, EXP, LOG, SIN, COS, TAN, ATN (argument in AX, result in AX) and `power` (exponent in AX, base in QX).
Limits: no I/O, no interrupts, no decimal mode; AAU unnormalized mode untested; the trap mode is not emulated
(the trap routine BA-3 499-531 prints OVERFLOW/UNDERFLOW/DIVISION BY ZERO; without it AX keeps the dividend or is cleared).
