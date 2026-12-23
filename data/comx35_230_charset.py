"""BASIC 2 BASIC - COMX-35: the dialects of the ROM character sets (table charset_dialect), 2026-12-23.

Generates data/comx35_230_charset.sql:   python data/comx35_230_charset.py
Loaded last (name order): the dialects of the box, the F&M BASIC and the Superboard are written by other generators.
The sets of the 80-column board have no row (they belong to the board, any dialect). Nothing here is verified.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from comx35 import CHARSET_DIALECTS


def generate():
    out = ["BEGIN;"]
    for cs, dialects in sorted(CHARSET_DIALECTS.items()):
        for d in dialects:
            out.append("INSERT INTO charset_dialect (charset_id, dialect_id) VALUES (%d, %d);" % (cs, d))
    out.append("COMMIT;")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    path = os.path.join(HERE, "comx35_230_charset.sql")
    text = generate()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    print("written", path)
