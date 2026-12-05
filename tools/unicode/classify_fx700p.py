"""Casio FX-700P: code point of each glyph of the character set (checked on the 5x7 bitmaps, 2026-12-04)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from x_tables import write_table  # noqa: E402
import pua_registry  # noqa: E402

# Equivalents already in data/fx700p.py (checked again on the bitmaps: all shapes agree)
CHARS = {
    0x00: ' ', 0x01: '+', 0x02: '-', 0x03: '*', 0x04: '/', 0x05: '↑', 0x06: '!', 0x07: '"', 0x08: '#',
    0x09: '$', 0x0A: '>', 0x0B: '≥', 0x0C: '=', 0x0D: '≤', 0x0E: '<', 0x0F: '≠', 0x10: '0', 0x11: '1',
    0x12: '2', 0x13: '3', 0x14: '4', 0x15: '5', 0x16: '6', 0x17: '7', 0x18: '8', 0x19: '9', 0x1A: '.',
    0x1B: 'π', 0x1C: ')', 0x1D: '(', 0x1F: 'ᴇ', 0x20: 'A', 0x21: 'B', 0x22: 'C', 0x23: 'D', 0x24: 'E',
    0x25: 'F', 0x26: 'G', 0x27: 'H', 0x28: 'I', 0x29: 'J', 0x2A: 'K', 0x2B: 'L', 0x2C: 'M', 0x2D: 'N',
    0x2E: 'O', 0x2F: 'P', 0x30: 'Q', 0x31: 'R', 0x32: 'S', 0x33: 'T', 0x34: 'U', 0x35: 'V', 0x36: 'W',
    0x37: 'X', 0x38: 'Y', 0x39: 'Z', 0x40: 'a', 0x41: 'b', 0x42: 'c', 0x43: 'd', 0x44: 'e', 0x45: 'f',
    0x46: 'g', 0x47: 'h', 0x48: 'i', 0x49: 'j', 0x4A: 'k', 0x4B: 'l', 0x4C: 'm', 0x4D: 'n', 0x4E: 'o',
    0x4F: 'p', 0x50: 'q', 0x51: 'r', 0x52: 's', 0x53: 't', 0x54: 'u', 0x55: 'v', 0x56: 'w', 0x57: 'x',
    0x58: 'y', 0x59: 'z', 0x5C: '?', 0x5D: ',', 0x5E: ';', 0x5F: ':', 0x60: '○', 0x61: 'Σ', 0x62: '°',
    0x63: '△', 0x64: '@', 0x65: '×', 0x66: '÷', 0x67: '♠', 0x68: '←', 0x69: '♥', 0x6A: '♦', 0x6B: '♣',
    0x6C: 'μ', 0x6D: 'Ω', 0x6E: '↓', 0x6F: '→', 0x70: '%', 0x71: '¥', 0x72: '□', 0x73: '[', 0x74: '&',
    0x75: '_', 0x76: "'", 0x77: '·', 0x78: ']', 0x79: '■',
}
forward = {c: ord(ch) for c, ch in CHARS.items()}

none = {0x1E: "Exponent sign for a negative exponent: a small capital E with a minus on the top right; it is one glyph and no code point (or single character) has this shape"}
for c in (0x3A, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F, 0x5A, 0x5B, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F):
    none[c] = "Code with no character: blank in the table"
none[0x7A] = "Code with no character: blank in the table (bas2fx70 maps the backslash here: not confirmed)"

# Private-use code points (pua-b2b.txt) for the glyphs that are NONE because their shape is not a Unicode character.
# Bitmap of 0x1E as in data/fx700p.py FX700P_GLYPHS (7 rows, 5 pixels in the top 5 bits), checked on fx700p_charset.png.
BITMAP_1E = "3800E080E080E0"
pua = {0x1E: pua_registry.assign(5, 7, [int(BITMAP_1E[i:i + 2], 16) for i in range(0, 14, 2)],
                                 "B2B SMALL CAPITAL E WITH MINUS AT TOP RIGHT",
                                 "FX-700P 0x1E, exponent sign of a negative exponent")}

if __name__ == "__main__":
    p = write_table("x-fx700p.txt", "Casio FX-700P", forward, none, pua=pua,
                    extra=["Set: 128 glyphs 5x7 (data/sources/fx700p/fx700p_charset.png, same codes in the three LCD sets of data/fx700p.py)"])
    print(p)
