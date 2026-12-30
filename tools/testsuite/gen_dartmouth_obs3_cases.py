"""Appends to tests/dartmouth/tests.json the observation programs asked by the chat Dartmouth (message 2026-12-30-0700, groups A-F;
block `Z-obs2`, ids `X<n> <group><k>: <what>`). Group A: what DTSS-Win accepts of the 3rd and 4th edition; B: errors of statements with no
error recorded; C: DIM bounds; D: non-integer subscripts; E: numbers around 2^30; F: EXP and underflow.
Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.
Each case is an observation: expected = what DTSS-Win prints; INPUT cases carry `inputs`.

  python tools/testsuite/gen_dartmouth_obs3_cases.py --dry
  python tools/testsuite/gen_dartmouth_obs3_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-obs3"
SRC = "Request of the chat Dartmouth, message 2026-12-30-2000 (open observations); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints; report every output line and whether the program runs on]"

CASES = []   # (label, what, lines, extra)


def add(label, what, lines, **extra):
    CASES.append((label, what, [l for l in lines], extra))


def n(*body, step=10):
    return ["%d %s" % (step * (i + 1), b) for i, b in enumerate(body)]


# DG: EXP near the limits
for k, a in enumerate(["176.6", "176.8", "177", "177.2"], 1):
    add("DG%d" % k, "EXP(%s)" % a, n("PRINT EXP(%s)" % a, "END"))
for k, a in enumerate(["-169", "-170", "-171", "-172"], 5):
    add("DG%d" % k, "EXP(%s)" % a, n("PRINT EXP(%s)" % a, "END"))
add("DG9", "EXP from 176 to 178 step .1", n("FOR X=176 TO 178 STEP .1", "PRINT X;EXP(X)", "NEXT X", "END"))
add("DG10", "EXP from -169 to -172 step -.25", n("FOR X=-169 TO -172 STEP -.25", "PRINT X;EXP(X)", "NEXT X", "END"))
# DH: integers near 2^30
for k, e in enumerate(["32768*32768-2", "32768*32768-1", "32768*32768+0", "32768*32768+1", "32768*32768+2"], 1):
    add("DH%d" % k, e, n("PRINT " + e, "END"))
add("DH6", "46341*23170", n("PRINT 46341*23170", "END"))
add("DH7", "1073741822+1", n("PRINT 1073741822+1", "END"))
add("DH8", "1073741823+1", n("PRINT 1073741823+1", "END"))
add("DH9", "variables near 2^30", n("LET X=1073741822", "LET Y=X+1", "PRINT Y;Y+1;Y+2", "END"))
# DH again with computed values: a constant of ten digits gives OVERFLOW IN 0 (T1134-T1136)
add("DH7b", "(32768*32768-2)+1 through a variable", n("LET X=32768*32768-2", "PRINT X+1", "END"))
add("DH8b", "(32768*32768-1)+1 through a variable", n("LET X=32768*32768-1", "PRINT X+1", "END"))
add("DH9b", "variables near 2^30 built by a product", n("LET X=32768*32768-2", "LET Y=X+1", "PRINT Y;Y+1;Y+2", "END"))
# DI: tiny products and quotients
add("DI1", "1E-38*.1", n("PRINT 1E-38*.1", "END"))
add("DI2", ".1*1E-38", n("PRINT .1*1E-38", "END"))
add("DI3", "1E-38/10", n("PRINT 1E-38/10", "END"))
add("DI4", "tiny variable", n("LET X=1E-38", "LET Y=X*.1", "PRINT Y;Y*10;Y+X", "END"))
add("DI5", "tiny quotient and products", n("PRINT 1E-38/1E38", "PRINT 1E-38*1E-1", "PRINT -1E-38*.1", "END"))


def build():
    out = []
    for i, (label, what, lines, extra) in enumerate(CASES, 1):
        c = {"id": "W%d %s: %s" % (i, label, what), "machines": ["3"], "lines": lines, "title": "%s: %s" % (label, what),
             "description": "Observation %s: %s." % (label, what) + OBS, "source": SRC, "covers": []}
        c.update(extra)
        out.append(c)
    return out


def key(c):
    return "\n".join(x.replace("\u2191", "^") for x in c["lines"])


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    cases = [c for c in cases if c.get("block") != BLOCK]
    seen = {key(c) for c in cases}
    new, dup = [], 0
    for c in build():
        k = key(c)
        if k in seen:
            dup += 1
            continue
        seen.add(k)
        c["block"] = BLOCK
        new.append(c)
    print("%d cases built, %d already in tests.json (same program), %d to add" % (len(new) + dup, dup, len(new)))
    if "--dry" in argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(cases + new, indent=1, ensure_ascii=False) + "\n")
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
