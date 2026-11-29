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
