"""Rows marked TESTED or verified = 1 on systems that have no reference to test against (read-only monitor).

Systems without a reference (user decision 2026-12-28): FX-700P / PB-100 / PC-4 (block 100000): no ROM dump, only unreliable simulators,
so nothing there may be TESTED or verified; at most MANUAL (a manual states it) or INFERRED. The list must be empty.
    python tools/tested_check.py [--db basic2basic.db]
"""
import argparse, os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refs
NO_REFERENCE = {100000: "FX-700P / PB-100 / PC-4"}
ap = argparse.ArgumentParser()
ap.add_argument("--db", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "basic2basic.db"))
a = ap.parse_args()
c = sqlite3.connect("file:" + a.db + "?mode=ro", uri=True); c.row_factory = sqlite3.Row
res = refs.make_resolver(c)
n = 0
for (t,) in [tuple(r) for r in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]:
    cols = [r[1] for r in c.execute(f'PRAGMA table_info("{t}")')]
    if "id" not in cols or not ({"evidence", "verified"} & set(cols)):
        continue
    cond = " OR ".join(x for x in ("evidence = 'TESTED'" if "evidence" in cols else "", "verified = 1" if "verified" in cols else "") if x)
    for row in c.execute(f'SELECT * FROM "{t}" WHERE {cond}'):
        d = dict(row); b = res(d, d["id"])
        if b in NO_REFERENCE:
            n += 1; print(f"{NO_REFERENCE[b]}: {t} {d['id']} evidence={d.get('evidence')} verified={d.get('verified')}")
print("rows TESTED or verified on systems with no reference:", n)
