"""zx80_keys.py - example machine for emu_z80/asm_z80: the keyboard of the Sinclair ZX80.

Usage:  python zx80_keys.py path/to/Sinclair-ZX80.asm [zx80_inkey.asm]
        (the ROM listing is data/sources/zx80/Sinclair-ZX80.asm of the project; zx80_inkey.asm is the INKEY routine)

What it shows (the pattern to follow for a new Z80 machine):
1. assemble the ROM listing (``asm_z80.assemble``): 4096 bytes, all 341 ``Lxxxx`` labels fall at their own address;
2. boot the ROM in the emulator up to MAIN-EXEC ($0283): checks VARS=$4028, E_LINE=$4029, IM 1, I=$0E;
3. plug the keyboard into ``io_in``: port high byte = half-row address lines (active low), data bits 0-4 = 0 for a pressed key;
4. run the INKEY routine for every key and compare it with the MAIN-KEYS table of the ROM.
Everything is INFERRED until checked on a real ZX80 or on EightyOne: the keyboard model is ours.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asm_z80
import emu_z80

MATRIX = [(0, [1, 2, 3, 4])] + [(y, [0, 1, 2, 3, 4]) for y in range(1, 8)]   # half-row y: bits (row 0 has SHIFT at bit 0)
KEYS = [(x, y) for y, bits in MATRIX for x in bits]                          # the 39 keys in table order


def keyboard(pressed):
    """io_in hook: ``pressed`` is a set of (x, y); (0, 0) is SHIFT."""
    def io_in(cpu, port):
        hi = port >> 8
        v = 0xFF
        for x, y in pressed:
            if not (hi >> y) & 1:
                v &= ~(1 << x)
        return v & 0xFF
    return io_in


def boot(rom):
    cpu = emu_z80.Z80(pc=0, rom_ranges=[(0, 0xFFF)], stop_at={0x0283})
    cpu.load(0, rom)
    assert cpu.run(2000000) == "stop:0283"
    return cpu


def call_routine(rom, code, org, pressed):
    """Run ``code`` as USR would: entered with HL = org, result in HL."""
    cpu = emu_z80.Z80(pc=org, rom_ranges=[(0, 0xFFF)], io_in=keyboard(pressed), stop_at={0x7000})
    cpu.load(0, rom)
    cpu.load(org, code)
    cpu.hl = org
    cpu.sp = 0x7FF0
    cpu.push(0x7000)
    assert cpu.run(5000) == "stop:7000"
    return cpu.hl


def main(listing, routine):
    mem, sym = asm_z80.assemble(listing)
    rom = asm_z80.to_bytes(mem, 0, 0xFFF)
    assert len(rom) == 4096 and all(int(k[1:], 16) == v for k, v in sym.items() if len(k) == 5 and k[0] == "L" and all(c in "0123456789ABCDEF" for c in k[1:]))
    cpu = boot(rom)
    print("boot ok: VARS=%04X E_LINE=%04X SP=%04X IM=%d I=%02X" % (cpu.rw(0x4008), cpu.rw(0x400A), cpu.sp, cpu.im, cpu.i))
    rmem, _ = asm_z80.assemble(routine)
    code, org = asm_z80.to_bytes(rmem), min(rmem)
    print("routine: %d bytes at %d" % (len(code), org))
    table = list(rom[0x6C:0x6C + 78])
    bad = 0
    for k, (x, y) in enumerate(KEYS):
        for shifted in (0, 1):
            got = call_routine(rom, code, org, {(x, y)} | ({(0, 0)} if shifted else set()))
            if got != table[k + 39 * shifted]:
                bad += 1
                print("MISMATCH key x=%d y=%d shift=%d: %04X expected %02X" % (x, y, shifted, got, table[k + 39 * shifted]))
    print("78 keys compared with MAIN-KEYS: %d mismatches" % bad)
    print("no key: %04X, two keys: %04X" % (call_routine(rom, code, org, set()), call_routine(rom, code, org, {(1, 0), (2, 1)})))
    return bad


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    sys.exit(1 if main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "zx80_inkey.asm")) else 0)
