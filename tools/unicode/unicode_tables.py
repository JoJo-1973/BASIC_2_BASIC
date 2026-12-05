"""Unicode data for the dialect generators (decision of 2026-12-04, PROJECT.md "Unicode for every glyph").

Two things, both read from files in data/sources/unicode/ and never from the `unicodedata` module of Python
(which depends on the Python version):

* the official character names of the Unicode Character Database (UnicodeData.txt, version in ReadMe.txt);
* the mapping tables glyph code -> code point of each character set, in the format of Rebecca Bettencourt
  (KreativeKorp, https://www.kreativekorp.com/charset/encoding/), one file x-<set>.txt per set.

Format of a table (as x-zx80.txt): comment lines, then `0xNN<TAB>U+XXXX<TAB># NAME` for each code that has a
Unicode equivalent, a blank line, then the reverse list. Extension of this project, written as comments so
that other readers of the format ignore it:
    # NONE 0xNN <reason>      the code was examined and has no Unicode equivalent (glyph.no_unicode = 1)
    # SAME 0xNN 0xMM          optional note: same shape as another code (both map to the same code point)
    # PUA 0xNN U+F0000 NAME   after a NONE line: the glyph has a private-use code point of ours, registered in
                              pua-b2b.txt (tools/unicode/pua_registry.py); NAME must be the registry name

Usage in a generator (module in tools/unicode/, not in data/: rebuild_all.py runs every data/*.py):
    sys.path.insert(0, <project>/tools/unicode); import unicode_tables as ut
    TABLE = ut.load_table('x-fx700p.txt')
    ut.glyph_unicode(TABLE, code)   # dict(unicode=, unicode_name=, no_unicode=, notes=) to merge in the glyph row;
                                    # a NONE glyph with a private-use code point also gets unicode_pua= and pua_name=
Glyphs absent from the table are left to do (visible in v_glyph_unicode_todo).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pua_registry  # noqa: E402

UCD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "sources", "unicode")

_NAMES = None


def ucd_version():
    with open(os.path.join(UCD_DIR, "ReadMe.txt"), encoding="utf-8") as f:
        m = re.search(r"version (\d+\.\d+\.\d+)", f.read())
    return m.group(1) if m else None


def _load_names():
    global _NAMES
    if _NAMES is None:
        _NAMES = {}
        with open(os.path.join(UCD_DIR, "UnicodeData.txt"), encoding="utf-8") as f:
            for line in f:
                p = line.rstrip("\n").split(";")
                if len(p) > 1 and not p[1].startswith("<"):
                    _NAMES[int(p[0], 16)] = p[1]
    return _NAMES


def name(cp):
    """Official name of a code point (int or one-character string); KeyError if it has none."""
    if isinstance(cp, str):
        cp = ord(cp)
    return _load_names()[cp]


def load_table(filename):
    """Read a table. Returns {code: dict(cps=(int, ...), none=reason-or-None)}; raises on a name that differs from UnicodeData.txt."""
    out = {}
    path = os.path.join(UCD_DIR, filename)
    in_forward = True
    pua_names = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            m = re.match(r"# PUA 0x([0-9A-Fa-f]+) U\+([0-9A-Fa-f]+) (.+)$", line)
            if m:
                code, cp = int(m.group(1), 16), int(m.group(2), 16)
                if pua_names is None:
                    pua_names = pua_registry.names()
                if code not in out or out[code]["none"] is None:
                    raise ValueError("%s: PUA line for 0x%02X must follow its NONE line" % (filename, code))
                if pua_names.get(cp) != m.group(3).strip():
                    raise ValueError("%s: 0x%02X private-use U+%X %r is not in pua-b2b.txt with that name" % (filename, code, cp, m.group(3)))
                out[code]["pua"] = cp
                continue
            m = re.match(r"# NONE 0x([0-9A-Fa-f]+)\s*(.*)$", line)
            if m:
                out[int(m.group(1), 16)] = dict(cps=(), none=m.group(2).strip() or "No Unicode equivalent")
                continue
            if not line.strip():
                if out:
                    in_forward = False
                continue
            if line.startswith("#") or not in_forward:
                continue
            m = re.match(r"0x([0-9A-Fa-f]+)\t((?:U\+[0-9A-Fa-f]+\+?)+)\t# (.*)$", line)
            if not m:
                raise ValueError("%s: unreadable line: %r" % (filename, line))
            code = int(m.group(1), 16)
            cps = tuple(int(x, 16) for x in re.findall(r"[0-9A-Fa-f]+", m.group(2).replace("U+", " ")))
            expected = " + ".join(name(c) for c in cps)
            if m.group(3).strip() != expected:
                raise ValueError("%s: 0x%02X name %r differs from UnicodeData.txt %r" % (filename, code, m.group(3), expected))
            out[code] = dict(cps=cps, none=None)
    return out


def glyph_unicode(table, code):
    """Columns unicode, unicode_name, no_unicode (and notes for NONE, unicode_pua and pua_name for a NONE glyph with a
    private-use code point) for a glyph; {} if the code is not in the table."""
    e = table.get(code)
    if e is None:
        return {}
    if e["none"] is not None:
        d = dict(unicode=None, unicode_name=None, no_unicode=1, notes=e["none"])
        if e.get("pua") is not None:
            d.update(unicode_pua=chr(e["pua"]), pua_name=pua_registry.names()[e["pua"]])
        return d
    if len(e["cps"]) != 1:
        raise ValueError("sequences of code points are not used in the glyph table (code 0x%02X)" % code)
    cp = e["cps"][0]
    return dict(unicode=chr(cp), unicode_name=name(cp), no_unicode=0)
