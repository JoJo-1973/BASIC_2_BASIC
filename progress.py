"""Progress of the reliability of the encyclopedia (owner: chat "Interfaccia web").

For every fact (a row of a table that has the columns `evidence` and `verified`) this module finds the dialect, the machine or the firmware it
belongs to by following the foreign keys (the layer of the entry, the machine of the screen code, ...), and counts the facts by area and by
state (evidence INFERRED / MANUAL / TESTED / not assessed, verified or not). It also gives the state of every entry (the weakest of its facts).

Until the table `fact_table` exists (proposal to Organizzazione, 2026-12-29) the areas are the dictionary AREA_OF below; a table of `evidence`
that is not in it is counted in the area UNREGISTERED and listed in the result. Facts that no path reaches are `unattributed`.

  python progress.py basic2basic.db            prints the totals and the tables with no path
"""
import csv
import datetime
import os
import sqlite3
import sys
from collections import Counter, defaultdict

AREA_OF = {}
for _area, _tables in {
    "Statements": "entry syntax_form syntax_difference parameter parameter_limit allowed_value example entry_error form_action form_conversion "
                  "construct function_call_precedence type_declaration macro_language macro_command",
    "Keywords and tokens": "keyword token internal_token abbreviation",
    "Errors": "error error_rule",
    "Language structure": "control_structure control_structure_field block_structure block_structure_part feature program_layout_field "
                          "memory_pointer memory_area",
    "Data types and variables": "data_type variable_kind variable_layout_field parameter_kind parameter_kind_base_mark",
    "Character codes": "character_code character_mode card_code device_code code_attribute attribute",
    "Screen and glyphs": "screen_code glyph charset_display",
    "Keyboard": "key_code key_read_method key_position_evidence keyboard keyboard_no_key",
    "Colours": "color color_space palette palette_entry palette_selector",
    "Editor": "editor_config editor_config_switch editor_row",
    "Music": "musical_note musical_note_rule musical_note_divisor",
    "Firmware and procedures": "firmware firmware_access firmware_command firmware_command_action firmware_command_state firmware_error_command "
                               "firmware_ignored_code firmware_input_key firmware_language_command firmware_rom_area firmware_state procedure "
                               "procedure_action procedure_step",
    "Machines and hardware": "machine hardware_module machine_dialect machine_hardware_module machine_market machine_peripheral",
    "Layers": "layer",
}.items():
    for _t in _tables.split():
        AREA_OF[_t] = _area
UNREGISTERED = "Unregistered"
ORDER = {"INFERRED": 0, "MANUAL": 1, "TESTED": 2}
FK_PREFERENCE = ("entry_id", "form_id", "parameter_id", "firmware_command_id", "procedure_id", "charset_id", "palette_id", "keyboard_id")
MAX_DEPTH = 4


def _cols(conn, table):
    return [r[1] for r in conn.execute("PRAGMA table_info(%s)" % table)]


def fact_tables(conn):
    """The tables that have both columns `evidence` and `verified`, by name."""
    names = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    return [t for t in names if "evidence" in _cols(conn, t) and "verified" in _cols(conn, t)]


def _route(conn, table, alias, depth, counter):
    """(joins, roots) to reach the roots of a table, following ALL its foreign keys (a root column that is NULL in a row is replaced by the next
    path). roots = {"entry": [sql, ...], "layer": [...], "machine": [...], "firmware": [...]} in order of preference, or None when nothing is found."""
    cols = _cols(conn, table)
    roots = defaultdict(list)
    if table in ("entry", "layer", "machine", "firmware", "dialect"):
        roots[table].append(alias + ".id")
    if table == "hardware_module":
        roots["hwmodule"].append(alias + ".id")
    for key in ("layer", "dialect", "machine", "firmware"):
        if key + "_id" in cols:
            roots[key].append(alias + "." + key + "_id")
    if "hardware_module_id" in cols:          # a charset belongs to a machine OR to a hardware module, which reaches the machines through machine_hardware_module
        roots["hwmodule"].append(alias + ".hardware_module_id")
    joins = ""
    if table != "entry" and depth > 0:
        fks = [(r[3], r[2], r[4]) for r in conn.execute("PRAGMA foreign_key_list(%s)" % table)]          # column, parent table, parent column
        fks.sort(key=lambda f: (FK_PREFERENCE.index(f[0]) if f[0] in FK_PREFERENCE else 99, f[0]))
        for col, parent, pcol in fks:
            if parent in (table, "layer", "machine", "firmware", "dialect", "hardware_module") or pcol not in (None, "id"):          # only joins on a primary key: one row for one fact
                continue
            counter[0] += 1
            pa = "p%d" % counter[0]
            sub = _route(conn, parent, pa, depth - 1, counter)
            if sub is None:
                continue
            joins += " LEFT JOIN %s %s ON %s.%s = %s.%s" % (parent, pa, pa, pcol or "id", alias, col) + sub[0]
            for k, v in sub[1].items():
                roots[k] += v
    return (joins, roots) if roots else None


def facts(conn):
    """Every fact: dict(table, id, evidence, verified, entry, layer, machine, firmware); the roots are None when no path leads to them."""
    out = []
    unreachable = []
    for t in fact_tables(conn):
        counter = [0]
        r = _route(conn, t, "t", MAX_DEPTH, counter)
        if r is None:
            unreachable.append(t)
            for row in conn.execute("SELECT rowid, evidence, verified FROM %s" % t):
                out.append({"table": t, "id": row[0], "evidence": row[1], "verified": row[2], "entry": None, "layer": None, "dialect": None, "hwmodule": None, "machine": None, "firmware": None})
            continue
        joins, roots = r
        sel = ", ".join((("COALESCE(%s)" % ", ".join(roots[k])) if len(roots[k]) > 1 else roots[k][0]) if roots.get(k) else "NULL"
                        for k in ("entry", "layer", "dialect", "hwmodule", "machine", "firmware"))
        for row in conn.execute("SELECT t.rowid, t.evidence, t.verified, %s FROM %s t%s" % (sel, t, joins)):
            out.append({"table": t, "id": row[0], "evidence": row[1], "verified": row[2], "entry": row[3], "layer": row[4], "dialect": row[5], "hwmodule": row[6], "machine": row[7], "firmware": row[8]})
    return out, unreachable


def _state(ev):
    return ev if ev in ORDER else "NONE"


def _has(conn, name):
    return conn.execute("SELECT 1 FROM sqlite_master WHERE name = ?", (name,)).fetchone() is not None


def tables_info(conn):
    """{table: (area, nature)} from fact_table; without it (database not rebuilt yet) the provisional AREA_OF and nature BEHAVIOUR."""
    if _has(conn, "fact_table"):
        return {r[0]: (r[1], r[2]) for r in conn.execute("SELECT table_name, area, nature FROM fact_table")}
    return {t: (a, "BEHAVIOUR") for t, a in AREA_OF.items()}


def _usable(means):
    return means in ("EMULATOR", "REAL_MACHINE", "BOTH")


def compute(conn):
    """Counts of the facts. Every key is (state, verified, ceiling): state INFERRED/MANUAL/TESTED/NONE, verified 0/1, ceiling = the best state
    the fact can reach (TESTED when the table is BEHAVIOUR and a means of test exists, MANUAL otherwise; lowered by `test_limit`).
    Returns a dict: total Counter; unattributed Counter[table]; unregistered [tables]; unreachable [tables]; dialect[code][area], machine[code][area]
    Counter; entries[dialect code or '*'] Counter of entries (state = the weakest fact, ceiling = the lowest); means_missing [machine names]."""
    fl, unreachable = facts(conn)
    info = tables_info(conn)
    layer_dialects = defaultdict(list)
    for r in conn.execute("SELECT dl.layer_id, d.code FROM dialect_layer dl JOIN dialect d ON d.id = dl.dialect_id"):
        layer_dialects[r[0]].append(r[1])
    dialect_code = {r[0]: r[1] for r in conn.execute("SELECT id, code FROM dialect")}
    machine_code = {r[0]: r[1] for r in conn.execute("SELECT id, name FROM machine")}
    means = {}
    if "test_means" in _cols(conn, "machine"):
        means = {r[0]: r[1] for r in conn.execute("SELECT id, test_means FROM machine")}
    limits = defaultdict(dict)                       # machine id -> {table or area: ceiling}
    if _has(conn, "test_limit"):
        has_entry = "entry_id" in _cols(conn, "test_limit")          # a limit can name one entry (the facts that hang on it follow)
        for r in conn.execute("SELECT machine_id, table_name, area, ceiling%s FROM test_limit" % (", entry_id" if has_entry else "")):
            k = r[1] or (("area:" + r[2]) if r[2] else "entry:%s" % r[4])
            limits[r[0]][k] = r[3]
    limited_entries = {int(k[6:]) for lm in limits.values() for k in lm if k.startswith("entry:")}
    dialect_machines = defaultdict(set)
    for r in conn.execute("SELECT md.machine_id, d.code FROM machine_dialect md JOIN dialect d ON d.id = md.dialect_id"):
        dialect_machines[r[1]].add(r[0])
    fw_machines = defaultdict(set)
    try:
        for r in conn.execute("SELECT firmware_id, machine_id FROM v_machine_module WHERE firmware_id IS NOT NULL"):
            fw_machines[r[0]].add(r[1])
    except sqlite3.OperationalError:
        pass
    if "machine_id" in _cols(conn, "firmware"):
        for r in conn.execute("SELECT id, machine_id FROM firmware WHERE machine_id IS NOT NULL"):
            fw_machines[r[0]].add(r[1])

    def ceiling(table, machines, entry=None):
        """Ceiling of a table for a system hosted by these machines: the best of the machines that can test."""
        area, nature = info.get(table, (UNREGISTERED, "BEHAVIOUR"))
        if nature != "BEHAVIOUR":
            return "MANUAL"
        rank = {"INFERRED": 0, "MANUAL": 1, "TESTED": 2}
        name = {0: "INFERRED", 1: "MANUAL", 2: "TESTED"}
        best = None
        for m in machines:                  # per machine: the lowest of the means of test, the limits of test_limit; the best of the machines
            lvl = 2 if _usable(means.get(m)) else 1
            for k in (table, "area:" + area, "entry:%s" % entry):
                if k in limits[m] and table != "test_limit":      # a test_limit row is never limited by test_limit
                    lvl = min(lvl, rank[limits[m][k]])
            best = lvl if best is None else max(best, lvl)
        return name[1 if best is None else best]

    hw_machines = defaultdict(set)          # hardware_module is reached the other way: machine_hardware_module.hardware_module_id
    if _has(conn, "machine_hardware_module"):
        for r in conn.execute("SELECT hardware_module_id, machine_id FROM machine_hardware_module"):
            hw_machines[r[0]].add(r[1])
    res = {"total": Counter(), "unattributed": Counter(), "unregistered": [], "unreachable": unreachable,
           "dialect": defaultdict(lambda: defaultdict(Counter)), "machine": defaultdict(lambda: defaultdict(Counter)),
           "entries": defaultdict(Counter), "entry_state": {}, "facts": len(fl),
           "means_missing": sorted(machine_code[m] for m in machine_code if means.get(m) is None) if "test_means" in _cols(conn, "machine") else None}
    entry_facts = defaultdict(list)
    entry_layer = {r[0]: r[1] for r in conn.execute("SELECT id, layer_id FROM entry")}
    res["unregistered"] = sorted({f["table"] for f in fl} - set(info))
    cache = {}
    srcs = set()                                    # rows with a source in fact_source
    if _has(conn, "fact_source"):
        for r in conn.execute("SELECT table_name, COALESCE(row_id, row_key) FROM fact_source"):
            srcs.add((r[0], r[1]))
    res["ready"] = defaultdict(lambda: defaultdict(lambda: [0, []]))          # (scope, system) -> area -> [count, first items]

    res["fact_ceiling"] = {}                         # (dialect code, table, row id) -> ceiling, to compare with v_fact_ceiling_dialect
    res["above"] = defaultdict(lambda: defaultdict(lambda: [0, []]))          # (scope, system) -> area -> [count, first items]

    def above(scope, code, area, f, st, ce):
        """A78: the evidence of a fact is higher than its ceiling (tested where only a manual reading is possible, manual where only an
        inference is): an anomaly to fix in the data, not progress."""
        if ORDER.get(st[0], -1) <= ORDER[ce]:
            return
        cell = res["above"][(scope, code)][area]
        cell[0] += 1
        if len(cell[1]) < 60:
            cell[1].append((f["table"], f["id"], f["entry"], st[0], ce))

    def ready(scope, code, area, f, st, ce):
        """A77: a fact is ready for the verification of the user when it has reached its ceiling (tested where a test is possible, read on a
        source where it is not) and is not verified; a manual fact needs a source; an inferred one is never listed by itself."""
        if st[1] or st[0] != ce or (st[0] == "MANUAL" and (f["table"], f["id"]) not in srcs):
            return
        cell = res["ready"][(scope, code)][area]
        cell[0] += 1
        if len(cell[1]) < 60:
            cell[1].append((f["table"], f["id"], f["entry"]))
    for f in fl:
        area = info.get(f["table"], (UNREGISTERED, ""))[0]
        st = (_state(f["evidence"]), 1 if f["verified"] else 0)
        if f["layer"] is not None or f["dialect"] is not None:
            codes = layer_dialects.get(f["layer"], []) if f["layer"] is not None else [dialect_code[f["dialect"]]]
            if not codes:
                res["unattributed"][f["table"] + " (layer without dialect)"] += 1
            ceils = []
            for code in codes:
                ck = (f["table"], code, f["entry"] if f["entry"] in limited_entries else None)
                if ck not in cache:
                    cache[ck] = ceiling(f["table"], dialect_machines.get(code, ()), f["entry"])
                key = st + (cache[ck],)
                res["dialect"][code][area][key] += 1
                res["fact_ceiling"][(code, f["table"], f["id"])] = cache[ck]
                ready("D", code, area, f, st, cache[ck])
                above("D", code, area, f, st, cache[ck])
                ceils.append(cache[ck])
            gc = "TESTED" if "TESTED" in ceils else "MANUAL"
        else:
            ms = set()
            if f["firmware"] is not None:
                ms |= fw_machines.get(f["firmware"], set())
            if f["machine"] is not None:
                ms.add(f["machine"])
            if not ms and f["hwmodule"] is not None:
                ms |= hw_machines.get(f["hwmodule"], set())
            if not ms:
                res["unattributed"][f["table"]] += 1
            gc = "MANUAL"
            for m in ms:
                ck = (f["table"], "m", m, f["entry"] if f["entry"] in limited_entries else None)
                if ck not in cache:
                    cache[ck] = ceiling(f["table"], [m], f["entry"])
                res["machine"][machine_code.get(m, str(m))][area][st + (cache[ck],)] += 1
                ready("M", machine_code.get(m, str(m)), area, f, st, cache[ck])
                above("M", machine_code.get(m, str(m)), area, f, st, cache[ck])
                if cache[ck] == "TESTED":
                    gc = "TESTED"
        res["total"][st + (gc,)] += 1
        if f["entry"] is not None:
            entry_facts[f["entry"]].append(st + (gc,))
    for eid, keys in entry_facts.items():          # the state of an entry: the weakest evidence of its facts; verified when all are
        worst = min(keys, key=lambda k: ORDER.get(k[0], -1))[0]
        ceil = min((k[2] for k in keys), key=lambda c: ORDER[c])
        st = (worst, 1 if all(k[1] for k in keys) else 0, ceil)
        res["entries"]["*"][st] += 1
        res["entry_state"][eid] = st
        for code in layer_dialects.get(entry_layer.get(eid), []):
            res["entries"][code][st] += 1
    res["total"] = +res["total"]
    return res


HEADER = ["date", "scope", "system", "area", "state", "verified", "ceiling", "count"]


def snapshot_rows(res, date):
    """Rows of the history file: date, scope (D dialect, M machine, E entries of a dialect, T total, U unattributed), system, area, state, verified,
    ceiling (the best state the fact can reach), count."""
    rows = []
    for scope, key in (("D", "dialect"), ("M", "machine")):
        for code, areas in sorted(res[key].items()):
            for area, cn in sorted(areas.items()):
                for (st, v, ce), n in sorted(cn.items()):
                    rows.append([date, scope, code, area, st, v, ce, n])
    for code, cn in sorted(res["entries"].items()):
        for (st, v, ce), n in sorted(cn.items()):
            rows.append([date, "E", code, "Entries", st, v, ce, n])
    for (st, v, ce), n in sorted(res["total"].items()):
        rows.append([date, "T", "all", "All facts", st, v, ce, n])
    for t, n in sorted(res["unattributed"].items()):
        rows.append([date, "U", t, "Unattributed", "", "", "", n])
    return rows


def write_snapshot(conn, path, date=None):
    """Add the snapshot of today to the history file; the rows of the same date are replaced (the last build of the day wins)."""
    date = date or datetime.date.today().isoformat()
    res = compute(conn)
    old = []
    try:
        with open(path, newline="", encoding="utf-8") as fh:
            rd = csv.reader(fh)
            next(rd, None)
            old = [r for r in rd if r and r[0] != date]
    except FileNotFoundError:
        pass
    with open(path + ".new", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(HEADER)
        wr.writerows(old)
        wr.writerows(snapshot_rows(res, date))
    os.replace(path + ".new", path)
    return res


if __name__ == "__main__":
    c = sqlite3.connect(sys.argv[1])
    r = compute(c)
    print("facts", r["facts"], "total", sorted(r["total"].items()))
    print("tables with no path:", r["unreachable"])
    print("unregistered:", r["unregistered"])
    print("unattributed:", dict(r["unattributed"]), "=", sum(r["unattributed"].values()))
    print("entries", sum(r["entries"]["*"].values()), sorted(r["entries"]["*"].items()))
    print("machines without test_means:", r["means_missing"])
