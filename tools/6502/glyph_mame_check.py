"""Compares the Apple-1 glyph table of the database with the character ROM of the MAME driver `apple1` and with the POM1 charmap.

MAME (src/mame/apple/apple1.cpp, gfx1): s2513.d2, CRC32 a7e567fc, SHA1 b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee. The two values are read from
the symbol records of mame.exe (tools/emulators/external/MAME, version 0.289 line); the dump itself is not in the project folder.
The image rebuilt here: 64 characters in screen-code order ($40-$5F, then $20-$3F), 8 rows each, 5 bits per row (bit 4 = left column).

    python3 tools/6502/glyph_mame_check.py [basic2basic.db]
"""
import hashlib
import os
import sqlite3
import sys
import zlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "basic2basic.db")
POM1 = os.path.join(ROOT, "tools", "emulators", "external", "POM1", "roms", "charmap.rom")
MAME_CRC, MAME_SHA1 = 0xA7E567FC, "b18aae0a2d4f92f5a7e22640719bbc4652f3f4ee"

con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
glyphs = {c: bytes.fromhex(b) for c, b in con.execute(
    "SELECT g.code, g.bitmap FROM glyph g JOIN charset s ON s.id = g.charset_id "
    "WHERE s.code = 'APPLE1_DISPLAY' AND g.code BETWEEN 32 AND 95")}
image = b"".join(bytes((b >> 2) & 0x1F for b in glyphs[c]) for c in list(range(64, 96)) + list(range(32, 64)))
print(f"image from the database: {len(image)} bytes, CRC32 {zlib.crc32(image):08x}, SHA1 {hashlib.sha1(image).hexdigest()}")
print("MAME s2513.d2 equal:", zlib.crc32(image) == MAME_CRC and hashlib.sha1(image).hexdigest() == MAME_SHA1)

if os.path.exists(POM1):
    pom = open(POM1, "rb").read()
    mirror = lambda x: int(f"{x & 127:07b}"[::-1], 2) << 1       # POM1: 7 bits per row, mirrored, rows 0-6 = rows 1-7 of the table
    diff = [chr(c) for c in range(32, 96) if bytes(mirror(x) for x in pom[c * 8:c * 8 + 7]) != glyphs[c][1:]]
    print(f"POM1 charmap.rom: {64 - len(diff)} of 64 glyphs equal; differ: {' '.join(diff)}")
