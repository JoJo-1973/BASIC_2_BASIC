"""Reads the logs of the batch seqJ (tests/dartmouth/logs/batch/seqJ) and writes tables for the chat Dartmouth (read only on the database):
  python tools/testsuite/seqj_report.py examples   -> tests/dartmouth/logs/batch/seqJ/AREA1_examples.csv
Columns: example, layer, entry, title, program (Tnnn), expected (text of the row), observed (DTSS-Win), match (same / differs / no expected / no log)."""
import csv
import glob
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOGS = os.path.join(ROOT, "tests", "dartmouth", "logs")
BATCH = os.path.join(LOGS, "batch", "seqJ")


def key(lines):
    return "\n".join(x.replace("\u2191", "^") for x in lines)


def programs():
    P = json.load(open(os.path.join(ROOT, "tests", "dartmouth", "names.json"), encoding="utf-8"))["programs"]
    return {v: k for k, v in P.items()}


def read_log(name):
    """Text printed by the program: between the heading line and the TIME line; None when no log exists."""
    for p in [os.path.join(BATCH, "LOG_%s.TXT" % name), os.path.join(LOGS, "batch", "seqK", "LOG_%s.TXT" % name)] + glob.glob(os.path.join(LOGS, "LOG_%s.TXT" % name)):
        if os.path.exists(p):
            t = open(p, encoding="latin-1").read().replace("\r", "")
            m = re.search(r"\n%s\s+\d\d:\d\d\s+\w+ \d+, \d+\n(.*?)\s*TIME\s+\d+ SECS\." % re.escape(name), t, re.S)
            if m:
                return m.group(1)
            if "OVERFLOW  IN  0" in t.replace("OVERFLOW IN 0", "OVERFLOW  IN  0") or "OVERFLOW IN  0" in t:
                return "OVERFLOW IN 0 (repeated: the program loops, no TIME line)"
            body = re.sub(r"^OLD \w+\s*\nRUN\s*", "", t).strip()
            return body if body else "(no output: the compiler blocks, nothing after 90 s)"
    for p in glob.glob(os.path.join(LOGS, "LOG_*.TXT")):
        t = open(p, encoding="latin-1").read().replace("\r", "")
        m = re.search(r"\n%s\s+\d\d:\d\d\s+\w+ \d+, \d+\n(.*?)\s*TIME\s+\d+ SECS\." % re.escape(name), "\n" + t, re.S)
        if m:
            return m.group(1)
    return None


def norm(t):
    return re.sub(r"\s+", " ", (t or "").replace("\u2191", "^")).strip().upper()


def numbers(t):
    return [float(x) for x in re.findall(r"-?\d*\.?\d+(?:\s*E\s*[-+]?\d+)?", (t or "").replace(" E", "E"))]


def classify(obs, exp):
    """same: equal text; same values: same numbers, other layout; rejected: DTSS-Win prints an error message; differs: other."""
    if norm(obs) == norm(exp):
        return "same"
    if re.search(r"ILLEGAL|UNDEFINED|NOT IN CORRECT|OUT OF DATA|NO DATA|NOT MATCH|TOO MANY|TOO LONG|OVERFLOW|DIMENSION|SUBSCRIPT|INCORRECT", obs or ""):
        return "message"
    a, b = numbers(obs), numbers(exp)
    if a and len(a) == len(b) and all(abs(x - y) <= 1e-4 * max(1.0, abs(y)) for x, y in zip(a, b)):
        return "same values"
    return "differs"


def examples():
    c = sqlite3.connect("file:%s?mode=ro" % os.path.join(ROOT, "basic2basic.db").replace("\\", "/"), uri=True)
    import importlib.util
    spec = importlib.util.spec_from_file_location("g", os.path.join(ROOT, "tools", "testsuite", "gen_dartmouth_seqj_cases.py"))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    cases = g.build()
    byex = {}
    for k in cases:
        if k.get("example_id"):
            byex.setdefault(k["example_id"], []).append(k)
    rev = programs()
    rows = []
    for eid, layer, name, title, evid, code, exp in c.execute(
            "select e.id,n.layer_id,n.name,e.title,e.evidence,e.code,e.expected_result from example e join entry n on n.id=e.entry_id "
            "where n.layer_id between 200001 and 200005 and e.evidence!='TESTED' order by e.id"):
        for k in byex.get(eid, [{"lines": None}]):
            t = rev.get(key(k["lines"])) if k.get("lines") else None
            obs = read_log(t) if t else None
            if obs is None:
                status = "no log"
            elif not exp:
                status = "no expected"
            else:
                status = classify(obs, exp)
            rows.append([eid, layer, name, title, t or "", (exp or "").strip(), (obs or "").strip(), status, "as written" if "as written" in k.get("title", "") else ""])
    return rows


def gen(name):
    import importlib.util
    spec = importlib.util.spec_from_file_location("g_" + name, os.path.join(ROOT, "tools", "testsuite", "gen_dartmouth_seqj_%s_cases.py" % name))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    return g


def messages(obs):
    """Error messages in the observed text: the words in capitals of the lines that are not numbers."""
    out = []
    for line in (obs or "").split("\n"):
        for m in re.findall(r"[A-Z][A-Z\-]+(?:\s{1,2}[A-Z][A-Z\-]+)*", line.upper() if False else line):
            m = re.sub(r"\s+", " ", m).strip()
            if m not in ("IN", "OLD", "RUN") and not re.fullmatch(r"[A-Z]\d{2,4}|[A-Z]", m) and m not in out:
                out.append(m)
    return out


def cases_table(name, tagfield):
    rev = programs()
    rows = []
    for c in gen(name).build():
        t = rev.get(key(c["lines"]), "")
        obs = read_log(t) if t else None
        rows.append([c["title"], "; ".join(c[tagfield]), t, "; ".join(messages(obs)), ("<no log>" if obs is None else (obs or "(no output)")).strip().replace("\n", " | ")[:300], " / ".join(c["lines"])[:300]])
    return rows


def rows_report():
    """Per row of the database (entry_error: area 2; error rows with no entry_error: area 3): the cases that target it, the messages seen, the verdict."""
    c = sqlite3.connect("file:%s?mode=ro" % os.path.join(ROOT, "basic2basic.db").replace("\\", "/"), uri=True)
    rev = programs()
    cases = []
    for c0 in gen("errors").build():
        t = rev.get(key(c0["lines"]), "")
        obs = read_log(t) if t else None
        cases.append((c0, t, obs))
    msg = {(r[0], r[1]): r[2] for r in c.execute("select layer_id, code, message from error where layer_id between 200001 and 200005")}

    def verdict(code, op, layer):
        hit = [(c0, t, o) for c0, t, o in cases if "%s/%s" % (code, op) in c0["errors"]]
        want = msg.get((layer, code)) or ""
        seen, ok, inst = [], False, False
        for c0, t, o in hit:
            ms = messages(o)
            seen += [m for m in ms if m not in seen]
            if want and norm(want) in norm(o):
                ok = True
            if o is not None and "ILLEGAL INSTRUCTION" in o:
                inst = True
        if not hit:
            return "no case", "", ",".join(t for _, t, _ in hit)
        v = "message as in the database" if ok else ("DTSS-Win does not have the statement (ILLEGAL INSTRUCTION)" if inst else ("other message" if seen else "no message"))
        return v, "; ".join(seen), ",".join(t for _, t, _ in hit)
    out = []
    for lay, name, eid, code, cause, ev in c.execute("select n.layer_id, n.name, er.id, er.error_code, er.cause, er.evidence from entry_error er join entry n on n.id=er.entry_id "
                                                    "where n.layer_id between 200001 and 200005 order by n.layer_id, n.id, er.position"):
        v, seen, progs = verdict(code, name, lay)
        out.append(["entry_error", lay, name, code, msg.get((lay, code), ""), progs, seen, v])
    for lay, eid, code, op, ev in c.execute("select e.layer_id, e.id, e.code, e.operation, e.evidence from error e where e.layer_id between 200001 and 200005 and not exists "
                                           "(select 1 from entry_error er join entry n on n.id=er.entry_id where n.layer_id=e.layer_id and er.error_code=e.code) order by 1, 3"):
        if op != "ADD":
            out.append(["error", lay, "", code, msg.get((lay, code), ""), "", "", "%s row: not provoked" % op])
            continue
        v, seen, progs = verdict(code, "ADD", lay)
        out.append(["error", lay, "", code, msg.get((lay, code), ""), progs, seen, v])
    path = os.path.join(BATCH, "AREA2_3_rows.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kind", "layer", "entry", "error_code", "message_in_db", "programs", "messages_seen", "verdict"])
        w.writerows(out)
    from collections import Counter
    print(Counter((r[0], r[1], r[7]) for r in out))


def main(argv):
    if argv and argv[0] == "rows":
        rows_report()
        return 0
    if argv and argv[0] in ("errors", "features"):
        name, tag = ("errors", "errors") if argv[0] == "errors" else ("features", "features")
        rows = cases_table(name, tag)
        out = os.path.join(BATCH, "AREA2_3_errors.csv" if name == "errors" else "AREA4_features.csv")
        with open(out, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["case", tag, "program", "messages", "observed", "program text"])
            w.writerows(rows)
        print(len(rows), "cases,", sum(1 for r in rows if "<no log>" in r[4]), "without log ->", out)
        return 0
    if argv and argv[0] == "examples":
        rows = examples()
        out = os.path.join(BATCH, "AREA1_examples.csv")
        with open(out, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["example", "layer", "entry", "title", "program", "expected", "observed", "match", "note"])
            w.writerows(rows)
        from collections import Counter
        print(Counter(r[7] for r in rows))
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
