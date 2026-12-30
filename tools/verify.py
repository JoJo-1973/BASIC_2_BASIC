#!/usr/bin/env python3
"""verified = 1 lives in data/verified.csv (user decision 2026-12-30): only the chat Organizzazione writes it, and only when the
user asks. The database is rebuilt from the generators, so a verified = 1 written in the database would be lost: the build applies
this file last (build_database.py calls apply()).

data/verified.csv: table,key,evidence,fingerprint,date,note
  key      = the id of the row, or for a table with no id the columns of its primary key joined by '/' (as fact_source.row_key)
  evidence = the evidence of the row WHEN the user verified it (for the reader)
  fingerprint = hash of the content of the row when the user verified it (every column except id, verified and notes). Ids that are not
             explicit in a generator can shift between builds: the verification is applied only if the row at that key still has the
             same content; otherwise it is reported as stale and NOT applied (the user confirms again)
Usage:
  python tools/verify.py add TABLE KEY [KEY ...] [--note TEXT] [--db basic2basic.db]   (reads the evidence from the database)
  python tools/verify.py list
  python tools/verify.py check [--db basic2basic.db]                                    (stale and missing rows)
"""
import argparse, csv, datetime, hashlib, os, sqlite3, sys

FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(FOLDER, "data", "verified.csv")
FIELDS = ["table", "key", "evidence", "fingerprint", "date", "note"]


def read_rows(path=CSV):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(rows, path=CSV):
    tmp = path + ".new"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def pk_columns(conn, table):
    cols = conn.execute(f'PRAGMA table_info("{table}")').fetchall()
    names = [c[1] for c in cols]
    if "evidence" not in names or "verified" not in names:
        raise ValueError(f"{table}: no evidence/verified columns")
    if "id" in names:
        return ["id"], names
    pk = [c[1] for c in sorted((c for c in cols if c[5]), key=lambda c: c[5])]
    if not pk:
        raise ValueError(f"{table}: no primary key")
    return pk, names


def find(conn, table, key):
    """-> (where clause, params) of the row, or raises ValueError."""
    pk, _ = pk_columns(conn, table)
    parts = str(key).split("/")
    if len(parts) != len(pk):
        raise ValueError(f"{table}: key '{key}' must have {len(pk)} part(s): {'/'.join(pk)}")
    return " AND ".join(f'"{c}" = ?' for c in pk), parts


def fingerprint(conn, table, where, params):
    cols = [c[1] for c in conn.execute(f'PRAGMA table_info("{table}")') if c[1] not in ("id", "verified", "notes")]
    row = conn.execute(f'SELECT {", ".join(chr(34) + c + chr(34) for c in cols)} FROM "{table}" WHERE {where}', params).fetchone()
    if row is None:
        return None
    return hashlib.sha1(repr(row).encode("utf-8")).hexdigest()[:12]


def apply(conn, path=CSV, quiet=False):
    """Set verified = 1 for the rows of the file whose evidence is unchanged. Returns (applied, problems)."""
    applied, problems = 0, []
    for r in read_rows(path):
        t, k, ev = r["table"], r["key"], r["evidence"]
        try:
            where, params = find(conn, t, k)
            fp = fingerprint(conn, t, where, params)
        except (ValueError, sqlite3.OperationalError) as e:
            problems.append((t, k, "ERROR " + str(e)))
            continue
        if fp is None:
            problems.append((t, k, "row not found"))
        elif fp != r["fingerprint"]:
            problems.append((t, k, f"stale: the row has changed since it was verified (evidence was {ev})"))
        else:
            conn.execute(f'UPDATE "{t}" SET verified = 1 WHERE {where}', params)
            applied += 1
    conn.commit()
    if not quiet:
        print(f"verified.csv: {applied} rows set verified = 1, {len(problems)} not applied")
        for p in problems:
            print("  NOT APPLIED", *p, file=sys.stderr)
    return applied, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["add", "list", "check"])
    ap.add_argument("table", nargs="?")
    ap.add_argument("keys", nargs="*")
    ap.add_argument("--note", default="")
    ap.add_argument("--db", default=os.path.join(FOLDER, "basic2basic.db"))
    a = ap.parse_args()
    rows = read_rows()
    if a.cmd == "list":
        for r in rows:
            print(r["table"], r["key"], r["evidence"], r["date"], r["note"])
        print(len(rows), "rows")
        return 0
    conn = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    if a.cmd == "check":
        _, problems = apply(_copy(conn), quiet=True)
        for p in problems:
            print(*p)
        print(len(rows), "rows,", len(problems), "problems")
        return 1 if problems else 0
    if not a.table or not a.keys:
        ap.error("add needs TABLE and at least one KEY")
    have = {(r["table"], r["key"]) for r in rows}
    today = datetime.date.today().isoformat()
    for k in a.keys:
        where, params = find(conn, a.table, k)
        row = conn.execute(f'SELECT evidence FROM "{a.table}" WHERE {where}', params).fetchone()
        if row is None:
            print(f"{a.table} {k}: row not found: not added", file=sys.stderr); return 1
        if row[0] is None:
            print(f"{a.table} {k}: evidence not assessed: not added", file=sys.stderr); return 1
        if (a.table, k) in have:
            print(f"{a.table} {k}: already in the file"); continue
        rows.append(dict(zip(FIELDS, [a.table, k, row[0], fingerprint(conn, a.table, where, params), today, a.note])))
        print(f"added {a.table} {k} ({row[0]})")
    write_rows(rows)
    return 0


def _copy(conn):
    mem = sqlite3.connect(":memory:")
    conn.backup(mem)
    return mem


if __name__ == "__main__":
    sys.exit(main())
