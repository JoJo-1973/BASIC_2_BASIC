"""Appends to tests/dartmouth/tests.json the DTSS-Win cases of the suite seqJ asked by the chat Dartmouth (message 2026-12-30-2350), area 1:
the examples of the layers 200001-200005 (table example) that are not TESTED yet (block `Z-seqj`, ids `J<n> ex<example id>: <title>`).
The code of each example is run as written (the arrow of exponentiation becomes ^, text in upper case). Corrections for DTSS-Win: a program without line numbers is numbered, the data deck of a Card BASIC example becomes DATA lines,
the examples with INPUT get answers (INPUTS). Examples still not runnable are listed by --dry (line longer than 79 characters, characters outside ASCII).
The database is read only (basic2basic.db); the generator writes only tests.json. Each case is an observation: expected = what DTSS-Win prints.

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.

  python tools/testsuite/gen_dartmouth_seqj_cases.py --dry
  python tools/testsuite/gen_dartmouth_seqj_cases.py
"""
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
DB = os.path.join(ROOT, "basic2basic.db")
BLOCK = "Z-seqj"
SRC = "Request of the chat Dartmouth, message 2026-12-30-2350 (suite seqJ, area 1: examples); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints; the text expected by the example is compared afterwards]"
LAYERS = {200001: "1st edition", 200002: "2nd edition", 200003: "3rd edition", 200004: "4th edition", 200005: "Card BASIC"}


def examples():
    c = sqlite3.connect("file:%s?mode=ro" % DB.replace("\\", "/"), uri=True)
    return c.execute("select e.id,n.layer_id,n.name,e.title,e.evidence,e.code from example e join entry n on n.id=e.entry_id "
                     "where n.layer_id between 200001 and 200005 and e.evidence!='TESTED' order by e.id").fetchall()


INPUTS = {599: ["3", "4"], 643: ["ANNA"], 649: ["YES"], 650: ["2"]}   # answers typed for the examples with INPUT (the example gives none)


def convert(code):
    """Returns (lines, reason): lines is None when the example cannot be run as written.
    Corrections to make the program syntactically correct for DTSS-Win: a program with no line numbers is numbered 10, 20, ...;
    the unnumbered lines after the numbered ones are the data deck (Card BASIC): each becomes a DATA statement numbered just under END."""
    raw = [l.strip() for l in (code or "").replace("\r", "").split("\n") if l.strip()]
    if not raw:
        return None, "no code"
    numbered = [bool(re.match(r"\d+\s", l)) for l in raw]
    if not any(numbered):
        raw = ["%d %s" % (10 * (i + 1), l) for i, l in enumerate(raw)]
        numbered = [True] * len(raw)
    prog = [l for l, n in zip(raw, numbered) if n]
    deck = [l for l, n in zip(raw, numbered) if not n]
    if deck:
        end = [i for i, l in enumerate(prog) if re.match(r"\d+\s+END\b", l)]
        if not end:
            return None, "data deck without END"
        endno = int(prog[end[-1]].split()[0])
        used = {int(l.split()[0]) for l in prog}
        nums = [x for x in range(endno - 1, 0, -1) if x not in used][:len(deck)][::-1]
        if len(nums) < len(deck):
            return None, "no free line numbers for the data deck"
        prog = prog[:end[-1]] + ["%d DATA %s" % (n, d) for n, d in zip(nums, deck)] + prog[end[-1]:]
    lines = [l.replace("\u2191", "^").upper() for l in prog]
    if any(ord(ch) > 126 for l in lines for ch in l):
        return None, "non-ASCII character"
    if any(len(l) > 79 for l in lines):
        return None, "line longer than 79 characters"
    return lines, ""


def build(skipped=None):
    out = []
    for eid, layer, name, title, evid, code in examples():
        lines, why = convert(code)
        if lines is None:
            if skipped is not None:
                skipped.append((eid, layer, name, title, why))
            continue
        what = "%s, %s: %s" % (LAYERS[layer], name, title)
        c = {"id": "", "machines": ["3"], "lines": lines, "title": "ex%d %s" % (eid, what),
             "description": "Example %d of the database (%s, entry %s, evidence %s): %s." % (eid, LAYERS[layer], name, evid, title) + OBS,
             "source": SRC, "covers": [], "example_id": eid}
        if eid in INPUTS:
            c["inputs"] = INPUTS[eid]
        if not any(re.match(r"\d+\s+END\b", l) for l in lines):
            c["no_end"] = True
        out.append(c)
    # example 528 is the manual's example on purpose without line numbers (chat Dartmouth, 2026-12-31): also run as written
    for eid, layer, name, title, evid, code in examples():
        if eid == 528:
            raw = [l.strip().upper() for l in code.replace("\r", "").split("\n") if l.strip()]
            out.append({"id": "", "machines": ["3"], "lines": raw, "title": "ex528 %s, %s: %s, as written (no line numbers)" % (LAYERS[layer], name, title),
                        "description": "Example 528 as written in the manual, without line numbers: the row says DTSS-Win rejects it with ILLEGAL NUMBER." + OBS,
                        "source": SRC, "covers": [], "example_id": 528})
    for n, c in enumerate(out, 1):
        c["id"] = "J%d %s" % (n, c["title"])
    return out


def key(c):
    return "\n".join(x.replace("\u2191", "^") for x in c["lines"])


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    cases = [c for c in cases if c.get("block") != BLOCK]
    seen = {key(c) for c in cases}
    new, dup, skipped = [], 0, []
    for c in build(skipped):
        k = key(c)
        if k in seen:
            dup += 1
            continue
        seen.add(k)
        c["block"] = BLOCK
        new.append(c)
    print("%d cases built, %d already in tests.json (same program), %d to add, %d examples not runnable as written" % (len(new) + dup, dup, len(new), len(skipped)))
    for s in skipped:
        print("  skipped example %d (%s, %s: %s): %s" % (s[0], LAYERS[s[1]], s[2], s[3], s[4]))
    if "--dry" in argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(cases + new, indent=1, ensure_ascii=False) + "\n")
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
