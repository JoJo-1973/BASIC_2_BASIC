"""Rows of v_fact_source_gap (MANUAL rows with no fact_source row) grouped by the system that owns them.

The owner is the block of the system the row belongs to by its LINKS (layer, dialect, machine, firmware, entry...), the
same resolution as tools/refs.py, NOT the range of its id: rows of a system can have ids outside its block.
Read-only.
    python tools/gap_by_owner.py [--db basic2basic.db]            counts per owner and table
    python tools/gap_by_owner.py --list BLOCK [TABLE]             the rows of one owner (BLOCK: 0, 100000, 200000 ...)
Blocks: 0 ZX80, 100000 FX-700P, 200000 Dartmouth, 300000 Apple I, 400000 Altair, 500000 COMX-35, 600000 ZX81, None = no link found.
"""
import argparse, collections, os, sqlite3, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refs

ap = argparse.ArgumentParser()
ap.add_argument("--db", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "basic2basic.db"))
ap.add_argument("--list", nargs="+", metavar="BLOCK [TABLE]")
a = ap.parse_args()
conn = sqlite3.connect("file:" + a.db + "?mode=ro", uri=True)
conn.row_factory = sqlite3.Row
resolve = refs.make_resolver(conn)
rows = collections.defaultdict(list)
for r in [tuple(x) for x in conn.execute("SELECT table_name, row_id, row_key FROM v_fact_source_gap")]:
    t, rid, rk = r
    if rid is None:
        rows["key"].append((t, rk)); continue
    d = conn.execute(f'SELECT * FROM "{t}" WHERE id = ?', (rid,)).fetchone()
    rows[resolve(dict(d), rid) if d else None].append((t, rid))
if a.list:
    want = a.list[0]
    for k, v in rows.items():
        if str(k) == want:
            for t, rid in sorted(v, key=lambda x: (x[0], str(x[1]))):
                if len(a.list) < 2 or t == a.list[1]:
                    print(t, rid)
else:
    for k, v in sorted(rows.items(), key=lambda x: str(x[0])):
        c = collections.Counter(t for t, _ in v)
        print(f"{k!s:>8} {len(v):5d}  " + ", ".join(f"{t} {n}" for t, n in c.most_common(10)))
    print("total", sum(len(v) for v in rows.values()))
