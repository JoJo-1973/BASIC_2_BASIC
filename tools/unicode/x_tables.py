"""Writer of the Unicode mapping tables x-<set>.txt in data/sources/unicode/ (format of Rebecca Bettencourt).

The classification of each set (which code point has the shape of each glyph) lives in tools/unicode/classify_<machine>.py
and is checked by hand on the bitmaps. This module only writes the files, with the official names of UnicodeData.txt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unicode_tables as ut  # noqa: E402
import pua_registry  # noqa: E402

AUTH = "Claude (BASIC 2 BASIC), following the method and format of Rebecca Bettencourt; mapped on the shape of the bitmaps"


def write_table(filename, set_name, forward, none, date="2026-12-04", extra=(), pua=None):
    """forward: {code: int code point}; none: {code: reason}; extra: more header comment lines;
    pua: {code: private-use code point of pua-b2b.txt} for codes in none (written as a `# PUA` line after the NONE line)."""
    pua = pua or {}
    pua_names = pua_registry.names() if pua else {}
    if set(pua) - set(none):
        raise ValueError("a private-use code point goes only with a NONE glyph: %s" % sorted(set(pua) - set(none)))
    lines = ["# Name: " + set_name, "# Date: " + date, "# Auth: " + AUTH,
             "# Unicode: version %s (data/sources/unicode)" % ut.ucd_version()]
    lines += ["# " + x for x in extra]
    lines.append("")
    for code in sorted(set(forward) | set(none)):
        if code in forward:
            cp = forward[code]
            lines.append("0x%02X\tU+%04X\t# %s" % (code, cp, ut.name(cp)))
        else:
            lines.append("# NONE 0x%02X %s" % (code, none[code]))
            if code in pua:
                lines.append("# PUA 0x%02X U+%05X %s" % (code, pua[code], pua_names[pua[code]]))
    lines.append("")
    seen = {}
    for code in sorted(forward):
        seen.setdefault(forward[code], code)
    for cp in sorted(seen):
        lines.append("U+%04X\t0x%02X\t# %s" % (cp, seen[cp], ut.name(cp)))
    path = os.path.join(ut.UCD_DIR, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return path
