"""Compare the stored COMX-35 glyph bitmaps (data/sources/comx35/COMX_charset_*.csv) with the glyph tables of the ROM dumps.
Usage: python tools/1802/charset_check.py     (prints md5, offset found, matching glyphs for every charset)"""
import csv, hashlib, os
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, "..", "..")
C = os.path.join(R, "tools/emulators/external/Emma_02/data/Comx")
S = os.path.join(R, "data/sources/comx35")
def load(name):
    rows = list(csv.reader(open(os.path.join(S, name))))[1:]
    return {int(r[0], 16): bytes(int(x, 16) for x in r[1:]) for r in rows}
CHECK = [("COMX_charset_40col_V1.00.csv", "comx35.bin", 9),
         ("COMX_charset_40col_V1.01-V1.03.csv", "comx35.1.1.bin", 9), ("COMX_charset_40col_V1.01-V1.03.csv", "comx35.1.2.bin", 9),
         ("COMX_charset_40col_V1.01-V1.03.csv", "comx35.1.3.bin", 9),
         ("COMX_charset_40col_V1.04.csv", "comx.1.04_hsdc.1.00_pal.bin", 9), ("COMX_charset_40col_V1.04.csv", "comx.1.04_hsdc.1.00_ntsc.bin", 9),
         ("COMX_charset_40col_V1.04.csv", "comix.1.04_hsdc.1.00_pal.bin", 9), ("COMX_charset_40col_V1.04.csv", "comix.1.04_hsdc.1.00_ntsc.bin", 9),
         ("COMX_charset_80col_v1.0.csv", "80column.1.0.bin", 8), ("COMX_charset_80col_v1.1.csv", "80column.1.1.bin", 8)]
for csvn, rom, n in CHECK:
    g = load(csvn)
    d = open(os.path.join(C, rom), "rb").read()
    first = g[min(g)]
    # find the offset of the first glyphs
    key = b"".join(g[k] for k in sorted(g)[:3])
    off = d.find(key)
    res = "table not found"
    if off >= 0:
        bad = [k for k in sorted(g) if d[off + (k - min(g)) * n: off + (k - min(g)) * n + n] != g[k]]
        res = "offset $%04X, %d glyphs, %d differ%s" % (off, len(g), len(bad), (": " + " ".join("%02X" % k for k in bad)) if bad else "")
    print("%-38s %-32s md5 %s  %s" % (csvn, rom, hashlib.md5(d).hexdigest(), res))
