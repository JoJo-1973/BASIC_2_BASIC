"""Appends to tests/dartmouth/tests.json the observation programs asked by the chat Dartmouth (message 2026-12-30-0700, groups A-F;
block `Z-obs2`, ids `X<n> <group><k>: <what>`). Group A: what DTSS-Win accepts of the 3rd and 4th edition; B: errors of statements with no
error recorded; C: DIM bounds; D: non-integer subscripts; E: numbers around 2^30; F: EXP and underflow.
Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.
Each case is an observation: expected = what DTSS-Win prints; INPUT cases carry `inputs`.

  python tools/testsuite/gen_dartmouth_obs2_cases.py --dry
  python tools/testsuite/gen_dartmouth_obs2_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-obs2"
SRC = "Request of the chat Dartmouth, message 2026-12-30-0700 (groups A-F); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints; report every output line and whether the program runs on]"

CASES = []   # (label, what, lines, extra)


def add(label, what, lines, **extra):
    CASES.append((label, what, [l for l in lines], extra))


def n(*body, step=10):
    return ["%d %s" % (step * (i + 1), b) for i, b in enumerate(body)]


# Group A
add("A1", "INPUT, answer 5", ["5 REM ANSWER 5"] + n("INPUT X", "PRINT X", "END", step=10)[0:0] + ["10 INPUT X", "20 PRINT X", "30 END"], inputs=["5"])
add("A1", "INPUT, empty answer", ["5 REM EMPTY ANSWER", "10 INPUT X", "20 PRINT X", "30 END"], inputs=[""])
add("A2", "RESTORE", n("DATA 1,2", "READ A", "RESTORE", "READ B", "PRINT A;B", "END"))
add("A3", "MAT READ and MAT PRINT", n("DIM A(2,2)", "MAT READ A", "DATA 1,2,3,4,5,6,7,8,9", "MAT PRINT A", "END"))
add("A4", "MAT A=ZER", n("DIM A(2,2)", "MAT A=ZER", "MAT PRINT A;", "END"))
add("A5", "ON 2 GO TO", n("ON 2 GO TO 30,40", "PRINT 3", "PRINT 4", "END")[0:1] + ["30 PRINT 3", "40 PRINT 4", "50 END"])
add("A6", "TAB(5)", n("PRINT TAB(5);1", "END"))
add("A7", "RANDOMIZE", n("RANDOMIZE", "PRINT RND(1)", "END"))
add("A7", "RANDOM", n("RANDOM", "PRINT RND(1)", "END"))
add("A8", "CHANGE A$ TO A", n("CHANGE A$ TO A", "END"))
add("A9", "string variable A$", n('LET A$="X"', "PRINT A$", "END"))
add("A10", "DEF FNA with FNEND", n("DEF FNA(X)", "LET FNA=X*2", "FNEND", "PRINT FNA(2)", "END"))
add("A11", "apostrophe comment", n("PRINT 1 'COMMENT", "END"))
add("A12", "NUM", n("PRINT NUM", "END"))
add("A12", "COT(1)", n("PRINT COT(1)", "END"))
add("A13", "nested GOSUB", ["10 GOSUB 30", "20 END", "30 GOSUB 50", "40 RETURN", "50 RETURN"], no_end=True)
add("A14", "INT(-2.5)", n("PRINT INT(-2.5)", "END"))
# Group B
add("B1", "RESTORE with no DATA", n("RESTORE", "READ X", "END"))
add("B2", "out of data after RESTORE", n("DATA 1", "READ A", "RESTORE", "READ A", "READ A", "END"))
add("B3", "MAT PRINT of a matrix never dimensioned", n("MAT PRINT A", "END"))
add("B4", "MAT PRINT of a matrix never filled", n("DIM A(2,2)", "MAT PRINT A", "END"))
add("B5", "MAT PRINT of a list", n("DIM A(3)", "MAT PRINT A", "END"))
add("B6", "RESTORE with an argument", n("DATA 1", "RESTORE 30", "READ A", "END"))
# Group C
add("C1", "DIM A(512,1)", n("DIM A(512,1)", "LET A(512,1)=7", "PRINT A(512,1);A(0,1);A(0,0)", "END"))
add("C2", "DIM A(600,1)", n("DIM A(600,1)", "LET A(600,1)=7", "PRINT A(600,1);A(0,1);A(0,0)", "END"))
add("C2", "DIM A(1000,1)", n("DIM A(1000,1)", "LET A(1000,1)=7", "PRINT A(1000,1);A(0,1);A(0,0)", "END"))
add("C3", "DIM A(1,512)", n("DIM A(1,512)", "LET A(1,512)=7", "PRINT A(1,512);A(2,0);A(1,0)", "END"))
add("C4", "DIM A(511,511)", n("DIM A(511,511)", "PRINT 1", "END"))
add("C4", "DIM A(600,600)", n("DIM A(600,600)", "PRINT 1", "END"))
# Group D
add("D1", "non-integer subscript, DIM A(5)", n("DIM A(5)", "LET A(5)=1", "LET A(6)=2", "LET I=5.7", "PRINT A(I);A(5.2);A(5.5)", "END"))
add("D1", "non-integer subscript, DIM A(10), keys 5 6 7", n("DIM A(10)", "LET A(5)=1", "LET A(6)=2", "LET A(7)=3", "LET I=5.7", "PRINT A(I);A(5.2);A(5.5)", "END"))
add("D2", "non-integer and negative subscripts", n("DIM A(10)", "FOR I=0 TO 10", "LET A(I)=I", "NEXT I", "PRINT A(2.9);A(3.1);A(-.5);A(10.9)", "END"))
# Group E
add("E1", "products around 2^30", n("PRINT 32768*32768-1", "PRINT 32768*32768", "PRINT 32768*32768+1", "END"))
add("E2", "a constant of ten digits", n("LET X=1073741823", "PRINT X", "END"))
add("E3", "2^30", n("LET X=2^30", "PRINT X;X-1;X+1", "END"))
add("E4", "sums and powers near 2^30", n("PRINT 999999999+1", "PRINT 999999999*2", "PRINT 2^31", "END"))
# Group F
add("F1", "EXP from 86 to 90", n("FOR X=86 TO 90 STEP .5", "PRINT X;EXP(X)", "NEXT X", "END"))
add("F2", "EXP from 174 to 178", n("FOR X=174 TO 178 STEP .5", "PRINT X;EXP(X)", "NEXT X", "END"))
add("F3", "EXP of large negative arguments", n("PRINT EXP(-88);EXP(-89);EXP(-90);EXP(-100);EXP(-170)", "END"))
add("F4", "products and quotients near underflow", n("PRINT 1E-38*1E-38;1E-39*1E-39;1E-38*.1;1E-70/1E10;1E-38/1E38", "END"))
add("F5", "powers of 1E-38", n("LET X=1E-38", "PRINT X;X*X;X*X*X", "END"))


def build():
    out = []
    for i, (label, what, lines, extra) in enumerate(CASES, 1):
        c = {"id": "X%d %s: %s" % (i, label, what), "machines": ["3"], "lines": lines, "title": "%s: %s" % (label, what),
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
