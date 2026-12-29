"""Checks the references to sources written in the free texts of the database (read-only).

Target form (user decision 2026-12-27, rule A26 made deterministic): in a free text a reference is ONLY
    [N] LOCATOR              e.g.  "text. [3] p. 52; sec. 4.2; Fig. 7"
where [N] is the number of the source in the block of ids of the system (source id = block + N, as build_site.py
resolves it) and LOCATOR is built from closed lists:
    LOCATOR  := PART ("; " PART)*
    PART     := "p. " PAGE | "pp. " PAGE "-" PAGE | LABELPART | "@ $" HEX ["-$" HEX]
    LABELPART:= one of  ch.  sec.  App.  Tab.  Fig.  Pt.  Sh.  Col.  Fn.  Ex.  Ln.   followed by " " LABEL ["-" LABEL]
    PAGE     := digits | roman numerals | letter "-" digits    (no "p." inside, no words)
    LABEL    := letters/digits with dots (4.2, A.2, B)
The locator maps one to one onto the columns `page` (the PAGE of the p./pp. part) and `location` (the other parts joined
by "; ") of fact_source. No source name, no section in words ("Manual A.2", "the manual gives") in a text.

    python tools/refs.py [--db basic2basic.db]           summary per table and column
    python tools/refs.py --list BAD|NAMED|NOSRC|NOLOC [N]      examples
    python tools/refs.py --blocks                        fact_source rows whose source is in another block than the row
    python tools/refs.py --emit                          candidate fact_source rows (TSV) of the correct references
"""
import re
import sqlite3
import sys
import os

TEXT_COLUMNS = {"notes", "description", "cause", "action", "difference_notes", "expected_result", "question", "effect",
                "hw_effect", "answer", "source_note", "text", "title", "original_syntax", "name"}
LABEL = r"[A-Za-z0-9]+(?:\.[A-Za-z0-9]+)*"
PAGE = r"(?:\d+[A-Za-z]?|[ivxlcIVXLC]+|[A-Z]-\d+)"
PART = (rf"(?:pp\. {PAGE}-{PAGE}|p\. {PAGE}"
        rf"|(?:ch|sec|App|Tab|Fig|Pt|Sh|Col|Fn|Ex|Ln)\. {LABEL}(?:-{LABEL})?"
        r"|@ \$[0-9A-Fa-f]+(?:-\$[0-9A-Fa-f]+)?)")
REF = re.compile(rf"(?<!\[)\[(\d{{1,6}})\](?!\])(?: ({PART}(?:; {PART})*))?")
ANYREF = re.compile(r"(?<!\[)\[(\d{1,6})\](?!\])")
# what follows a reference and is an attempt at a locator that the grammar does not accept
NEAR = re.compile(r"\[\d{1,6}\][,;]?\s*(?:p{1,2}\b|page|pages|sect?\b|section|ch\b|chap|chapter|appendix|app\b|table|tab\b|fig\b|figure|line|§)", re.I)
NAMED = re.compile(r"\b(?:[Mm]anual|[Dd]atasheet|[Ll]isting|[Bb]ulletin|[Ss]tandard)\s+(?:[A-Z]\.\d|\d|gives|states|says|shows|writes|calls)"
                   r"|\b(?:the|The|this|This)\s+(?:[A-Z]\w+\s+){0,3}[Mm]anual\s+(?:gives|states|says|shows|writes|calls)")


def block(row_id):
    return 0 if row_id < 100000 else row_id // 100000 * 100000

CHAIN = (("layer_id", "layer"), ("dialect_id", "dialect"), ("machine_id", "machine"), ("firmware_id", "firmware"),
         ("entry_id", "entry"), ("form_id", "form"), ("parameter_id", "parameter"), ("config_id", "config"), ("keyword_id", "keyword"), ("firmware_command_id", "command"), ("variable_kind_id", "variable_kind"), ("parent_id", "node"))


def make_resolver(conn):
    """Returns f(table_columns, row_dict_values) -> block of the sources a text of the row refers to (None if unknown).
    The system of a row comes from its layer (dialect), machine, firmware, or the entry / form / parameter it belongs
    to; the row id only when no link gives it (ids of a system are in its block). Not from a small id: 1 and 2 are
    the ids of the first two systems, whose sources do not follow the block of the row."""
    # The block of the sources comes from the column source_block of machine / dialect (NULL = block of the id).
    col = {}
    for tab in ("dialect", "machine"):
        try:
            col[tab] = dict(conn.execute("SELECT id, source_block FROM " + tab))
        except sqlite3.OperationalError:
            col[tab] = None
    def blk_of(tab, ident, code):
        if col[tab] is not None and col[tab].get(ident) is not None:
            return col[tab][ident]
        return ident // 100000 * 100000
    dcode = {i: c for i, c in conn.execute("SELECT id, code FROM dialect")}
    mcode = {i: c for i, c in conn.execute("SELECT id, code FROM machine")}
    def dblk(i): return blk_of("dialect", i, dcode[i])
    layer = {}
    for lid, did in conn.execute("SELECT layer_id, dialect_id FROM dialect_layer ORDER BY dialect_id DESC"):
        layer[lid] = dblk(did)
    def one(sql):
        try:
            return dict(conn.execute(sql).fetchall())
        except sqlite3.OperationalError:
            return {}
    maps = {"layer": layer, "dialect": {i: dblk(i) for i in dcode},
            "machine": {i: blk_of('machine', i, c) for i, c in mcode.items()},
            "firmware": {i: blk_of("machine", m, mcode.get(m, "")) for i, m in one("SELECT id, machine_id FROM firmware").items() if m},
            "entry": {i: layer.get(l) for i, l in one("SELECT id, layer_id FROM entry").items()}}
    form_entry = one("SELECT id, entry_id FROM syntax_form")
    maps["form"] = {i: maps["entry"].get(e) for i, e in form_entry.items()}
    maps["parameter"] = {i: maps["form"].get(f) for i, f in one("SELECT id, form_id FROM parameter").items()}
    maps["command"] = {i: maps["firmware"].get(fw) for i, fw in one("SELECT id, firmware_id FROM firmware_command").items()}
    maps["node"] = {}                                   # syntax_node: the command (or form) of the root of its tree
    parent = one("SELECT id, parent_id FROM syntax_node")
    own = {}
    for i, fc, fm in conn.execute("SELECT id, firmware_command_id, form_id FROM syntax_node") if "syntax_node" in {r[0] for r in conn.execute("SELECT name FROM sqlite_master")} else []:
        own[i] = maps["command"].get(fc) if fc is not None else (maps["form"].get(fm) if fm is not None else None)
    for i in parent:
        j, n = i, 0
        while j is not None and own.get(j) is None and n < 50:
            j, n = parent.get(j), n + 1
        maps["node"][i] = own.get(j) if j is not None else None
    maps["keyword"] = {i: layer.get(l) for i, l in one("SELECT id, layer_id FROM keyword").items()}
    maps["variable_kind"] = {i: layer.get(l) for i, l in one("SELECT id, layer_id FROM variable_kind").items()}
    maps["config"] = {i: layer.get(l) for i, l in one("SELECT id, layer_id FROM editor_config").items()}

    def resolve(links, rid):
        for col, kind in CHAIN:
            v = links.get(col)
            if v is not None and maps[kind].get(v) is not None:
                return maps[kind][v]
        return rid // 100000 * 100000 if rid >= 100000 else None
    return resolve


def text_tables(conn):
    out = []
    for (t,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY 1"):
        cols = list(conn.execute(f'PRAGMA table_info("{t}")'))
        names = [c[1] for c in cols]
        if "id" in names:
            ts = [c[1] for c in cols if c[1] in TEXT_COLUMNS and c[2].upper() == "TEXT"]
            owner = [c for c, _ in CHAIN if c in names and not (c == "parent_id" and t != "syntax_node")]
            if ts:
                out.append((t, ts, owner))
    return out


def split_locator(loc):
    """Locator -> (page, location) of fact_source: the p./pp. part is the page, the other parts joined by '; ' the location."""
    page, rest = None, []
    for part in loc.split("; "):
        if part.startswith("pp. "):
            page = page or part[4:]
        elif part.startswith("p. "):
            page = page or part[3:]
        else:
            rest.append(part)
    return page, ("; ".join(rest) or None)


def derive_fact_source(conn):
    """Build step (user decision 2026-12-27): every correct '[N] LOCATOR' in a free text of a row of a table listed in
    fact_source becomes a fact_source row (INSERT OR IGNORE). Returns (rows read, rows new)."""
    sql = conn.execute("SELECT sql FROM sqlite_master WHERE name = 'fact_source'").fetchone()
    if not sql:
        return 0, 0
    m = re.search(r"table_name\s+TEXT\s+NOT NULL CHECK \(table_name IN \((.*?)\)\)", sql[0], re.S)
    listed = set(re.findall(r"'(\w+)'", m.group(1))) if m else set()
    sources = {r[0] for r in conn.execute("SELECT id FROM source")}
    before = conn.execute("SELECT count(*) FROM fact_source").fetchone()[0]
    seen = 0
    resolve = make_resolver(conn)
    for t, cols, owner in text_tables(conn):
        if t not in listed:
            continue
        sel = f'SELECT id, {", ".join(owner) if owner else "NULL"}, {", ".join(cols)} FROM "{t}"'
        for rid, *rest in conn.execute(sel).fetchall():
            if rid is None:
                continue
            n = max(len(owner), 1)
            vals = rest[n:]
            base = resolve(dict(zip(owner, rest[:n])), rid)
            if base is None:
                continue
            for v in vals:
                if not isinstance(v, str):
                    continue
                for r in REF.finditer(v):
                    if not r.group(2):
                        continue
                    sid = base + int(r.group(1))
                    if sid not in sources:
                        continue
                    page, loc = split_locator(r.group(2))
                    seen += 1
                    conn.execute("INSERT OR IGNORE INTO fact_source (table_name, row_id, source_id, page, location) VALUES (?,?,?,?,?)",
                                 (t, rid, sid, page, loc))
    conn.commit()
    return seen, conn.execute("SELECT count(*) FROM fact_source").fetchone()[0] - before


def scan(conn):
    sources = {r[0] for r in conn.execute("SELECT id FROM source")}
    facts = set()
    try:
        for t, rid, key, sid, page, loc in conn.execute("SELECT table_name, row_id, row_key, source_id, page, location FROM fact_source"):
            facts.add((t, rid, sid))
    except sqlite3.OperationalError:      # database built before fact_source existed
        pass
    res = []
    resolve = make_resolver(conn)
    for t, cols, owner in text_tables(conn):
        sel = f'SELECT id, {", ".join(owner) if owner else "NULL"}, {", ".join(cols)} FROM "{t}"'
        for rid, *rest in conn.execute(sel):
            if rid is None:
                continue
            n = max(len(owner), 1)
            vals = rest[n:]
            base = resolve(dict(zip(owner, rest[:n])), rid)
            if base is None:
                continue
            for col, v in zip(cols, vals):
                if not isinstance(v, str):
                    continue
                if NAMED.search(v):
                    res.append((t, rid, col, "NAMED", NAMED.search(v).group(0), v))
                for m in ANYREF.finditer(v):
                    ok = REF.match(v, m.start())
                    sid = base + int(m.group(1))
                    loc = ok.group(2) if ok else None
                    if sid not in sources:
                        res.append((t, rid, col, "NOSRC", m.group(0), v))
                    elif not loc and NEAR.match(v, m.start()):
                        res.append((t, rid, col, "BAD", v[m.start():m.start() + 40], v))
                    elif not loc:
                        res.append((t, rid, col, "NOLOC", m.group(0), v))
                    else:
                        res.append((t, rid, col, "OK" if (t, rid, sid) in facts else "OK_NOFACT", m.group(0) + " " + loc, v))
    return res


def check_blocks(conn):
    """fact_source rows whose source is in another block than the row it describes (the error of a generator that picks
    rows by an id range: v_fact_source_problem cannot see it)."""
    resolve = make_resolver(conn)
    bad = 0
    for t, cols, owner in text_tables(conn):
        rows = {rid: resolve(dict(zip(owner, rest[:max(len(owner), 1)])), rid)
                for rid, *rest in conn.execute(f'SELECT id, {", ".join(owner) if owner else "NULL"} FROM "{t}"')}
        for rid, sid in conn.execute("SELECT row_id, source_id FROM fact_source WHERE table_name = ?", (t,)):
            b = rows.get(rid)
            if b is not None and block(sid) != b:
                bad += 1
                if bad <= 40:
                    print(f"{t} {rid}: source {sid} is of block {block(sid)}, the row of block {b}")
    print("fact_source rows with a source of another block:", bad)


def main():
    args = sys.argv[1:]
    db = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "basic2basic.db")
    if "--db" in args:
        db = args[args.index("--db") + 1]
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    if "--blocks" in args:
        check_blocks(conn)
        return
    res = scan(conn)
    if "--list" in args:
        kind = args[args.index("--list") + 1]
        n = int(args[args.index("--list") + 2]) if len(args) > args.index("--list") + 2 else 20
        for r in [x for x in res if x[3] == kind][:n]:
            print(r[0], r[1], r[2], "|", r[4], "|", r[5][:140].replace("\n", " "))
        return
    if "--emit" in args:
        for t, rid, col, kind, tok, _ in res:
            if kind in ("OK", "OK_NOFACT"):
                print(t, rid, block(rid) + int(re.match(r"\[(\d+)\]", tok).group(1)), tok, sep="\t")
        return
    from collections import Counter
    c = Counter((t, k) for t, _, _, k, _, _ in res)
    kinds = ["OK", "OK_NOFACT", "NOLOC", "BAD", "NOSRC", "NAMED"]
    tot = Counter(k for _, _, _, k, _, _ in res)
    print("kind totals:", {k: tot.get(k, 0) for k in kinds})
    print("OK = grammar ok and a fact_source row exists for that row and source; OK_NOFACT = grammar ok, no fact_source row; NOLOC = [N] with no locator; "
          "BAD = locator outside the grammar; NOSRC = [N] is not a source of the block; NAMED = source named in words (heuristic)")
    tabs = sorted({t for t, _ in c})
    for t in tabs:
        print(f"  {t:28}", {k: c[(t, k)] for k in kinds if c.get((t, k))})


if __name__ == "__main__":
    main()
