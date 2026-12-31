"""Appends to tests/apple1/tests.json the observation cases asked by the chat Apple I (message 2026-12-31-1610, D-0547).

Block 1: COLOR in version D (3 cases, message 2026-12-30-2335).
Block 2: every example of data/apple1.py that has no expected result (the screen text is only an observation on POM1), one case
per distinct program, with the machines that have it. Cases carry "observe": true and the source "gaps: ...".
Idempotent: the cases whose source starts with "gaps:" are rebuilt on every run. Reads the data files; writes only tests.json.
Usage: python tools/testsuite/gen_apple1_gaps_cases.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import suite

RISKY = ("AUTO", "HIMEM=", "LOMEM=", "OFF")
TESTS = os.path.join(ROOT, "tests", "apple1", "tests.json")


def build():
    backend = suite.load_backend("apple1")
    ctx = suite.load_json(os.path.join(ROOT, "tests", "apple1", "examples_context.json"), {})
    keys = suite.load_json(os.path.join(ROOT, "tests", "apple1", "examples_keys.json"), {})
    cases = [
        {"id": "GCOL1", "machines": ["D"], "lines": ["PRINT COLOR"], "observe": True, "source": "gaps: COLOR in D, PRINT COLOR (apple1 2026-12-30-2335)"},
        {"id": "GCOL2", "machines": ["D"], "lines": ["A=COLOR", "PRINT A"], "observe": True, "source": "gaps: COLOR in D, A=COLOR then PRINT A"},
        {"id": "GCOL3", "machines": ["D"], "lines": ["10 PRINT COLOR", "RUN"], "observe": True, "source": "gaps: COLOR in D, in a program"},
    ]
    codes, groups = {}, {}
    for (machine, key), ex in suite.load_examples("apple1", backend).items():
        lines = [x for x in ex["code"].split("\n") if x.strip()]
        if lines and lines[-1].lstrip()[:1].isdigit():
            lines.append("RUN")
        prefix = codes.get(ctx.get(key), []) if key in ctx else []
        codes[key] = prefix + lines
        if ex.get("manual") and not ex.get("expected"):
            continue
        if keys.get(key):
            continue                      # needs a key press: not pasted
        if suite.parse_expected(ex.get("expected")) is not None:
            continue
        full = tuple(prefix + lines)
        g = groups.setdefault(full, {"machines": [], "keys": []})
        g["machines"].append(machine)
        g["keys"].append(key)
    for n, (full, g) in enumerate(sorted(groups.items(), key=lambda kv: kv[1]["keys"][0]), start=1):
        base = g["keys"][0].split(": ", 1)[-1]
        case = {"id": "GX%03d" % n, "machines": sorted(set(g["machines"])), "lines": list(full), "observe": True,
                "source": "gaps: example %s" % base}
        if any(l.startswith(RISKY) or "USR(" in l for l in full):   # changes HIMEM/LOMEM, enters AUTO, may leave BASIC: one file each
            case["reinit"] = True
        cases.append(case)
    return cases


def main():
    cases = build()
    old = json.load(open(TESTS, encoding="utf-8"))
    kept = [c for c in old if not str(c.get("source", "")).startswith("gaps:")]
    new = kept + cases
    tmp = TESTS + ".new"
    json.dump(new, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, TESTS)
    print("%d cases kept, %d gaps cases written (%d with examples)" % (len(kept), len(cases), len(cases) - 3))


if __name__ == "__main__":
    main()
