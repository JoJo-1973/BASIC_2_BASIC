"""BASIC 2 BASIC - data source for the lineage (genealogy of all BASIC dialects).

Generates data/lineage.sql:   python data/lineage.py

Reads the exports of the taxonomy chat in data/sources/lineage/ (UTF-8, delimiter
";", header row, cross references by code). Those files belong to the taxonomy
chat: correct them there, not here. Files and tables:
    lineage_family.csv        lineage_family
    lineage_node.csv          lineage_node (dialect_code: code of the linked dialect; name_basis)
    party.csv                 party
    lineage_node_party.csv    lineage_node_party
    lineage_edge.csv          lineage_edge
    lineage_relation.csv      lineage_relation
    lineage_group.csv         lineage_group
    lineage_group_member.csv  lineage_group_member
    lineage_reserve.csv       lineage_reserve
    lineage_reserve_node.csv  lineage_reserve_node
    sources.csv               source (rows with ids 900001+; optional)
    lineage_node_source.csv   lineage_node_source (optional)
    lineage_edge_source.csv   lineage_edge_source (optional)

Ids are assigned here in file order (these tables are written by this generator
only, so they need no id blocks). A node linked to a documented dialect gets its
dialect_id from dialect.code (the build stops if the code matches no dialect), so
data/lineage.sql is loaded after the dialects (see build_database.py). If the folder is missing, an empty data/lineage.sql is
written and the database is built without the lineage.
"""

import csv
import os
import sys

FOLDER = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(FOLDER, "sources", "lineage")
SOURCE_ID = 900000                 # id of the first source row written by this generator
TARGET = os.path.join(FOLDER, "lineage.sql")

STATUS = {"VERIFIED", "UNVERIFIED", "DOUBT"}
LEVEL = {"DIALECT", "VERSION", "EXTENSION", "STANDARD"}
NAME_BASIS = {"MANUAL", "BANNER", "COMMON_USE", "ASSIGNED"}
FACT = {"EXISTENCE", "YEAR", "AUTHOR", "PRODUCER", "OTHER"}
PARTY_KIND = {"P_": "PERSON", "O_": "ORGANIZATION"}


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def row(table, values):
    return f"INSERT INTO {table} ({', '.join(values)}) VALUES ({', '.join(q(v) for v in values.values())});"


def read(name):
    with open(os.path.join(SOURCE, name), encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    # empty cells become None, text is trimmed
    return [{k.strip(): (v.strip() or None) if isinstance(v, str) else None for k, v in r.items()} for r in rows]


def read_optional(name):
    """Like read(), but a missing file means no rows (the source files are optional)."""
    return read(name) if os.path.exists(os.path.join(SOURCE, name)) else []


def integer(v, what):
    if v is None:
        return None
    try:
        return int(v)
    except ValueError:
        raise ValueError(f"{what}: '{v}' is not an integer")


class Ids:
    """code -> id, in order of appearance; refuses duplicates and unknown codes."""
    def __init__(self, what):
        self.what, self.ids = what, {}

    def add(self, code):
        if not code:
            raise ValueError(f"{self.what}: empty code")
        if code in self.ids:
            raise ValueError(f"{self.what}: duplicate code {code}")
        self.ids[code] = len(self.ids) + 1
        return self.ids[code]

    def __getitem__(self, code):
        if code not in self.ids:
            raise ValueError(f"{self.what}: unknown code {code}")
        return self.ids[code]


def check(value, allowed, what):
    if value not in allowed:
        raise ValueError(f"{what}: '{value}' not in {sorted(allowed)}")
    return value


def generate():
    out = ["-- " + "=" * 69,
           "--  BASIC 2 BASIC - lineage (genealogy of all BASIC dialects)",
           "--  GENERATED FILE from data/lineage.py and data/sources/lineage/*.csv:",
           "--  edit the CSV files (taxonomy chat) and regenerate.",
           "-- " + "=" * 69, "", "PRAGMA foreign_keys = ON;"]
    w = out.append
    if not os.path.isdir(SOURCE):
        w("-- data/sources/lineage/ not found: no lineage data.")
        return out, None

    w("BEGIN;")
    w("")
    counts = {}

    # families: parents first is not required, the parent is resolved after all codes are known
    families = read("lineage_family.csv")
    fam = Ids("lineage_family")
    for r in families:
        fam.add(r["code"])
    for r in families:
        w(row("lineage_family", dict(id=fam[r["code"]], code=r["code"], name=r["name"],
                                      parent_id=fam[r["parent_code"]] if r["parent_code"] else None,
                                      position=integer(r["position"], "lineage_family.position"),
                                      notes=r["notes"])))
    counts["families"] = len(families)
    w("")

    # nodes
    node = Ids("lineage_node")
    linked = []
    for r in read("lineage_node.csv"):
        status = check(r["status"], STATUS, f"lineage_node {r['code']} status")
        values = dict(id=node.add(r["code"]), code=r["code"], name=r["name"],
                      name_it=r["name_it"] if r["name_it"] != r["name"] else None,
                      level=check(r["level"], LEVEL, f"lineage_node {r['code']} level"),
                      family_id=fam[r["family_code"]],
                      year_from=integer(r["year_from"], f"lineage_node {r['code']} year_from"),
                      year_to=integer(r["year_to"], f"lineage_node {r['code']} year_to"),
                      year_text=r["year_text"], status=status,
                      verified_on=r["verified_on"] if status == "VERIFIED" else None,
                      source_note=r["source_note"], notes=r["notes"])
        values["name_basis"] = check(r["name_basis"], NAME_BASIS, f"lineage_node {r['code']} name_basis") if r["name_basis"] else None
        if r["dialect_code"]:
            linked.append((r["code"], r["dialect_code"]))
            values["dialect_id"] = None
        w(row("lineage_node", values))
    counts["nodes"] = len(node.ids)
    counts["linked to a dialect"] = len(linked)
    w("")

    # links to the documented dialects, by dialect.code: the build stops with a
    # clear message if a code matches no dialect
    w("CREATE TEMP TABLE lineage_link_check (node_code TEXT, found INTEGER);")
    w("CREATE TEMP TRIGGER tr_lineage_link_check BEFORE INSERT ON lineage_link_check WHEN NEW.found <> 1")
    w("BEGIN SELECT RAISE(ABORT, 'lineage: a node of lineage_node.csv names in dialect_code a dialect "
      "that is not in the database'); END;")
    for code, name in linked:
        w(f"INSERT INTO lineage_link_check VALUES ({q(code)}, (SELECT COUNT(*) FROM dialect WHERE code = {q(name)}));")
        w(f"UPDATE lineage_node SET dialect_id = (SELECT id FROM dialect WHERE code = {q(name)}) WHERE code = {q(code)};")
    w("DROP TABLE lineage_link_check;")
    w("")

    # parties
    party = Ids("party")
    for r in read("party.csv"):
        kind = r.get("kind") or PARTY_KIND.get((r["code"] or "")[:2])
        w(row("party", dict(id=party.add(r["code"]), code=r["code"], name=r["name"],
                            kind=check(kind, set(PARTY_KIND.values()), f"party {r['code']} kind"),
                            notes=r.get("notes"))))
    counts["parties"] = len(party.ids)
    w("")

    n = 0
    for r in read("lineage_node_party.csv"):
        w(row("lineage_node_party", dict(node_id=node[r["node_code"]], party_id=party[r["party_code"]],
                                         role=check(r["role"], {"PRODUCER", "DEVELOPER"}, "lineage_node_party role"),
                                         position=integer(r["position"], "lineage_node_party.position") or 1,
                                         notes=r["notes"])))
        n += 1
    counts["node parties"] = n
    w("")

    # descent edges: checked here for cycles too, so the error names the codes
    children = {}
    n = 0
    for r in read("lineage_edge.csv"):
        p, c = node[r["parent_code"]], node[r["child_code"]]
        stack, seen = [p], set()
        while stack:                      # is the child already an ancestor of the parent?
            x = stack.pop()
            if x == c:
                raise ValueError(f"lineage_edge {r['parent_code']} -> {r['child_code']} closes a cycle")
            if x not in seen:
                seen.add(x)
                stack.extend(children.get(x, ()))
        children.setdefault(c, []).append(p)
        w(row("lineage_edge", dict(parent_id=p, child_id=c, kind=r["kind"] or "DESCENT",
                                   status=check(r["status"], STATUS, "lineage_edge status"), notes=r["notes"])))
        n += 1
    counts["edges"] = n
    w("")

    n = 0
    for r in read("lineage_relation.csv"):
        n += 1
        w(row("lineage_relation", dict(id=n, node_a_id=node[r["node_a_code"]], node_b_id=node[r["node_b_code"]],
                                       kind=r["kind"], status=check(r["status"], STATUS, "lineage_relation status"),
                                       notes=r["notes"])))
    counts["relations"] = n
    w("")

    group = Ids("lineage_group")
    for r in read("lineage_group.csv"):
        w(row("lineage_group", dict(id=group.add(r["code"]), code=r["code"], name=r["name"],
                                    description=r["description"])))
    n = 0
    for r in read("lineage_group_member.csv"):
        w(row("lineage_group_member", dict(group_id=group[r["group_code"]], node_id=node[r["node_code"]],
                                           status=check(r["status"], STATUS, "lineage_group_member status"),
                                           notes=r["notes"])))
        n += 1
    counts["groups"] = len(group.ids)
    counts["group members"] = n
    w("")

    reserve = Ids("lineage_reserve")
    for r in read("lineage_reserve.csv"):
        w(row("lineage_reserve", dict(id=reserve.add(r["number"]), number=integer(r["number"], "lineage_reserve.number"),
                                      text=r["text"], resolved=integer(r["resolved"], "lineage_reserve.resolved") or 0,
                                      notes=r.get("notes"))))
    n = 0
    for r in read("lineage_reserve_node.csv"):
        w(row("lineage_reserve_node", dict(reserve_id=reserve[r["reserve_number"]], node_id=node[r["node_code"]])))
        n += 1
    counts["reserves"] = len(reserve.ids)
    counts["reserve nodes"] = n
    # structured sources per fact (C9): sources.csv rows get ids SOURCE_ID+1... in file order,
    # unless existing_source_id names a source already in the database (no new row)
    src = {}
    n = 0
    for r in read_optional("sources.csv"):
        code = r["code"]
        if not code:
            raise ValueError("sources.csv: empty code")
        if code in src:
            raise ValueError(f"sources.csv: duplicate code {code}")
        existing = integer(r.get("existing_source_id"), f"source {code} existing_source_id")
        if existing is not None:
            src[code] = existing
            continue
        n += 1
        src[code] = SOURCE_ID + n
        w(row("source", dict(id=src[code], title=r["title"], author=r.get("author"), publisher=r.get("publisher"),
                             year=integer(r.get("year"), f"source {code} year"), kind=r.get("kind"),
                             url=r.get("url"), notes=r.get("notes"))))
    counts["new sources"] = n

    def source(code, what):
        if code not in src:
            raise ValueError(f"{what}: unknown source code {code}")
        return src[code]

    n = 0
    for r in read_optional("lineage_node_source.csv"):
        fact = check(r["fact"], FACT, "lineage_node_source fact")
        if fact == "OTHER" and not r["notes"]:
            raise ValueError(f"lineage_node_source {r['node_code']}: fact OTHER needs a note saying which fact")
        w(row("lineage_node_source", dict(node_id=node[r["node_code"]], source_id=source(r["source_code"], "lineage_node_source"),
                                          fact=fact, page=r.get("page"), location=r.get("location"), notes=r.get("notes"))))
        n += 1
    counts["node sources"] = n
    n = 0
    for r in read_optional("lineage_edge_source.csv"):
        w(row("lineage_edge_source", dict(parent_id=node[r["parent_code"]], child_id=node[r["child_code"]],
                                          source_id=source(r["source_code"], "lineage_edge_source"),
                                          page=r.get("page"), location=r.get("location"), notes=r.get("notes"))))
        n += 1
    counts["edge sources"] = n
    w("")
    w("COMMIT;")
    return out, counts


def main():
    out, counts = generate()
    with open(TARGET, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    if counts is None:
        print(f"{os.path.relpath(SOURCE, os.path.dirname(FOLDER))} not found: written an empty {os.path.basename(TARGET)}")
    else:
        print(f"written {os.path.basename(TARGET)}: " + ", ".join(f"{v} {k}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
