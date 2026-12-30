"""COMX-35: one Emma case per example of data/sources/comx35/coverage_examples.csv (work order of comx35, 2026-12-26 19:40).
Machine by layer: core on the bare COMX-35 PAL (V1.03), DOS and expansion box on the box, V1.04 on the HSDC machine, F&M on the F&M preset
(box ROM 3.20, prompt OK), Superboard on its preset (starts in BASIC, no command A). The screen shot is the result; the text of the screen is read back into the CSV
(emma_result). Ids XE<example_id>: written at the end of tests.json, the generator keeps nothing else of its own."""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
CSV = os.path.join(ROOT, "data", "sources", "comx35", "coverage_examples.csv")
T = "MC6845|1870|COMX|VIS"
LAYERS = {"COMX35_V100_core": ("B28-ex-core", {"base": "bare_pal", "shot_title": T}, 25),
          "COMX35_DOS_layer": ("B28-ex-dos", {}, 45),
          "COMX35_EXPBOX_layer": ("B28-ex-box", {}, 40),
          "COMX35_V104_layer": ("B28-ex-hsdc", {"base": "hsdc", "shot_title": T}, 40),
          "COMX35_FM_V200_layer": ("B28-ex-fm", {"base": "fm_eprom", "shot_title": T}, 40),
          "COMX35_SUPERBOARD_layer": ("B28-ex-sb", {"base": "superboard", "shot_title": T}, 40)}


def keys(layer, code):
    lines = [l for l in code.replace("\r", "").split("\n") if l.strip()]
    numbered = any(re.match(r"\s*\d", l) for l in lines)
    out = []
    if layer in ("COMX35_V100_core", "COMX35_FM_V200_layer", "COMX35_SUPERBOARD_layer"):
        out += ["CPOS(0,0):CLS"]
    if numbered:
        out.append("NEW")
    out += lines
    if numbered and not any(l.strip().upper() == "RUN" for l in lines):
        out.append("RUN")
    return out


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8", newline="")))
    cases, skipped = [], []
    for r in rows:
        if r["layer"] not in LAYERS:
            continue
        block, ex, wait = LAYERS[r["layer"]]
        k = keys(r["layer"], r["code"])
        if any(x != x.upper() for x in k):
            skipped.append(r["example_id"])
            continue
        c = {"id": "XE%s %s: %s" % (r["example_id"], r["entry"], r["title"]), "machines": ["box"], "block": block, "title": "Example %s: %s" % (r["example_id"], r["entry"]),
             "description": "Example %s of the entry %s (%s). Expected: %s [observation: screenshot; no printer]" % (r["example_id"], r["entry"], r["title"], (r["expected_result"] or "none written")[:160]),
             "raw_keys": k, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []}
        c.update(ex)
        cases.append(c)
    print("%d cases, skipped (lowercase): %s" % (len(cases), skipped))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not str(c.get("block", "")).startswith("B28-ex-")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
