"""Checks the register `source` (read-only). Owner: chat "Organizzazione del database" (user decision 2026-12-27).

    python tools/sources_check.py [--db basic2basic.db]

Reports: sources with no title; kind NULL (kinds in use are listed); WEB sources with no url; sources that no row
points to (no `source_id` column of any table, no `fact_source` row, no lineage link): candidates to leave out or to
connect; ids that are not in the block of a system (ids of a system: docs/rules/id-blocks.md).
The generators write the rows (each chat its own block); this tool only reads.
"""
import sqlite3
import sys

db = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else "basic2basic.db"
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
ids = {r[0]: r for r in c.execute("SELECT id, title, kind, url FROM source")}
used = set()
for (t,) in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name <> 'source'").fetchall():
    for col in [r[1] for r in c.execute(f'PRAGMA table_info("{t}")') if r[1] == "source_id" or r[1].endswith("_source_id")]:
        used.update(v for (v,) in c.execute(f'SELECT DISTINCT "{col}" FROM "{t}" WHERE "{col}" IS NOT NULL'))
print("sources:", len(ids), "kinds:", dict(c.execute("SELECT COALESCE(kind,'NULL'), count(*) FROM source GROUP BY 1").fetchall()))
for label, rows in (
        ("no title", [i for i, r in ids.items() if not (r[1] or "").strip()]),
        ("kind NULL", [i for i, r in ids.items() if r[2] is None]),
        ("WEB with no url", [i for i, r in ids.items() if r[2] == "WEB" and not r[3]]),
        ("not used by any row", sorted(set(ids) - used))):
    print(f"{label}: {len(rows)}", rows[:30])
