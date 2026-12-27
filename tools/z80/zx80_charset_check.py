"""Compares the character table of the ZX80 ROM dump (tools/emulators/external/EightyOne/ROMs/zx80.rom, 4096 bytes, table at
$0E00) and of the ROM listing (data/sources/zx80/Sinclair-ZX80.asm, label char-set at $0E00,
64 glyphs of 8 bytes, bit 7 = leftmost pixel) with the bitmaps of data/zx80.py (codes 0-63; the inverses are their
complements). Usage: python tools/z80/zx80_charset_check.py"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "data"))
import zx80


def rom_table():
    in_table, data = False, []
    for line in open(os.path.join(ROOT, "data", "sources", "zx80", "Sinclair-ZX80.asm"), encoding="utf-8", errors="replace"):
        if line.startswith("L0E00:"):
            in_table = True
        if in_table:
            m = re.search(r"DEFB\s+%([01]{8})", line)
            if m:
                data.append(int(m.group(1), 2))
            elif re.search(r"\bDEFB\b", line):
                m = re.search(r"DEFB\s+\$([0-9A-Fa-f]{2})", line)
                if m:
                    data.append(int(m.group(1), 16))
            if len(data) >= 512:
                break
    return data


DUMP = os.path.join(ROOT, "tools", "emulators", "external", "EightyOne", "ROMs", "zx80.rom")


def main():
    rom = rom_table()
    print("bytes read from the listing:", len(rom))
    if os.path.exists(DUMP):
        import hashlib
        raw = open(DUMP, "rb").read()
        print("dump %s: %d bytes, md5 %s" % (os.path.basename(DUMP), len(raw), hashlib.md5(raw).hexdigest()))
        print("table of the dump equals the table of the listing:", list(raw[0x0E00:0x0E00 + 512]) == rom)
        rom = list(raw[0x0E00:0x0E00 + 512])
    bad = 0
    for i in range(64):
        want = bytes(rom[i * 8:(i + 1) * 8]).hex().upper()
        have = zx80.ZX80_GLYPHS[i]
        inv_ok = zx80.ZX80_GLYPHS[64 + i] == bytes(b ^ 0xFF for b in rom[i * 8:(i + 1) * 8]).hex().upper()
        if want != have or not inv_ok:
            bad += 1
            print("differs: code %d rom %s stored %s inverse_ok=%s" % (i, want, have, inv_ok))
    print("glyphs checked: 64 (and their inverses); differences: %d" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
