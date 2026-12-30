"""Appends to tests/dartmouth/tests.json the DTSS-Win probes asked by the chat GE-235 (message 2026-12-30-0140, tests A-E; block `Z-ge235`,
ids `Y<n> <letter>: <what>`). They settle three fixes of the GE-235 emulator: the sign-magnitude split of a negative result (A, B, C),
overflow and underflow of negative operands (D) and the number of lines at which OLD prints PROGRAM NOT SAVED (E).
Test F of the message (what runs after a failed OLD) needs several programs in ONE DTSS-Win session: the small program here (case F) and the
301-line program T1051 are run in sessions by RUN_DTSS.ps1 (column `seq` of QUEUE.csv, folder DTSS-Win-work/seqF).

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.
Each case is an observation: the hypotheses of the GE-235 chat are emulator predictions (INFERRED), not expected values.

  python tools/testsuite/gen_dartmouth_ge235_cases.py --dry
  python tools/testsuite/gen_dartmouth_ge235_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-ge235"
SRC = "Request of the chat GE-235, message 2026-12-30-0140 (tests wanted on DTSS-Win); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints; the emulator hypothesis is only a prediction]"

CASES = []   # (letter, what, lines, extra)


def add(letter, what, lines, **extra):
    CASES.append((letter, what, lines, extra))


add("A", "sign-magnitude split of a negative result, four orders",
    ["10 LET X=1E-10", "20 LET Y=3", "30 PRINT X-Y;Y-X;-Y+X;-X-Y;X+Y", "40 PRINT -3+X;3-X;-3-X", "50 END"])
add("B", "same split with a larger gap",
    ["10 LET X=1E-5", "20 PRINT 3-X;-3+X;3+X;-3-X;100-X;-100+X", "30 END"])
add("C", "exact negative powers of two",
    ["10 PRINT -4-4;-8+0;-0.5-0.5;-1-1;-2*4;-8/2;-16/2;-0.25-0.25;-1E1-6", "20 END"])
for what, body in [("-5E76-5E76", "PRINT -5E76-5E76"), ("-5E76+(-5E76)", "PRINT -5E76+(-5E76)"), ("-1E40*1E40", "PRINT -1E40*1E40"),
                   ("1E40*(-1E40)", "PRINT 1E40*(-1E40)"), ("-1E40/1E-40", "PRINT -1E40/1E-40"), ("-1E-38*1E-38", "PRINT -1E-38*1E-38")]:
    add("D", "negative overflow or underflow " + what, ["10 " + body, "20 END"])
for n in (250, 260, 270, 280, 290, 299, 300, 301):
    add("E", "%d lines of PRINT 1 and END (threshold of PROGRAM NOT SAVED)" % n,
        ["%d PRINT 1" % (10 * (i + 1)) for i in range(n)] + ["%d END" % (10 * n + 10)])
add("E", "250 lines of very short text and END (lines or characters?)",
    ["%d REM" % (10 * (i + 1)) for i in range(250)] + ["2510 END"])
add("E", "250 lines of 80 characters and END (lines or characters?)",
    [("%d REM " % (10 * (i + 1))).ljust(80, "X") for i in range(250)] + ["2510 END"])

add("F", "small program for the sessions of probe F (OLD small, RUN, OLD 301 lines, RUN)", ["10 PRINT 7", "20 END"])


# line length against number of lines (T1053: 250 lines of 80 characters are saved by OLD, RUN prints nothing)
def reml(n, width, fill="X"):
    return [("%d REM " % (10 * (i + 1))).ljust(width, fill) for i in range(n)] + ["%d END" % (10 * n + 10)]


for n, w in [(50, 80), (100, 80), (150, 80), (200, 80), (240, 80), (250, 40), (250, 60), (250, 70)]:
    add("G", "%d lines of %d characters (REM) and END" % (n, w), reml(n, w))
add("G", "250 lines of 80 characters made of words and spaces (REM) and END",
    [("%d REM " % (10 * (i + 1)) + "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG " * 3).ljust(80)[:80].rstrip() for i in range(250)] + ["2510 END"])
add("G", "100 lines of 80 characters (LET) and END",
    [("%d LET A = 1" % (10 * (i + 1))).ljust(60) + "+1" * 9 + "+1" for i in range(100)] + ["1010 END"])


# tests G1-G4 of the message 2026-12-30-1040 (open points of the emulator run)
add("G1", "integers near 2^30", ["10 PRINT 32768*32768-1;32768*32768-2;32768*32768-3;32768*32768+1;32768*32768+2;32768*32768+3;32767*32768-1", "20 END"])
add("G2", "tiny quotients", ["10 PRINT 1E-38/1E38;1E-38/1E30;1E-38/1E31;1E-38/1E32;1E-38/1E33", "20 END"])
add("G2", "tiny quotient with the constant 1E39", ["10 PRINT 1E-30/1E39", "20 END"])
add("G2", "EXP of large negative arguments, steps of 5", ["10 PRINT EXP(-160);EXP(-165);EXP(-170);EXP(-175);EXP(-180)", "20 END"])
add("G3", "a tiny quotient used in formulas", ["10 LET X=1E-38/1E38", "20 PRINT X;X+1;X*2;X*1E38", "30 END"])
add("G3", "a tiny quotient tested against zero", ["10 LET X=1E-38/1E38", "20 IF X = 0 THEN 50", '30 PRINT "NONZERO"', "40 GOTO 60", '50 PRINT "ZERO"', "60 END"])
add("G4", "PRINT of a label then INPUT, answer 5", ['10 PRINT "A"', "20 INPUT X", "30 PRINT X", "40 END"], inputs=["5"])
add("G4", "PRINT of a label with semicolon then INPUT, answer 5", ['10 PRINT "A";', "20 INPUT X", "30 PRINT X", "40 END"], inputs=["5"])


# G1 again: the single program with seven items gave ILLEGAL FORMULA IN 10 (T1106); one value per program
for what, e in [("32768*32768-1", "32768*32768-1"), ("32768*32768-2", "32768*32768-2"), ("32768*32768-3", "32768*32768-3"),
                ("32768*32768+1", "32768*32768+1"), ("32768*32768+2", "32768*32768+2"), ("32768*32768+3", "32768*32768+3"),
                ("32767*32768-1", "32767*32768-1"), ("32768*32768-1 and -2 and -3 with variables", None)]:
    if e:
        add("G1", "one value: " + what, ["10 PRINT " + e, "20 END"])
    else:
        add("G1", what, ["10 LET A=32768*32768", "20 PRINT A-1;A-2;A-3", "30 PRINT A+1;A+2;A+3", "40 END"])


# programs of the chat GE-235 archived in tests/dartmouth/ge235/ (INDEX.csv: status "queued for DTSS-Win")
GE235_INPUTS = {"G03": ["5", "7"]}
_idx = os.path.join(ROOT, "tests", "dartmouth", "ge235", "INDEX.csv")
if os.path.exists(_idx):
    import csv
    for _r in csv.DictReader(open(_idx, encoding="ascii", newline="")):
        if _r["status"] == "queued for DTSS-Win":
            _lines = [l.rstrip("\r\n") for l in open(os.path.join(ROOT, "tests", "dartmouth", "ge235", _r["file"]), encoding="ascii") if l.strip()]
            _g = _r["file"][:3]
            add(_g, _r["purpose"], _lines, **({"inputs": GE235_INPUTS[_g]} if _g in GE235_INPUTS else {}))


def build():
    out = []
    for n, (letter, what, lines, extra) in enumerate(CASES, 1):
        c = {"id": "Y%d %s: %s" % (n, letter, what), "machines": ["3"], "lines": lines, "title": "%s: %s" % (letter, what),
             "description": "GE-235 probe %s: %s." % (letter, what) + OBS, "source": SRC, "covers": []}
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
