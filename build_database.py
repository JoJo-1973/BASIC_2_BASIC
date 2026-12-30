"""BASIC 2 BASIC - rebuilds the database from the SQL scripts.

Usage:
    python build_database.py            -> schema + data/base.sql + all the other data/*.sql
                                           (data/lineage.sql last: it refers to the dialects;
                                           then tools/refs.py writes the fact_source rows of the '[N] locator' references of the texts)
                                           A script can end with the line `-- AFTER_LINEAGE`: what follows it
                                           is run after data/lineage.sql (rows that read the table `party`,
                                           which only lineage.sql fills: layer_party)
    python build_database.py --empty    -> schema + data/base.sql
    python build_database.py --test     -> schema + data/base.sql + test_data.sql
    python build_database.py --file other.db

WARNING: if the file exists, all its contents are erased and rebuilt from the
scripts. Changes made by hand in Letos and not copied into the scripts are lost.

The file is not deleted but emptied (tables, views, indexes, triggers), so no
delete permission is needed. Disconnect the database in Letos before running
the script and reconnect it afterwards.
"""

import argparse
import os
import sqlite3
import sys

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(FOLDER, "data")
LOAD_LAST = {"lineage.sql"}     # data that refers to the dialects of the other files
AFTER_MARK = "-- AFTER_LINEAGE"  # a line of its own in a data script: the rest of the script runs after lineage.sql
LOAD_FIRST = {"asr33.sql"}       # shared data that several dialects refer to (the Teletype ASR-33 terminal: module, firmware, codes)


def empty(conn):
    """Drops every object in the database without deleting the file."""
    conn.execute("PRAGMA foreign_keys = OFF")
    objects = conn.execute(
        "SELECT type, name FROM sqlite_master "
        "WHERE name NOT LIKE 'sqlite_%' AND type IN ('view','trigger','table')"
    ).fetchall()
    order = {"view": 0, "trigger": 1, "table": 2}
    for kind, name in sorted(objects, key=lambda o: order[o[0]]):
        conn.execute(f'DROP {kind.upper()} IF EXISTS "{name}"')
    conn.commit()
    conn.execute("VACUUM")


def scripts_to_load(args):
    scripts = [os.path.join(FOLDER, "schema.sql"), os.path.join(DATA, "base.sql")]
    if args.test:
        scripts.append(os.path.join(FOLDER, "test_data.sql"))
    elif not args.empty:
        # lineage.sql refers to the dialects (lineage_node.dialect_id): it goes last
        others = sorted((f for f in os.listdir(DATA)
                         if f.endswith(".sql") and f != "base.sql"),
                        key=lambda f: (f not in LOAD_FIRST, f in LOAD_LAST, f))
        scripts += [os.path.join(DATA, f) for f in others]
    return scripts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=os.path.join(FOLDER, "basic2basic.db"))
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--empty", action="store_true", help="schema and base data only")
    group.add_argument("--test", action="store_true", help="test data instead of the dialects")
    args = ap.parse_args()

    conn = sqlite3.connect(args.file)
    empty(conn)
    conn.execute("PRAGMA foreign_keys = ON")
    deferred = []
    for path in scripts_to_load(args):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        lines = text.split("\n")
        marks = [i for i, line in enumerate(lines) if line.strip() == AFTER_MARK]
        if len(marks) > 1:
            print(f"{path}: more than one '{AFTER_MARK}' line", file=sys.stderr)
            return 1
        if marks:
            text = "\n".join(lines[:marks[0]])
            deferred.append((path, "\n".join(lines[marks[0] + 1:])))
        conn.executescript(text)
        print(f"loaded {os.path.relpath(path, FOLDER)}")
    for path, text in deferred:      # after the last script (lineage.sql): the table party is filled now
        conn.executescript(text)
        print(f"loaded (after lineage) {os.path.relpath(path, FOLDER)}")

    if not args.empty and not args.test:
        sys.path.insert(0, os.path.join(FOLDER, "tools"))
        import refs                      # references '[N] locator' in the free texts become fact_source rows
        seen, new = refs.derive_fact_source(conn)
        print(f"fact_source from the texts: {seen} references, {new} new rows")
        import verify                    # data/verified.csv: verified = 1, written only by Organizzazione at the user's request
        verify.apply(conn)
        import ceiling                   # views of the ceiling of the evidence, made from fact_table (v_above_ceiling must be fixed, not hidden)
        ceiling.create_views(conn, verbose=True)

    errors = conn.execute("PRAGMA foreign_key_check").fetchall()
    if errors:
        print("Invalid foreign keys:", errors, file=sys.stderr)
        return 1
    for view in ("v_evidence_verified_gap", "v_fact_table_gap"):    # every evidence has its verified; every table of evidence is in fact_table
        gap = conn.execute(f"SELECT * FROM {view}").fetchall()
        if gap:
            print(f"{view} is not empty:", gap, file=sys.stderr)
            return 1
    conn.close()
    print(f"created {args.file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
