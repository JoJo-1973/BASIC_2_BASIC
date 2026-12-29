"""Reads the Replica 1 firmware sources of data/sources/apple1/replica1_firmware/ (Briel Computers, GPL v2) and compares what they contain.

  video:     data/sources/apple1/replica1_firmware/r1_video_rev_c.asm  (ATmega8): the glyph tables line1data..line8data, 256 bytes each
  keyboard:  r1_keyboard_encoder_rev_c.asm (ATmega8515): the table `chardata` PS/2 scan code -> ASCII, and the routine that uses it

    python3 tools/6502/replica1_firmware_check.py [basic2basic.db]        summary and comparisons
    python3 tools/6502/replica1_firmware_check.py --keys                  the PS/2 table (scan code, plain, with Shift, with Ctrl)
    python3 tools/6502/replica1_firmware_check.py --glyphs                the glyphs of $20-$7F as read in the firmware
    python3 tools/6502/replica1_firmware_check.py --csv                   code, character, the 8 row bytes as in the firmware (hex), the 7 rows as 5-bit values left to right
"""
import os
import re
import sqlite3
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FW = os.path.join(ROOT, "data", "sources", "apple1", "replica1_firmware")
POM1 = os.path.join(ROOT, "tools", "emulators", "external", "POM1", "roms", "charmap.rom")


def db_bytes(path, label_re):
    """Bytes of the .db directives that follow the labels matched by label_re, per label."""
    tabs, cur = {}, None
    for line in open(path, encoding="latin-1"):
        m = re.match(r"^(\w+):", line)
        if m:
            cur = m.group(1) if re.match(label_re, m.group(1)) else None
            if cur:
                tabs[cur] = []
            continue
        if cur and re.match(r"\s*\.db", line, re.I):
            tabs[cur] += [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]+)", line.split(";")[0])]
    return tabs


def video_glyphs():
    t = db_bytes(os.path.join(FW, "r1_video_rev_c.asm"), r"line\ddata")
    return {c: bytes(t[f"line{r}data"][c] for r in range(1, 9)) for c in range(256)}


def keyboard_table():
    return db_bytes(os.path.join(FW, "r1_keyboard_encoder_rev_c.asm"), r"chardata")["chardata"]


def ps2_ascii(table, sc, shift):
    """ASCII the firmware sends for a scan code (before Ctrl and extended-key handling). The routine of the file: address Z = byte 0x200 + KEYOUT
    (+1 when no Shift: the carry is set by CPI SHIFT,1; -1 again when KEYOUT < 0x7C); with Shift KEYOUT += 0x80 and the carry is clear."""
    if shift:
        a = sc + 0x80
    else:
        a = sc + 1 - (1 if sc < 0x7C else 0)
    return table[a] if a < len(table) else None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    g = video_glyphs()
    t = keyboard_table()
    if "--glyphs" in sys.argv:
        for c in range(0x20, 0x80):
            if any(g[c]):
                print(hex(c), repr(chr(c)))
                print("\n".join("   " + f"{b:06b}"[::-1][1:].replace("0", ".").replace("1", "#") for b in g[c]))
        return
    if "--csv" in sys.argv:
        rev5 = lambda x: int(f"{x & 31:05b}"[::-1], 2)
        print("code,char,firmware_rows_hex,rows_5bit_left_to_right_hex")
        for c in range(0x20, 0x80):
            ch = chr(c) if chr(c) != "," else "comma"
            print(f"{c:02X},{ch},{g[c].hex()},{bytes(rev5(b >> 1) for b in g[c][:7]).hex()}")
        return
    if "--keys" in sys.argv:
        for sc in range(0x80):
            p, s = ps2_ascii(t, sc, 0), ps2_ascii(t, sc, 1)
            if p or s:
                print(f"{sc:02X}  plain {p:02X} {chr(p) if 32 <= p < 127 else '.'}   shift {s:02X} {chr(s) if 32 <= s < 127 else '.'}")
        return
    nz = [c for c in range(256) if any(g[c])]
    print(f"video: 8 tables of {len(g[0]) and 256} bytes; {len(nz)} codes with a bitmap; $20-$5F: {sum(1 for c in range(0x20, 0x60) if any(g[c]))}; "
          f"$80-$FF: {sum(1 for c in range(0x80, 0x100) if g[c] == bytes([255]) * 8)} full blocks; bit 0 used: {any(b & 1 for v in g.values() for b in v)}")
    print(f"keyboard: table of {len(t)} bytes, {sum(1 for b in t if b)} not zero")
    if os.path.exists(POM1):
        pom = open(POM1, "rb").read()
        same = [c for c in range(0x20, 0x80) if pom[c * 8:c * 8 + 8] == g[c]]
        diff = [c for c in range(0x20, 0x80) if c not in same]
        print(f"POM1 charmap.rom = firmware glyphs (same bytes): {len(same)} of 96 codes equal ($20-$7F); differ: {' '.join(hex(c) for c in diff)}")
    db = args[0] if args else os.path.join(ROOT, "basic2basic.db")
    if os.path.exists(db):
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        ds = {c: bytes.fromhex(b) for c, b in con.execute(
            "SELECT g.code, g.bitmap FROM glyph g JOIN charset s ON s.id = g.charset_id WHERE s.code = 'APPLE1_DISPLAY' AND g.code BETWEEN 32 AND 95")}
        # the firmware has 7 rows (0-6) and a blank row 7; the table of the database has a blank row 0 and rows 1-7
        rev5 = lambda x: int(f"{x & 31:05b}"[::-1], 2)
        # video firmware: bit 0 of a byte is the first pixel out of the shift register (the left margin), the five pixels are bits 1-5, left to right
        eq = [c for c in range(32, 96) if bytes(rev5(b >> 1) for b in g[c][:7]) == bytes((b >> 2) & 0x1F for b in ds[c][1:])]
        print(f"database glyphs (datasheet 2513) = firmware glyphs: {len(eq)} of 64 equal; differ: {' '.join(chr(c) for c in range(32, 96) if c not in eq)}")


main()
