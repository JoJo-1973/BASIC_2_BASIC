# Z80 tools (assembler + emulator) — reusable for any Z80 machine

Written during the ZX80 ROM analysis (28/11/2026), as the Z80 counterpart of the 6502 tools.
Pure Python 3, no dependencies. All facts obtained with them are **INFERRED** until checked on a real
machine or on a reference emulator (EightyOne, MAME, ...): the emulator is our own, has no cycle timing,
no real refresh register and no video, and the keyboard and I/O models are ours.

Files (project docs, all under `claude/tools/z80/`; save them in ONE folder, they import each other):
- `asm_z80.py`  mini assembler (documented set, TASM/zmac-like syntax). `assemble(path)` / `assemble_text(text)` ->
  `(mem{addr: byte}, symbols{NAME: value})`; `to_bytes(mem, start, end)`. Two passes, expressions with labels,
  `ORG/EQU/DEFB/DEFW/DEFS`. Verified: it assembles the whole Wearmouth ZX80 ROM listing
  (`data/sources/zx80/Sinclair-ZX80.asm`) to 4096 bytes in which **all 341 `Lxxxx` labels fall at their own address**
  (so every instruction has the right length). Limits: no macros, no local labels, no IXH/IXL operands.
- `emu_z80.py`  generic CPU. `Z80(pc, rom_ranges, io_in, io_out, stop_at)`; `load()`, `run(max_steps)` (returns
  `stop:XXXX` / `halt` / `timeout`), `step()`, `interrupt()`, `nmi()`. Documented instruction set (main, CB, ED, DD/FD
  with IX/IY and DDCB/FDCB), flags including bits 3 and 5 for the ALU, undocumented IXH/IXL halves. Machine specifics
  (ROM area, port I/O, video, keyboard) are plugged in from outside, never edited in the core.
  Checked so far: boots the ZX80 ROM from reset to MAIN-EXEC with the right system variables, classic flag cases
  (7F+1, DAA, RLCA, LDIR), and the routine below. **Not yet run against a full test suite (ZEXDOC)**: do that before
  trusting it with a sophisticated system.
- `zx80_keys.py`  example machine: ZX80 keyboard model (`io_in`) and the check of the INKEY routine against the ROM key table.
  Run: `python zx80_keys.py <path to Sinclair-ZX80.asm>`.
- `zx80_inkey.asm`  the 80-byte INKEY routine for the ZX80 (see the procedure `ZX80_INKEY` in the database).
- `zx80_tokenize.py` / `zx80_runner.py`  ZX80 machine layer for running BASIC on the **real ROM**: the tokenizer turns a line into
  ROM codes (`10 PRINT "HI";A+B` -> f4 01 2d 2e 01 d7 26 dd 27); the runner types it through the ROM editor (EDC-2), enters it
  (ED-ENTER) and reads the display file and ERR_NR from memory. KEYBOARD ($013F) is stubbed (it would execute the display file).
  Calibrated: `RANDOMISE 5 / RND(100)`, `RND(-10)` and `RANDOMISE -5 / RND(100)` match the sequences verified on a reference
  emulator. Not done: key presses (INPUT), 1K RAM, timing. Run `python zx80_runner.py <Sinclair-ZX80.asm> --demo`.
  Examples and test files are run by the common driver `tools/testsuite/suite.py` (see `tests/PROCEDURE.md`).
  The suite backend `tools/testsuite/backends/zx80.py` adds, on top of this layer (29/11/2026): answers to INPUT typed at
  EDC-2 (characters, not the key matrix) and a 1K machine (RAM mirrored over $4000-$7FFF, RAM-READ finds the top at $4400;
  `DIM A(255)` + `DIM B(255)` gives 4/20 there, 0/20 on the default 16K). INFERRED, not yet compared with a reference emulator.

## Recipe for a new Z80 machine
1. Assemble the disassembly (or load a ROM image) into `{addr: byte}`; check the labels of the listing against their addresses.
2. `Z80(pc=0, rom_ranges=[(lo, hi)], io_in=f(cpu, port16), io_out=f(cpu, port16, value), stop_at={pc_of_wait})`.
   The port is the full 16-bit address (`B` or `A` in the high byte): the ZX80 keyboard uses it to select half-rows.
3. Run to a known address (`stop_at`) and inspect memory and registers.
4. To call a machine code routine as BASIC `USR` would: put its address in `HL`, push a return address that is in `stop_at`,
   `pc = address`. (**ZX80: the result is read from HL; ZX81/Spectrum: from BC.**)

## Known limits / next steps
- No video: the ZX80 builds the picture with the CPU (HALT/interrupt through the display file at $8000+, the R register
  and the A6 line generating the interrupt). Running the interpreter with a screen needs an `R` register that counts
  and a display hook; not done yet.
- No cycle counting (`tstates` is a rough count): no timing-dependent code (tape, video) can be tested.
