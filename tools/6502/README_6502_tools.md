# 6502 tools (assembler + emulator) — reusable for any 6502 machine

Written during the Apple I BASIC analysis (27/11/2026). Pure Python 3, no dependencies.
All facts obtained with them are **INFERRED** until checked on a real machine or on a
reference emulator (POM1, MAME, VICE, ...): the emulator is our own and has no cycle timing,
no interrupts, no undocumented opcodes.

Files (on disk, in `tools/6502/` of the working folder; they import each other, keep them in ONE folder):
- `asm6502.py`  mini assembler (ca65 subset). `assemble(path) -> (mem{addr:byte}, symbols)`.
  Verified: it assembles `a1basic.s` to an image byte-identical to the 4096-byte BASIC ROM
  (this is how we proved that 03 Briel = 06 Pom1 = a1basic.s).
  Limits: no macros, `.proc`, `.segment`, `.word`, `.res`, local labels.
- `emu6502.py`  generic CPU. `CPU(pc, rom_ranges, io_read, io_write, stop_at)`; `load()`,
  `run(max_steps)` (returns `stop:XXXX` / `brk` / `timeout`), `step()`, `disasm(addr, n)`.
  NMOS decimal mode, JMP ($xxFF) page bug, RTI. Illegal opcodes raise `IllegalOpcode`.
  Machine specifics (keyboard, screen, ROM area) are plugged in from outside, never edited in the core.
- `apple1.py`   example machine: Apple I PIA keyboard/display + BASIC at $E000.
  `Apple1(rom).type("10 PRINT 2+3\nRUN\n")`, `.screen()`.

## Recipe for a new machine
1. Parse the disassembly or ROM dump into `{addr: byte}` (or a flat binary + load address).
2. Create `CPU(pc=..., rom_ranges=[(lo,hi)], io_read={addr: f(cpu)}, io_write={addr: f(cpu,v)}, stop_at={pc_of_keyboard_wait})`.
3. Feed input by appending to a queue read by the `io_read` hook; collect output in `io_write`.
4. Run until the keyboard-wait address (`stop_at`), as `apple1.py` does.
5. To get tokens: type `LIST` of a program that contains the token and compare the text (that is how
   the Apple I token table was rebuilt: emulate the interpreter's own LIST).

## Known traps found while using it
- BRK at $0000 means a handler table entry is 0 (unimplemented keyword): treat it as "crashes", not as an error.
- Feed the keyboard one line at a time: the BASIC discards pending keys after RUN.
- Real machines hang the display-ready flag differently ($D0F2 vs $D012 on the Apple I clones): set it in `io_read`.

## Apple I BASIC suite (added 2026-11-29)
- `apple1_images.py` builds `data/sources/apple1/images/apple1_{C,D,H,N}.bin` (4096 bytes at $E000) from the listings in `data/sources/apple1/`
  (derived files, third-party ROM content: kept local, not in the public repository; the test suite builds them in memory).
- The cases live in `tests/apple1/tests.json` and are run, exported as text to paste into POM1 and compared with a POM1
  transcript by `tools/testsuite/suite.py apple1 --tests / --export / --compare` (see `tests/PROCEDURE.md`).
- `glyph_mame_check.py` compares the Apple-1 glyphs of the database with the checksums of the MAME character ROM (`s2513.d2`) and with the POM1 `charmap.rom`.
- `replica1_firmware_check.py` reads the Replica 1 firmware in `data/sources/apple1/replica1_firmware/` (Briel, GPL v2; local, not in the repository): the video glyph tables
  and the PS/2 keyboard table. `python3 tools/6502/replica1_firmware_check.py [db]` summary and comparison with the database; `--keys` the PS/2 table (scan code, plain, SHIFT, CTRL);
  `--glyphs` the glyphs of $20-$7F as read; `--csv` code, character, the 8 row bytes of the firmware (hex) and the 7 rows as 5-bit values. It never writes the database.
