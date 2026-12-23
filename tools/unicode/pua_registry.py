"""Registry of the project's private-use code points (decision of 2026-12-04, PROJECT.md "Unicode for every glyph").

A glyph whose shape has no Unicode equivalent (glyph.no_unicode = 1) may get a code point of ours in the Unicode
Private Use Area, plane 15 (U+F0000-U+FFFFD): glyph.unicode_pua and glyph.pua_name. Rules:
* the registry is data/sources/unicode/pua-b2b.txt, written only by this module; a code point once assigned is never
  reassigned, moved or reused;
* the same bitmap (same width, height and pixels) always gets the same code point, on every machine and set, except for the
  video-inverse glyphs (names `B2B INVERSE <official name>`): there the code point stands for the meaning (the inverse of that
  character), whatever a set draws, so the key is the name and the bitmap stored is the first one seen (decision 2026-12-23);
* a name is unique; private-use code points have no official name, the name is ours.

Line format (tab separated, `#` starts a comment line):
    U+F0000<TAB>NAME<TAB>WxH<TAB>row,row,...<TAB># note
Each row is one hex byte (at most 8 pixels per row), leftmost pixel in the most significant bit (the 5 pixels of the FX-700P are
packed in the top 5 bits, as in data/fx700p.py).
"""
import os
import re

UCD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "sources", "unicode")
REGISTRY = "pua-b2b.txt"
FIRST, LAST = 0xF0000, 0xFFFFD
MEANING_PREFIX = "B2B INVERSE "

HEADER = [
    "# Name: BASIC 2 BASIC private-use code points (Unicode Private Use Area, plane 15)",
    "# Auth: Claude (BASIC 2 BASIC). This registry is ours: it is NOT part of Unicode and NOT a table of Rebecca Bettencourt.",
    "# Rule: a code point once assigned is never reassigned; the same bitmap always has the same code point.",
    "# Format: U+XXXXX <TAB> NAME <TAB> WxH <TAB> rows in hex (leftmost pixel = most significant bit) <TAB> # note",
    "# Written by tools/unicode/pua_registry.py (assign), read by tools/unicode/unicode_tables.py.",
]


def _path():
    return os.path.join(UCD_DIR, REGISTRY)


def load():
    """Return a list of dict(cp, name, w, h, rows (tuple of int), note), in file order."""
    out = []
    p = _path()
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            m = re.match(r"U\+([0-9A-F]{5,6})\t([^\t]+)\t(\d+)x(\d+)\t([0-9A-F,]+)(?:\t# (.*))?$", line)
            if not m:
                raise ValueError("%s: unreadable line: %r" % (REGISTRY, line))
            cp = int(m.group(1), 16)
            if not FIRST <= cp <= LAST:
                raise ValueError("%s: U+%X is outside U+F0000-U+FFFFD" % (REGISTRY, cp))
            rows = tuple(int(x, 16) for x in m.group(5).split(","))
            w, h = int(m.group(3)), int(m.group(4))
            if len(rows) != h:
                raise ValueError("%s: U+%X has %d rows, height says %d" % (REGISTRY, cp, len(rows), h))
            out.append(dict(cp=cp, name=m.group(2), w=w, h=h, rows=rows, note=m.group(6) or ""))
    _check(out)
    return out


def _check(entries):
    cps, names, shapes = set(), set(), {}
    for e in entries:
        key = (e["w"], e["h"], e["rows"])
        if e["cp"] in cps:
            raise ValueError("%s: U+%X assigned twice" % (REGISTRY, e["cp"]))
        if e["name"] in names:
            raise ValueError("%s: name %r used twice" % (REGISTRY, e["name"]))
        if key in shapes and not e["name"].startswith(MEANING_PREFIX):
            raise ValueError("%s: U+%X and U+%X have the same bitmap" % (REGISTRY, shapes[key], e["cp"]))
        cps.add(e["cp"])
        names.add(e["name"])
        shapes[key] = e["cp"]


def names():
    """{code point: name}."""
    return {e["cp"]: e["name"] for e in load()}


def _save(entries):
    lines = list(HEADER) + [""]
    for e in sorted(entries, key=lambda e: e["cp"]):
        line = "U+%05X\t%s\t%dx%d\t%s" % (e["cp"], e["name"], e["w"], e["h"], ",".join("%02X" % r for r in e["rows"]))
        if e["note"]:
            line += "\t# " + e["note"]
        lines.append(line)
    path = _path()
    tmp = path + ".new"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp, path)


def assign(w, h, rows, name, note=""):
    """Code point of a bitmap: the existing one if the same bitmap is already registered (the name given is then
    ignored; for a name starting `B2B INVERSE ` the key is the name, not the bitmap), otherwise the next free code point of plane 15 with this name. rows: list of ints, one per pixel row."""
    rows = tuple(rows)
    if len(rows) != h or any(not 0 <= r < 256 for r in rows) or w > 8:
        raise ValueError("bitmap must be at most 8 pixels wide, %d rows of one byte" % h)
    entries = load()
    if name.startswith(MEANING_PREFIX):
        for e in entries:
            if e["name"] == name:
                return e["cp"]
    else:
        for e in entries:
            if (e["w"], e["h"], e["rows"]) == (w, h, rows) and not e["name"].startswith(MEANING_PREFIX):
                return e["cp"]
    if any(e["name"] == name for e in entries):
        raise ValueError("name %r is already used by another bitmap" % name)
    cp = max([e["cp"] for e in entries] + [FIRST - 1]) + 1
    if cp > LAST:
        raise ValueError("plane 15 private-use range is full")
    entries.append(dict(cp=cp, name=name, w=w, h=h, rows=rows, note=note))
    _check(entries)
    _save(entries)
    return cp
