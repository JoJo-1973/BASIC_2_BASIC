#!/usr/bin/env python3
"""Views of the ceiling of the evidence (user decision 2026-12-30), created at build time from fact_table so that a new table is
covered by itself (build_database.py calls create_views(conn) after the data are loaded).

Ceiling of a fact on a machine = the LOWEST of
  nature of its table (fact_table.nature): BEHAVIOUR -> TESTED, STATIC and DOCUMENT -> MANUAL
  machine.test_means: NONE -> MANUAL, otherwise TESTED (NULL = not assessed: no limit, to avoid false alarms)
  the test_limit rows of the machine that name the table, its area or an entry the fact hangs on (MANUAL, INFERRED)
Ceiling of a fact = the HIGHEST of its ceilings over the machines it reaches (dialects reach the machines that host them); a fact that
reaches no machine has the ceiling of its table nature. Levels: INFERRED 1, MANUAL 2, TESTED 3.
The paths are lenient (all the ways a row can reach a machine are united), so the view v_above_ceiling has no false positives.

Views: v_fact_machine(table_name,row_id,machine_id), v_fact_entry(table_name,row_id,entry_id),
       v_fact_ceiling(table_name,row_id,evidence,ceiling), v_above_ceiling (an evidence higher than its ceiling: to fix);
       per dialect (only the machines that host it; user decision 2026-12-30): v_fact_dm(table_name,row_id,dialect_id,machine_id),
       v_fact_ceiling_dialect(dialect_id,table_name,row_id,evidence,ceiling), v_above_ceiling_dialect.
Only tables with an integer `id` are covered; the 14 link tables without id are listed by v_fact_ceiling_blind.
"""
import sqlite3

LVL = "CASE {c} WHEN 'TESTED' THEN 3 WHEN 'MANUAL' THEN 2 WHEN 'INFERRED' THEN 1 END"
NAME = {3: "TESTED", 2: "MANUAL", 1: "INFERRED"}

# how to get from a layer, dialect, machine or module to (dialect, machine) pairs: k, dialect_id, machine_id
SRC = {
    "L": "SELECT dl.layer_id AS k, dl.dialect_id, md.machine_id FROM dialect_layer dl JOIN machine_dialect md ON md.dialect_id = dl.dialect_id",
    "D": "SELECT md.dialect_id AS k, md.dialect_id, md.machine_id FROM machine_dialect md",
    "M": "SELECT m.id AS k, md.dialect_id, m.id AS machine_id FROM machine m LEFT JOIN machine_dialect md ON md.machine_id = m.id",
    "H": "SELECT hm.hardware_module_id AS k, md.dialect_id, hm.machine_id FROM machine_hardware_module hm LEFT JOIN machine_dialect md ON md.machine_id = hm.machine_id",
}


def cols(conn, table):
    return {r[1] for r in conn.execute(f'PRAGMA table_info("{table}")')}


def holder_sql(conn, table, parent_table, parent_col):
    """-> (alias expression list) of 'holder' SQL: FROM clause with alias t (the fact row) and h (the holder row)."""
    if parent_table:
        if parent_col in cols(conn, table):
            return f'"{table}" t JOIN "{parent_table}" h ON h.id = t.{parent_col}'
        return f'"{table}" t JOIN "{parent_table}" h ON h.{parent_col} = t.id'      # link goes the other way (hardware_module)
    return f'"{table}" t JOIN "{table}" h ON h.id = t.id'


def machine_selects(conn, table, parent_table, parent_col):
    """-> SELECTs of (table_name, row_id, dialect_id, machine_id): every way a row reaches a dialect on a machine."""
    holder = parent_table or table
    hc = cols(conn, holder)
    frm = holder_sql(conn, table, parent_table, parent_col)
    out = []

    def j(kind, expr, pre=""):
        return f"SELECT '{table}' AS table_name, t.id AS row_id, x.dialect_id, x.machine_id FROM {frm} {pre} JOIN ({SRC[kind]}) x ON x.k = {expr}"
    if holder == "machine":
        out.append(j("M", "h.id"))
    elif "machine_id" in hc:
        out.append(j("M", "h.machine_id"))
    layer = "h.id" if holder == "layer" else ("h.layer_id" if "layer_id" in hc else None)
    if layer:
        out.append(j("L", layer))
    if "dialect_id" in hc:
        out.append(j("D", "h.dialect_id"))
    mod = "h.id" if holder == "hardware_module" else ("h.hardware_module_id" if "hardware_module_id" in hc else None)
    if mod:
        out.append(j("H", mod))
    if "firmware_id" in hc and holder != "firmware":
        fw = "JOIN firmware f ON f.id = h.firmware_id"
        out.append(j("M", "f.machine_id", fw))
        out.append(j("H", "f.hardware_module_id", fw))
    if "keyword_id" in hc and holder != "keyword":                 # token -> keyword -> layer
        out.append(j("L", "k.layer_id", "JOIN keyword k ON k.id = h.keyword_id"))
    if "config_id" in hc and holder != "editor_config":            # editor_row, editor_config_switch -> editor_config -> layer
        out.append(j("L", "ec.layer_id", "JOIN editor_config ec ON ec.id = h.config_id"))
    if "firmware_command_id" in hc and holder != "firmware_command":   # a row hung on a firmware command (parameter, ...) -> firmware -> machine/module
        fc = "JOIN firmware_command fc ON fc.id = h.firmware_command_id JOIN firmware f ON f.id = fc.firmware_id"
        out.append(j("M", "f.machine_id", fc))
        out.append(j("H", "f.hardware_module_id", fc))
    if holder in ("entry", "syntax_form") or "entry_id" in hc or "form_id" in hc or "parameter_id" in hc:
        pre = f"JOIN v_fact_entry_of fe ON fe.src = '{holder}' AND fe.id = h.id JOIN entry e ON e.id = fe.entry_id"
        out.append(j("L", "e.layer_id", pre))
    return out


def entry_selects(conn, table, parent_table, parent_col):
    holder = parent_table or table
    hc = cols(conn, holder)
    frm = holder_sql(conn, table, parent_table, parent_col)
    if holder in ("entry", "syntax_form", "parameter", "firmware_command") or hc & {"entry_id", "form_id", "parameter_id"}:
        return [f"SELECT '{table}' AS table_name, t.id AS row_id, fe.entry_id FROM {frm} JOIN v_fact_entry_of fe ON fe.src = '{holder}' AND fe.id = h.id"]
    return []


def create_views(conn, verbose=False):
    """Create the views in conn (an open, writable database with fact_table loaded)."""
    for v in ("v_above_ceiling_dialect", "v_fact_ceiling_dialect", "v_fact_pair", "v_lim_table", "v_lim_area", "v_lim_entry", "v_fact_dm", "v_above_ceiling", "v_fact_ceiling", "v_fact_machine", "v_fact_entry", "v_fact_evidence", "v_fact_entry_of", "v_fact_ceiling_blind"):
        conn.execute(f"DROP VIEW IF EXISTS {v}")
    # v_fact_entry_of: the entry a row of entry, syntax_form, parameter, firmware_command or of a table with entry_id/form_id/parameter_id hangs on
    parts = ["SELECT 'entry' AS src, id, id AS entry_id FROM entry",
             "SELECT 'syntax_form', id, entry_id FROM syntax_form",
             "SELECT 'parameter', p.id, f.entry_id FROM parameter p JOIN syntax_form f ON f.id = p.form_id",
             "SELECT 'firmware_command', id, entry_id FROM firmware_command WHERE entry_id IS NOT NULL"]
    rows = conn.execute("SELECT table_name, reaches, parent_table, parent_column FROM fact_table ORDER BY table_name").fetchall()
    for t, _, pt, pc in rows:
        c = cols(conn, t)
        if "id" not in c or t in ("entry", "syntax_form", "parameter", "firmware_command"):
            continue
        if "entry_id" in c:
            parts.append(f"SELECT '{t}', id, entry_id FROM \"{t}\" WHERE entry_id IS NOT NULL")
        if "form_id" in c:
            parts.append(f"SELECT '{t}', t2.id, f.entry_id FROM \"{t}\" t2 JOIN syntax_form f ON f.id = t2.form_id")
        if "parameter_id" in c:
            parts.append(f"SELECT '{t}', t2.id, f.entry_id FROM \"{t}\" t2 JOIN parameter p ON p.id = t2.parameter_id JOIN syntax_form f ON f.id = p.form_id")
    conn.execute("CREATE VIEW v_fact_entry_of AS " + " UNION ALL ".join(parts))
    covered, blind = [], []
    ms, es, evs = [], [], []
    for t, reaches, pt, pc in rows:
        if "id" not in cols(conn, t):
            blind.append(t)
            continue
        covered.append(t)
        ms += machine_selects(conn, t, pt, pc)
        es += entry_selects(conn, t, pt, pc)
        evs.append(f"SELECT '{t}' AS table_name, id AS row_id, evidence FROM \"{t}\" WHERE evidence IS NOT NULL")
    conn.execute("CREATE VIEW v_fact_dm AS SELECT DISTINCT * FROM (" + " UNION ALL ".join(ms) + ")")
    conn.execute("CREATE VIEW v_fact_machine AS SELECT DISTINCT table_name, row_id, machine_id FROM v_fact_dm")
    conn.execute("CREATE VIEW v_fact_entry AS SELECT DISTINCT * FROM (" + " UNION ALL ".join(es) + ")")
    conn.execute("CREATE VIEW v_fact_evidence AS " + " UNION ALL ".join(evs))
    conn.execute("CREATE VIEW v_fact_ceiling_blind AS " + (" UNION ALL ".join(f"SELECT '{t}' AS table_name" for t in blind) or "SELECT NULL AS table_name WHERE 0"))
    conn.execute(f"CREATE VIEW v_lim_table AS SELECT machine_id, table_name, MIN({LVL.format(c='ceiling')}) AS lvl FROM test_limit WHERE table_name IS NOT NULL GROUP BY 1, 2")
    conn.execute(f"CREATE VIEW v_lim_area AS SELECT l.machine_id, f.table_name, MIN({LVL.format(c='l.ceiling')}) AS lvl FROM test_limit l JOIN fact_table f ON f.area = l.area GROUP BY 1, 2")
    conn.execute(f"CREATE VIEW v_lim_entry AS SELECT fe.table_name, fe.row_id, l.machine_id, MIN({LVL.format(c='l.ceiling')}) AS lvl FROM v_fact_entry fe JOIN test_limit l ON l.entry_id = fe.entry_id GROUP BY 1, 2, 3")
    # ceiling of a fact on one machine: the lowest of table nature, test means and the test limits
    conn.execute("""CREATE VIEW v_fact_pair AS
SELECT fm.table_name, fm.row_id, fm.machine_id,
       MIN(CASE ft.nature WHEN 'BEHAVIOUR' THEN 3 ELSE 2 END,
           CASE WHEN m.test_means = 'NONE' THEN 2 ELSE 3 END,
           COALESCE(lt.lvl, 3), COALESCE(la.lvl, 3), COALESCE(le.lvl, 3)) AS lvl
FROM v_fact_machine fm
JOIN fact_table ft ON ft.table_name = fm.table_name
JOIN machine m ON m.id = fm.machine_id
LEFT JOIN v_lim_table lt ON lt.machine_id = fm.machine_id AND lt.table_name = fm.table_name AND fm.table_name <> 'test_limit'
LEFT JOIN v_lim_area  la ON la.machine_id = fm.machine_id AND la.table_name = fm.table_name AND fm.table_name <> 'test_limit'
LEFT JOIN v_lim_entry le ON le.machine_id = fm.machine_id AND le.table_name = fm.table_name AND le.row_id = fm.row_id AND fm.table_name <> 'test_limit'""")
    conn.execute("""CREATE VIEW v_fact_ceiling AS
WITH best AS (SELECT table_name, row_id, MAX(lvl) AS lvl FROM v_fact_pair GROUP BY 1, 2)
SELECT e.table_name, e.row_id, e.evidence,
       CASE COALESCE(b.lvl, CASE ft.nature WHEN 'BEHAVIOUR' THEN 3 ELSE 2 END) WHEN 3 THEN 'TESTED' WHEN 2 THEN 'MANUAL' ELSE 'INFERRED' END AS ceiling
FROM v_fact_evidence e
JOIN fact_table ft ON ft.table_name = e.table_name
LEFT JOIN best b ON b.table_name = e.table_name AND b.row_id = e.row_id""")
    # per dialect: only the machines that host that dialect (user decision 2026-12-30, Gaps page)
    conn.execute("""CREATE VIEW v_fact_ceiling_dialect AS
WITH best AS (SELECT dm.dialect_id, dm.table_name, dm.row_id, MAX(p.lvl) AS lvl
              FROM v_fact_dm dm JOIN v_fact_pair p ON p.table_name = dm.table_name AND p.row_id = dm.row_id AND p.machine_id = dm.machine_id
              WHERE dm.dialect_id IS NOT NULL GROUP BY 1, 2, 3)
SELECT b.dialect_id, b.table_name, b.row_id, e.evidence,
       CASE b.lvl WHEN 3 THEN 'TESTED' WHEN 2 THEN 'MANUAL' ELSE 'INFERRED' END AS ceiling
FROM best b JOIN v_fact_evidence e ON e.table_name = b.table_name AND e.row_id = b.row_id""")
    conn.execute(f"""CREATE VIEW v_above_ceiling_dialect AS
SELECT dialect_id, table_name, row_id, evidence, ceiling FROM v_fact_ceiling_dialect
WHERE {LVL.format(c='evidence')} > {LVL.format(c='ceiling')}""")
    conn.execute(f"""CREATE VIEW v_above_ceiling AS
SELECT table_name, row_id, evidence, ceiling FROM v_fact_ceiling
WHERE {LVL.format(c='evidence')} > {LVL.format(c='ceiling')}""")
    conn.commit()
    if verbose:
        print(f"ceiling views: {len(covered)} tables covered, {len(blind)} without id")


if __name__ == "__main__":
    import sys
    db = sys.argv[1] if len(sys.argv) > 1 else "basic2basic.db"
    conn = sqlite3.connect(":memory:")
    sqlite3.connect(f"file:{db}?mode=ro", uri=True).backup(conn)
    create_views(conn, verbose=True)
    n = conn.execute("SELECT count(*) FROM v_above_ceiling").fetchone()[0]
    print("facts above their ceiling:", n)
    for r in conn.execute("SELECT table_name, count(*) FROM v_above_ceiling GROUP BY 1 ORDER BY 2 DESC LIMIT 15"):
        print(" ", *r)
