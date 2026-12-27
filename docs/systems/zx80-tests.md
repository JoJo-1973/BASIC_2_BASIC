---
owner: chat "ZX80-ZX81"
scope: ZX80 Z80 tools and test status (emulator checks, planned checks on ZEsarUX); the main dossier is zx80.md
status: stable
last_review: 2026-12-20
cap: 15 KB
---

# ZX80: tools and tests

## Z80 tools

- Folder `tools/z80/` (modelled on the 6502 tools of the Apple I chat, in `tools/6502/`): `asm_z80.py` (assembler: assembles the whole ZX80 ROM listing to 4096 bytes with all 341 `Lxxxx` labels at their own address), `emu_z80.py` (generic Z80 core `Z80(pc, rom_ranges, io_in, io_out, stop_at)`: documented instruction set plus undocumented IX/IY halves; no cycle timing, no real R register, no video; it boots the ZX80 ROM to MAIN-EXEC with the right system variables), `zx80_keys.py` (keyboard model and test), `zx80_inkey.asm`, `README_Z80_tools.md`.
- The core is meant to test more sophisticated Z80 systems: machine specifics are plugged in from outside. Facts derived from it are INFERRED until checked on a real machine or a reference emulator.
- **ZX80: `USR` returns the value of HL** (not BC: ROM check; ZX81 and Spectrum use BC), and a routine must preserve IY.

## Test status

- Closed on 2026-11-30: the editor compared every example and observation of `tests/zx80/reference.json` with a reference emulator (checklist `tests/zx80/reference/CHECKLIST.md`): all the same. The five examples corrected on 29/11 (NEXT #2, POKE #1, USR #1, LIST #1, NEW #2) are `verified`; the memory-full report line (4/1) is confirmed. No ZX80 example is left unverified.
- The syntax-error observations (`10 A=1`, `PRINT 1:PRINT 2`, `STEP`) are the same on the reference emulator (it refuses the keystroke because of the K/L cursor mode).
- Test framework: `docs/rules/test-suites.md`.


## Evidence of the internal emulator

Everything run on `tools/z80/emu_z80.py` is INFERRED (rule D-0327..D-0331): the 77 verified examples, the 105 `key_code` rows, the quote token `$01`, the character codes tested and the ev marks of CHR$, RND and the string comparison. Keys are not injected: `zx80_keys.py` sets the bits of the keyboard matrix read by the ROM routine for the port (`IN $FE` half-rows), one key and plane at a time. TESTED needs an accepted emulator of the framework (ZEsarUX planned) or the machine.
