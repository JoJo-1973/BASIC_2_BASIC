"""Sinclair ZX80: exact table x-zx80-b2b.txt (decision of the user, 2026-12-23).

The table of Rebecca Bettencourt (x-zx80.txt, local, never edited) maps the 64 video-inverse codes 0x80-0xBF to the same
characters as the normal ones (inverse A -> U+0041): an approximation. The exact table has one bitmap per code point: an
inverse glyph whose complement is a character that exists takes it (the 11 codes below, which her table gives the same
way), every other inverse glyph (53) has a private-use code point `B2B INVERSE <official name of the original>` (it stands for the meaning, shared with the other sets)
(registry pua-b2b.txt). Codes 0x00-0x3F are taken from her table (checked on the bitmaps of data/zx80.py, ZX80_GLYPHS).
The bitmaps are read from data/zx80.py (ZX80_GLYPHS: codes 0-63, then codes 128-191), without importing it.
"""
import ast
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x_tables import write_table  # noqa: E402
import pua_registry  # noqa: E402
import unicode_tables as ut  # noqa: E402

_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "zx80.py")
# inverse codes whose complement is a Unicode character (the inverse of a blank is a full block, ...)
EXACT_INVERSE = {0x80, 0x82, 0x83, 0x84, 0x85, 0x86, 0x87, 0x88, 0x89, 0x8A, 0x8B}


def glyph_bitmaps():
    with open(_SRC, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "ZX80_GLYPHS":
            hexes = ast.literal_eval(node.value)
            assert len(hexes) == 128
            return {c: hexes[i] for i, c in enumerate(list(range(64)) + list(range(128, 192)))}
    raise ValueError("ZX80_GLYPHS not found in data/zx80.py")


def build():
    hers = ut.load_table("x-zx80.txt")
    bits = glyph_bitmaps()
    forward, none, pua = {}, {}, {}
    for code in sorted(bits):
        cp = hers[code]["cps"][0]
        if code < 0x40 or code in EXACT_INVERSE:
            forward[code] = cp
            continue
        base = code - 0x80
        base_cp = hers[base]["cps"][0]
        assert bits[code] == "".join("%02X" % (b ^ 0xFF) for b in bytes.fromhex(bits[base])), "0x%02X is not the complement of 0x%02X" % (code, base)
        none[code] = "Video-inverse copy of 0x%02X (the exact complement of its bitmap): no character has this shape; the approximation table gives %s" % (base, "U+%04X" % base_cp)
        pua[code] = pua_registry.assign(8, 8, [int(bits[code][i:i + 2], 16) for i in range(0, 16, 2)],
                                        "B2B INVERSE " + ut.name(base_cp), "ZX80 0x%02X" % code)
    return forward, none, pua


if __name__ == "__main__":
    f, n, p = build()
    print(write_table("x-zx80-b2b.txt", "Sinclair ZX80 character set (64 characters and their video-inverse copies)", f, n, pua=p,
                      extra=["Exact table: one bitmap per code point. x-zx80.txt (Rebecca Bettencourt) maps an inverse code to the character of the normal one;",
                             "here an inverse glyph is a character only when its complement is one (11 codes), otherwise it has a private-use code point."]))
