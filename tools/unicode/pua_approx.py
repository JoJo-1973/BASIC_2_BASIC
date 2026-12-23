"""Approximation table of the private-use code points: pua-b2b-approx.txt (decision of the user, 2026-12-23).

The exact tables (x-<set>.txt) give each distinct bitmap its own code point, which is what a font needs; a glyph whose shape
is no Unicode character has a private-use code point of ours (pua-b2b.txt). This table maps such a code point to the Unicode
character it looks like, for transcoding to plain text without our fonts. It is optional: the user chooses whether to apply it.
Only approximations the user has confirmed are listed. Format of the mapping tables of the Unicode Consortium (Format A):
`0xFXXXX<TAB>0xXXXX<TAB># <private-use name> ~ <official name>`.

Written by `python tools/unicode/pua_approx.py`; read by load().
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pua_registry  # noqa: E402
import unicode_tables as ut  # noqa: E402

FILENAME = "pua-b2b-approx.txt"

# private-use name -> code point of the character it looks like
APPROX = {"B2B LATIN CAPITAL LETTER C WITHOUT HOOKS": ord("C")}
for _n, _ch in enumerate("COMX", 1):
    APPROX["B2B COMX SMALL LOGO PIECE %d" % _n] = ord(_ch)
    APPROX["B2B COMX LARGE LOGO PIECE %d" % _n] = ord(_ch)


def load():
    """{private-use code point: code point}"""
    out = {}
    with open(os.path.join(ut.UCD_DIR, FILENAME), encoding="utf-8") as f:
        for line in f:
            if line.startswith("0x"):
                a, b = line.split("\t")[:2]
                out[int(a, 16)] = int(b, 16)
    return out


def write(date="2026-12-23"):
    by_name = {v: k for k, v in pua_registry.names().items()}
    lines = ["# Name: BASIC 2 BASIC approximations of the private-use code points",
             "# Unicode version: " + ut.ucd_version(),
             "# Table version: 1.0",
             "# Table format: Format A",
             "# Date: " + date,
             "#",
             "# Format: Three tab-separated columns",
             "#     Column #1 is a private-use code point of the project (pua-b2b.txt, hex as 0xFXXXX)",
             "#     Column #2 is the Unicode character it looks like (hex as 0xXXXX)",
             "#     Column #3 is our name, a tilde, the official name of the character",
             "#",
             "# General notes: optional and lossy. The exact tables x-<set>.txt are the reference; use this one only to turn",
             "#     a text into plain Unicode without the fonts of the project. Written by tools/unicode/pua_approx.py.",
             "#     Several private-use code points may give the same character (the logo pieces give C, O, M, X)."]
    for nm, cp in sorted(APPROX.items(), key=lambda kv: by_name[kv[0]]):
        lines.append("0x%04X\t0x%04X\t# %s ~ %s" % (by_name[nm], cp, nm, ut.name(cp)))
    path = os.path.join(ut.UCD_DIR, FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    print(write())
