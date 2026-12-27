"""Split the old free-text `page` of a source reference into the new `page` and `location` (rule of
v_page_location_problem in schema.sql, user decision 2026-12-27).

    python tools/page_split.py "p. 52; sec. 3"      -> page='52'  location='sec. 3'
    python tools/page_split.py --db basic2basic.db  -> every distinct old value of the database with its proposal

split_page(text) returns (page, location, certain). certain = False when the text has a part that is not a page number or
a canonical division (the owner decides by hand: the part is kept in `location` only if it starts with a canonical
abbreviation, otherwise it is returned in the `rest` of the tuple (page, location, rest)). Nothing is invented.
"""
import re
import sys

DIV = {"ch": "ch.", "chapter": "ch.", "sec": "sec.", "section": "sec.", "app": "App.", "appendix": "App.",
       "tab": "Tab.", "table": "Tab.", "tables": "Tab.", "fig": "Fig.", "figure": "Fig.", "pt": "Pt.", "part": "Pt.",
       "sh": "Sh.", "sheet": "Sh.", "col": "Col.", "column": "Col.", "fn": "Fn.", "ex": "Ex.", "example": "Ex.",
       "ln": "Ln.", "line": "Ln."}
PAGE_RE = re.compile(r"^(?:pp?\.?|pages?)?\s*([0-9A-Za-z][0-9A-Za-z.\-]*(?:\s*,\s*[0-9A-Za-z][0-9A-Za-z.\-]*)*)$", re.I)
DIV_RE = re.compile(r"^([A-Za-z]+)\.?\s+(\S.*)$")


def split_page(text):
    """-> (page or None, location or None, rest list of the parts that could not be classified)"""
    if text is None or not str(text).strip():
        return None, None, []
    pages, locs, rest = [], [], []
    for part in re.split(r"\s*;\s*", str(text).strip()):
        if not part:
            continue
        if part.startswith("@"):
            locs.append(part)
            continue
        m = DIV_RE.match(part)
        if m and m.group(1).lower() in DIV:
            locs.append(f"{DIV[m.group(1).lower()]} {m.group(2)}")
            continue
        m = PAGE_RE.match(part)
        if m and not (m.group(1).isalpha() and len(m.group(1)) > 3):
            pages.append(m.group(1).replace(" ", ""))
            continue
        rest.append(part)
    return (", ".join(pages) or None), ("; ".join(locs) or None), rest


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--db":
        import sqlite3
        db = sqlite3.connect(f"file:{sys.argv[2]}?mode=ro", uri=True)
        seen = {}
        for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'"):
            if "page" in [r[1] for r in db.execute(f"pragma table_info({t})")]:
                for (p,) in db.execute(f"SELECT DISTINCT page FROM {t} WHERE page IS NOT NULL"):
                    seen.setdefault(p, set()).add(t)
        bad = 0
        for p in sorted(seen):
            pg, loc, rest = split_page(p)
            flag = "  <-- BY HAND" if rest else ""
            bad += bool(rest)
            print(f"{p!r:60} -> page={pg!r} location={loc!r} rest={rest}{flag}")
        print(f"{len(seen)} distinct values, {bad} to decide by hand", file=sys.stderr)
    else:
        for a in sys.argv[1:]:
            print(split_page(a))
