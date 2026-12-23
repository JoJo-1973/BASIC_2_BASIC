"""Writer of the Unicode mapping tables x-<set>.txt in data/sources/unicode/.

Format: the mapping tables of the Unicode Consortium (Public/MAPPINGS, e.g. VENDORS/MICSFT/PC/CP437.TXT, "Table format:
Format A") with the header fields of the draft "Unicode Character Mapping Formats" (L2/99-326): comment lines, then
`0xNN<TAB>0xXXXX<TAB># NAME`, in code order. No reverse list: the reverse direction is derived (lowest code first).
Project extension, written as comments so that any reader of the format ignores it: `# NONE 0xNN <reason>` for a code
that has no Unicode equivalent; a glyph with a private-use code point of ours (plane 15, pua-b2b.txt) has, right after
its NONE line, an ordinary mapping line to that code point.

The classification of each set (which code point has the shape of each glyph) lives in tools/unicode/classify_<machine>.py
and is checked by hand on the bitmaps. This module only writes the files, with the official names of UnicodeData.txt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unicode_tables as ut  # noqa: E402
import pua_registry  # noqa: E402

AUTHOR = "tools/unicode (Claude, BASIC 2 BASIC); mapped on the shape of the bitmaps"
TABLE_VERSION = "1.0"


def write_table(filename, set_name, forward, none, date="2026-12-23", extra=(), pua=None):
    """forward: {code: int code point}; none: {code: reason}; extra: more lines of the general notes;
    pua: {code: private-use code point of pua-b2b.txt} for codes in none (written as a mapping line after the NONE line)."""
    pua = pua or {}
    pua_names = pua_registry.names() if pua else {}
    if set(pua) - set(none):
        raise ValueError("a private-use code point goes only with a NONE glyph: %s" % sorted(set(pua) - set(none)))
    lines = ["# Name: " + set_name,
             "# Unicode version: " + ut.ucd_version(),
             "# Table version: " + TABLE_VERSION,
             "# Table format: Format A",
             "# Date: " + date,
             "#",
             "# Format: Three tab-separated columns",
             "#     Column #1 is the code of the glyph in the set (hex)",
             "#     Column #2 is the Unicode (in hex as 0xXXXX)",
             "#     Column #3 is the Unicode name (follows a comment sign, '#')",
             "# The entries are in code order. A line '# NONE 0xNN reason' is a code that no Unicode character fits;",
             "# when it is followed by a mapping line, that is a private-use code point of the project (U+F0000-U+FFFFD,",
             "# registry pua-b2b.txt; the name is ours, not Unicode's).",
             "#",
             "# General notes: " + AUTHOR]
    lines += ["#     " + x for x in extra]
    lines.append("#")
    for code in sorted(set(forward) | set(none)):
        if code in forward:
            cp = forward[code]
            lines.append("0x%02X\t0x%04X\t# %s" % (code, cp, ut.name(cp)))
        else:
            lines.append("# NONE 0x%02X %s" % (code, none[code]))
            if code in pua:
                lines.append("0x%02X\t0x%04X\t# %s" % (code, pua[code], pua_names[pua[code]]))
    path = os.path.join(ut.UCD_DIR, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return path
