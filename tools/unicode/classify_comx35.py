"""COMX-35: code point of each glyph of the five character sets (checked on the bitmaps of
data/sources/comx35/COMX_charset_*.csv, 2026-12-04).

Tables written: x-comx35-40col.txt (valid for the ROM V1.00 set and for its revisions V1.01-V1.03 and V1.04, which only
redraw '!', '#' and '&'), x-comx35-80col-v1.0.txt, x-comx35-80col-v1.1.txt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x_tables import write_table  # noqa: E402
import csv  # noqa: E402
import pua_registry  # noqa: E402
import unicode_tables as ut  # noqa: E402

# --------------------------------------------------------------------------- 40 columns (6x9, screen code 0-127)
f40, n40 = {}, {}
f40[0x00] = 0x00A0                       # blank, same shape as 0x20 (which carries U+0020)
f40[0x01] = 0x03A0                       # capital pi (7 rows, same height as the capital sigma of 0x02)
f40[0x02] = 0x03A3                       # capital sigma
n40[0x03] = "A capital C drawn without the end hooks of 0x43: a different drawing of the letter, so its own private-use code point (one drawing per code point, decision of the user 2026-12-23); the approximation table gives U+0043"
f40[0x04] = 0x25AF                       # white vertical rectangle (outline 6x9)
f40[0x05] = 0x25AE                       # black vertical rectangle (4x7)
f40[0x06] = 0x23BA                       # top row only = horizontal scan line-1 of nine (decision of the user, 2026-12-04: edges are scan lines, not eighths)
n40[0x07] = "Right column of the cell, full height (one of six columns): Unicode has no vertical scan-line character; U+2595 RIGHT ONE EIGHTH BLOCK is an eighth of the width, not a sixth"
f40[0x08] = 0x23BD                       # bottom row only = horizontal scan line-9 of nine
for c, ch in ((0x09, 'I'), (0x0A, 'J'), (0x0B, 'K'), (0x0D, 'M'), (0x12, 'R'), (0x13, 'S')):
    f40[c] = ord(ch)                     # same shape as the letter at 0x40+; second copy
n40[0x0C] = "Left column of the cell, full height (one of six columns): Unicode has no vertical scan-line character; U+258F LEFT ONE EIGHTH BLOCK is an eighth of the width, not a sixth"
f40[0x0E] = 0x2193
f40[0x0F] = 0x2192
n40[0x10] = "Left column (full height, one of six) and top row (one of nine) of the cell: no code point has this shape; U+1FB7D is the nearest, made of eighths, not of a sixth and a ninth"
n40[0x11] = "Right column (full height, one of six) and top row (one of nine) of the cell: no code point has this shape; U+1FB7E is the nearest, made of eighths, not of a sixth and a ninth"
n40[0x14] = "Left column (full height, one of six) and bottom row (one of nine) of the cell: no code point has this shape; U+1FB7C is the nearest, made of eighths, not of a sixth and a ninth"
n40[0x1A] = "Right column (full height, one of six) and bottom row (one of nine) of the cell: no code point has this shape; U+1FB7F is the nearest, made of eighths, not of a sixth and a ninth"
f40[0x15] = 0x25CF                       # black ellipse 6x9 (black circle)
f40[0x16] = 0x2503                       # centred vertical bar, 2 dots wide
f40[0x17] = 0x2501                       # centred horizontal bar, 3 rows high
f40[0x18] = 0x254B                       # cross of the two bars above
f40[0x19] = 0x2190
for c in range(0x1B, 0x20):
    n40[c] = "Blank glyph on a code with no character"
f40[0x20] = 0x0020
ASCII40 = {0x21: '!', 0x22: '"', 0x23: '#', 0x24: '$', 0x25: '%', 0x26: '&', 0x27: "'", 0x28: '(', 0x29: ')', 0x2A: '*',
           0x2B: '+', 0x2C: ',', 0x2D: '-', 0x2E: '.', 0x2F: '/', 0x3A: ':', 0x3B: ';', 0x3C: '<', 0x3D: '=', 0x3E: '>',
           0x3F: '?', 0x5B: '[', 0x5C: '\\', 0x5D: ']', 0x5F: '_'}
for c, ch in ASCII40.items():
    f40[c] = ord(ch)
for i in range(10):
    f40[0x30 + i] = ord('0') + i         # digits
    f40[0x60 + i] = ord('0') + i         # second set of digits
f40[0x6A] = ord('0')                     # eleventh glyph of the second set: zero again
for i in range(26):
    f40[0x41 + i] = ord('A') + i
n40[0x40] = "Solid block 6x8 (the bottom row of the 6x9 cell is empty): no code point has this shape; the nearest, U+2588 FULL BLOCK, is the whole cell"
f40[0x5E] = 0x2191
for c in (0x6B, 0x6C, 0x6D):
    f40[c] = 0x2588                      # full cell 6x9 (three colours in the original: the colour bits are not part of the shape)
n40[0x6E] = "Pictogram of a spaceship (like the ship of the video game Asteroids): no code point has this shape"
n40[0x6F] = "Part 1 of 3 (0x6F-0x71, side by side) of the pictogram of an airliner flying to the left: no code point has this shape (U+2708 AIRPLANE is a different, single picture)"
n40[0x71] = "Part 3 of 3 (0x6F-0x71, side by side) of the pictogram of an airliner flying to the left: no code point has this shape (U+2708 AIRPLANE is a different, single picture)"
n40[0x70] = "Part 2 of 3 (0x6F-0x71, side by side) of the pictogram of an airliner flying to the left: no code point has this shape (U+2708 AIRPLANE is a different, single picture)"
f40[0x72] = 0x266A                       # eighth note
n40[0x73] = "Pictogram of a stylised alien (like the invaders of Space Invaders): no code point has this shape (U+1F47E ALIEN MONSTER is a different emoji picture)"
for c, ch in ((0x74, 'C'), (0x75, 'O'), (0x76, 'M'), (0x77, 'X')):
    n40[c] = "Piece %d of 4 of the small COMX logo (0x74-0x77): the letter %s in four rows between two horizontal lines across the cell; no code point has this shape" % (c - 0x73, ch)
n40[0x78] = "Horizontal line across the cell at the sixth of nine rows (part of the COMX logo): no code point has this shape (the scan-line characters U+23BA-U+23BD are rows 1, 3, 7 and 9)"
for c, ch in ((0x79, 'C'), (0x7A, 'O'), (0x7B, 'M'), (0x7C, 'X')):
    n40[c] = "Piece %d of 4 of the large COMX logo (0x79-0x7C): the letter %s in eight rows, no lines; a logo piece and not a letter (decision of the user 2026-12-23), so its own private-use code point; the approximation table gives the letter" % (c - 0x78, ch)
f40[0x7D] = 0x23BB                       # horizontal scan line-3: a line across the whole cell at the third of nine rows (part of the COMX logo)
f40[0x7E] = 0x00A9
f40[0x7F] = 0x25C6

# Private-use code points (pua-b2b.txt) for the 40-column glyphs that are NONE because their shape is not a Unicode
# character. The bitmaps are read from the ROM image table (6x9: six pixels in the top 6 bits of each row byte);
# the other 40-column revisions (V1.01-V1.03, V1.04) have the same bitmaps in these codes (checked 2026-12-04).
# Pixels are the low 6 bits of each row byte (bit 5 = leftmost); bits 7-6 are colour bits and are not part of the shape.
# The registry stores them packed in the top bits (leftmost pixel = most significant bit).
_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "sources", "comx35", "COMX_charset_40col_V1.00.csv")
_PUA40_NAMES = {
    0x07: "B2B RIGHT ONE SIXTH BLOCK", 0x0C: "B2B LEFT ONE SIXTH BLOCK",
    0x10: "B2B LEFT ONE SIXTH AND UPPER ONE NINTH BLOCK", 0x11: "B2B RIGHT ONE SIXTH AND UPPER ONE NINTH BLOCK",
    0x14: "B2B LEFT ONE SIXTH AND LOWER ONE NINTH BLOCK", 0x1A: "B2B RIGHT ONE SIXTH AND LOWER ONE NINTH BLOCK",
    0x03: "B2B LATIN CAPITAL LETTER C WITHOUT HOOKS", 0x40: "B2B UPPER EIGHT NINTHS BLOCK", 0x6E: "B2B SPACESHIP", 0x6F: "B2B AIRLINER LEFT PART 1",
    0x70: "B2B AIRLINER LEFT PART 2", 0x71: "B2B AIRLINER LEFT PART 3", 0x73: "B2B ALIEN INVADER", 0x74: "B2B COMX SMALL LOGO PIECE 1",
    0x75: "B2B COMX SMALL LOGO PIECE 2", 0x76: "B2B COMX SMALL LOGO PIECE 3", 0x77: "B2B COMX SMALL LOGO PIECE 4", 0x78: "B2B HORIZONTAL SCAN LINE-6",
    0x79: "B2B COMX LARGE LOGO PIECE 1", 0x7A: "B2B COMX LARGE LOGO PIECE 2", 0x7B: "B2B COMX LARGE LOGO PIECE 3", 0x7C: "B2B COMX LARGE LOGO PIECE 4",
}


def _pua40():
    with open(_SRC, encoding="utf-8", newline="") as f:
        rows = {int(r[0], 16): [int(x, 16) for x in r[1:]] for r in list(csv.reader(f))[1:]}
    return {c: pua_registry.assign(6, 9, [(b & 0x3F) << 2 for b in rows[c]], nm, "COMX-35 40-column 0x%02X" % c)
            for c, nm in sorted(_PUA40_NAMES.items())}


p40 = _pua40()
assert set(p40) <= set(n40)

# --------------------------------------------------------------------------- 80 columns (5x8 in an 8-bit cell, 256 codes)
_SRC80 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "sources", "comx35", "COMX_charset_80col_v%s.csv")


def _rows80(v10):
    with open(_SRC80 % ("1.0" if v10 else "1.1"), encoding="utf-8", newline="") as f:
        return {int(r[0], 16): bytes(int(x, 16) for x in r[1:]) for r in list(csv.reader(f))[1:]}


def table80(v10):
    """Forward table, NONE notes and private-use code points of one 80-column set. The pixels are the 8 bits of each row
    byte (leftmost = most significant bit), as in the registry."""
    f, n, p = {}, {}, {}
    rows = _rows80(v10)
    for c in range(0x00, 0x20):
        n[c] = "Blank glyph on a control code"
    f[0x20] = 0x20
    for c in range(0x21, 0x7F):
        f[c] = c
    n[0x7F] = "Blank glyph on a control code"
    if v10:
        f[0x5E] = 0x2191                 # an up arrow in v1.0, a caret in v1.1
    # 0x80-0xFF: video-inverse copy of 0x00-0x7F. The inverse of a blank glyph is a full cell (U+2588); any other inverse
    # has no character of its own: private-use code point `B2B INVERSE <official name of the original>`. The code point
    # stands for the meaning (decision of the user 2026-12-23): every set draws it its own way, and a ROM v1.0 glyph with
    # stray pixels has the code point of the exact inverse.
    for c in range(0x80, 0x100):
        base = c - 0x80
        full = bytes([0xFF] * 8)
        if rows[c] == full:
            f[c] = 0x2588
            continue
        assert base in f and base != 0x20, "inverse 0x%02X of a code with no character" % c
        exact = rows[c] == bytes(b ^ 0xFF for b in rows[base])
        p[c] = pua_registry.assign(8, 8, list(rows[c]), "B2B INVERSE " + ut.name(f[base]),
                                   "COMX-35 80-column %s 0x%02X" % ("v1.0" if v10 else "v1.1", c))
        n[c] = ("Video-inverse copy of 0x%02X (the exact complement of its bitmap): no character has this shape; the approximation table gives U+%04X" % (base, f[base])
                if exact else
                "Video-inverse copy of 0x%02X drawn with stray pixels (not the exact complement of %s, a ROM v1.0 error corrected in v1.1): the private-use code point stands for the meaning, so it is the one of the exact inverse; the approximation table gives U+%04X" % (base, ut.name(f[base]), f[base]))
    return f, n, p


f80a, n80a, p80a = table80(True)
f80b, n80b, p80b = table80(False)

if __name__ == "__main__":
    for fn, name, f, n, extra, pua in (
        ("x-comx35-40col.txt", "COMX-35 40-column character set (ROM V1.00; the revisions V1.01-V1.03 and V1.04 redraw only 0x21, 0x23, 0x26)", f40, n40,
         ["Code = screen code 0-127 (colour bits ignored). Several codes share a shape: 0x00 and 0x20 blank; 0x09 0x0A 0x0B 0x0D 0x12 0x13 repeat I J K M R S;",
          "0x60-0x6A are a second set of digits; 0x74-0x77 and 0x79-0x7C are the small and the large COMX logo (pieces, not letters)."], p40),
        ("x-comx35-80col-v1.0.txt", "COMX-35 80-column board character set, ROM v1.0", f80a, n80a,
         ["Codes 0x80-0xFF are the video-inverse copy of 0x00-0x7F (complement of the bitmap): the inverse of a blank glyph is U+2588 FULL BLOCK,",
          "every other inverse has the private-use code point `B2B INVERSE <name>` (shared with the other sets). 0x5E is an up arrow in v1.0 (a caret in v1.1)."], p80a),
        ("x-comx35-80col-v1.1.txt", "COMX-35 80-column board character set, ROM v1.1", f80b, n80b,
         ["Codes 0x80-0xFF are the video-inverse copy of 0x00-0x7F (complement of the bitmap): the inverse of a blank glyph is U+2588 FULL BLOCK,",
          "every other inverse has the private-use code point `B2B INVERSE <name>` (shared with the other sets: it stands for the meaning, not the drawing)."], p80b),
    ):
        print(write_table(fn, name, f, n, extra=extra, pua=pua))
