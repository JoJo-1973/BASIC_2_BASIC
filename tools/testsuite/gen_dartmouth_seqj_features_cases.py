"""Appends to tests/dartmouth/tests.json the DTSS-Win cases of the suite seqJ, area 4 (message of the chat Dartmouth 2026-12-30-2350):
one small program per question of the table feature (table feature_kind, 36 kinds), for the layers 200001-200005. DTSS-Win runs the compiler of
February 1965: its answer holds for the layer of that compiler; for the other layers the row stays at the ceiling the manuals allow. The two kinds
that have no row in any Dartmouth layer (LINE_MAX_CHARS, LINE_MAX_TOKENS) are answered by the line-length cases. Block `Z-seqjfeat`, ids `L<n> ...`.
Each case lists the kinds it answers in the field `features` (the codes of feature_kind). Each case is an observation: expected = what DTSS-Win prints.

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.

  python tools/testsuite/gen_dartmouth_seqj_features_cases.py --dry
  python tools/testsuite/gen_dartmouth_seqj_features_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-seqjfeat"
SRC = "Request of the chat Dartmouth, message 2026-12-30-2350 (suite seqJ, area 4: features); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints]"

CASES = []   # (what, features, lines, extra)


def add(what, features, body, **extra):
    lines = []
    for i, b in enumerate(body):
        lines.append(b if b[:1].isdigit() else "%d %s" % (10 * (i + 1), b))
    if not any(l.split(" ", 1)[1:2] == ["END"] for l in lines):
        lines.append("%d END" % (10 * len(lines) + 10))
    CASES.append((what, features, lines, extra))


# lines and statements
add("line number 0", ["LINE_NUMBERS"], ["0 PRINT 7", "99999 END"])
add("line number 1", ["LINE_NUMBERS"], ["1 PRINT 7", "99999 END"])
add("line number 99998 and END 99999", ["LINE_NUMBERS"], ["99998 PRINT 7", "99999 END"])
add("two statements on a line, colon", ["MULTIPLE_STATEMENTS", "STATEMENT_SEPARATOR"], ["PRINT 1 : PRINT 2"])
add("two statements on a line, semicolon", ["MULTIPLE_STATEMENTS", "STATEMENT_SEPARATOR"], ["PRINT 1 ; PRINT 2"])
add("two statements on a line, ampersand", ["MULTIPLE_STATEMENTS", "STATEMENT_SEPARATOR"], ["PRINT 1 & PRINT 2"])
add("two statements on a line, double colon", ["MULTIPLE_STATEMENTS", "STATEMENT_SEPARATOR"], ["PRINT 1 :: PRINT 2"])
add("assignment without LET", ["LET"], ["A = 5", "PRINT A"])
# truth
add("a relation as a value", ["TRUE_VALUE", "FALSE_VALUE"], ["LET X = (1 = 1)", "LET Y = (1 = 2)", "PRINT X; Y"])
add("a relation in PRINT", ["TRUE_VALUE", "FALSE_VALUE"], ["PRINT 1 = 1", "PRINT 1 = 2"])
add("a number as a condition", ["TRUTH_TEST"], ["IF 1 THEN 40", "PRINT 0", "STOP", "PRINT 1"])
add("a variable as a condition", ["TRUTH_TEST"], ["LET X = 3", "IF X THEN 50", "PRINT 0", "STOP", "PRINT 1"])
# conversions and arrays
add("a subscript that is not an integer", ["INTEGER_CONVERSION"], ["DIM A(5)", "LET A(2.7) = 9", "PRINT A(2); A(3)"])
add("a negative subscript that is not an integer", ["INTEGER_CONVERSION"], ["DIM A(5)", "LET A(1.5) = 4", "PRINT A(1); A(2); A(-1.5)"])
add("INT of positive and negative numbers", ["INTEGER_CONVERSION"], ["PRINT INT(2.7); INT(-2.7); INT(-.5); INT(.5)"])
add("array without DIM, subscript 10", ["DIM_REQUIREMENT", "ARRAY_BASE"], ["LET A(10) = 5", "PRINT A(10)"])
add("array without DIM, subscript 11", ["DIM_REQUIREMENT"], ["LET A(11) = 5", "PRINT A(11)"])
add("table without DIM, 10 by 10", ["DIM_REQUIREMENT"], ["LET B(10,10) = 5", "PRINT B(10,10)"])
add("table without DIM, 11 by 1", ["DIM_REQUIREMENT"], ["LET B(11,1) = 5", "PRINT B(11,1)"])
add("array with DIM beyond 10", ["DIM_REQUIREMENT"], ["DIM A(20)", "LET A(20) = 5", "PRINT A(20)"])
add("array element 0", ["ARRAY_BASE"], ["DIM A(5)", "LET A(0) = 5", "PRINT A(0)"])
add("array element 1", ["ARRAY_BASE"], ["DIM A(5)", "LET A(1) = 5", "PRINT A(1)"])
add("three subscripts", ["MAX_ARRAY_DIMENSIONS"], ["DIM A(2,2,2)", "LET A(1,1,1) = 5", "PRINT A(1,1,1)"])
add("two subscripts", ["MAX_ARRAY_DIMENSIONS"], ["DIM A(2,2)", "LET A(1,1) = 5", "PRINT A(1,1)"])
add("a string as an array", ["STRINGS_AS_ARRAYS", "STRING_STORAGE", "STRING_TERMINATOR"], ['LET A$ = "BASIC"', "PRINT A$"])
add("a type declaration", ["TYPE_DECLARATION"], ["DEFINT A", "PRINT 1"])
add("division of integers", ["DEFAULT_NUMERIC_TYPE", "MIXED_NUMERIC_MODES"], ["PRINT 7/2; 1/3; 2^30; 2^31"])
add("a loop counter and a subscript with fractions", ["DEFAULT_NUMERIC_TYPE"], ["FOR I = 1 TO 2 STEP .5", "PRINT I", "NEXT I"])
add("a scalar, a list and a table with the same letter", ["SHARED_NAME_SPACE"], ["DIM A(3), B(3,3)", "LET A = 1", "LET A(1) = 2", "PRINT A; A(1)"])
add("a list and a table with the same letter", ["SHARED_NAME_SPACE"], ["DIM A(3)", "DIM A(3,3)", "PRINT 1"])
add("a function and a variable with the same letter", ["SHARED_NAME_SPACE"], ["DEF FNA(X) = X + 1", "LET A = 5", "PRINT FNA(1); A"])
add("the parameter of a function is local", ["FORMAL_PARAMETER_SCOPE"], ["DEF FNA(X) = X * 2", "LET X = 5", "PRINT FNA(3); X"])
add("a function uses a variable of the program", ["FORMAL_PARAMETER_SCOPE"], ["LET X = 5", "DEF FNB(Y) = Y + X", "PRINT FNB(1)"])
# loops
add("FOR with the start beyond the limit", ["FOR_RUNS_ONCE"], ["FOR I = 5 TO 1", "PRINT I", "NEXT I", "PRINT 99"])
add("FOR with the start equal to the limit", ["FOR_RUNS_ONCE"], ["FOR I = 3 TO 3", "PRINT I", "NEXT I"])
add("FOR with a negative step and the start below the limit", ["FOR_RUNS_ONCE", "FOR_STEP"], ["FOR I = 1 TO 5 STEP -1", "PRINT I", "NEXT I", "PRINT 99"])
add("FOR with a negative step", ["FOR_STEP"], ["FOR I = 3 TO 1 STEP -1", "PRINT I", "NEXT I"])
add("FOR with a fractional step", ["FOR_STEP"], ["FOR I = 0 TO 1 STEP .25", "PRINT I", "NEXT I"])
add("FOR with a zero step and a jump out", ["FOR_STEP"], ["FOR I = 1 TO 3 STEP 0", "PRINT I", "IF I = 1 THEN 60", "NEXT I", "PRINT 99"])
add("the loop variable changed inside the loop", ["FOR_VARIABLE_CHANGEABLE"], ["FOR I = 1 TO 6", "PRINT I", "LET I = I + 1", "NEXT I"])
add("the limit changed inside the loop", ["FOR_LIMIT_EVALUATED"], ["LET N = 3", "FOR I = 1 TO N", "PRINT I", "LET N = 5", "NEXT I"])
add("the step changed inside the loop", ["FOR_LIMIT_EVALUATED"], ["LET S = 1", "FOR I = 1 TO 6 STEP S", "PRINT I", "LET S = 2", "NEXT I"])
add("the value of the variable after the loop", ["FOR_VALUE_AFTER_LOOP"], ["FOR I = 1 TO 3", "NEXT I", "PRINT I"])
add("the value after a loop with a step", ["FOR_VALUE_AFTER_LOOP"], ["FOR I = 1 TO 10 STEP 4", "NEXT I", "PRINT I"])
add("the value after a loop left by a jump", ["FOR_VALUE_AFTER_LOOP"], ["FOR I = 1 TO 10", "IF I = 3 THEN 50", "NEXT I", "GO TO 60", "PRINT I"])
add("NEXT of the outer loop with the inner one open", ["FOR_NESTING_CHECK"], ["FOR I = 1 TO 2", "FOR J = 1 TO 2", "PRINT I; J", "NEXT I"])
add("a second FOR on the variable of an open loop", ["FOR_REENTRY"], ["FOR I = 1 TO 2", "FOR I = 1 TO 2", "PRINT I", "NEXT I", "NEXT I"])
add("a loop left by a jump and entered again", ["FOR_REENTRY"], ["FOR I = 1 TO 3", "IF I = 2 THEN 50", "NEXT I", "LET K = K + 1", "IF K < 3 THEN 10", "PRINT I; K"])
# subroutines
add("a subroutine that calls another", ["GOSUB_NESTING"], ["GOSUB 40", "PRINT 3", "STOP", "GOSUB 70", "PRINT 2", "RETURN", "PRINT 1", "RETURN"])
add("a subroutine that calls itself three times", ["GOSUB_RECURSION", "GOSUB_NESTING"], ["LET N = 3", "GOSUB 40", "STOP", "PRINT N", "IF N = 0 THEN 80", "LET N = N - 1", "GOSUB 40", "PRINT N", "RETURN"])
# relations
for sign in ("<=", ">=", "<>", "=<", "=>", "><", "< =", "> =", "< >", "= <"):
    add("relation %s" % sign, ["RELATIONAL_COMPOUND", "RELATIONAL_REVERSED"], ["IF 1 %s 2 THEN 40" % sign, "PRINT 0", "STOP", "PRINT 1"])
# printing
add("print zones with numbers", ["TAB_ZONE_WIDTH"], ["PRINT 1, 2, 3, 4, 5, 6"])
add("print zones with labels", ["TAB_ZONE_WIDTH"], ['PRINT "A", "B", "C", "D", "E", "F"'])
add("print zones with long numbers", ["TAB_ZONE_WIDTH"], ["PRINT 123456, 123456, 123456, 123456, 123456, 123456"])
add("TAB in PRINT", ["VARIABLE_TAB_STOPS", "TAB_ZONE_WIDTH"], ['PRINT TAB(10); "X"'])
# line length (feature kinds without any row: LINE_MAX_CHARS, LINE_MAX_TOKENS)
for total in (60, 70, 72, 73, 74, 75, 76, 79):
    add("line of %d characters (PRINT of a label)" % total, ["LINE_MAX_CHARS"], ["%s" % ('10 PRINT "' + "X" * (total - 11) + '"'), "20 END"][:1])
for terms in (25, 30, 35):
    add("line of %d characters (sum of %d ones)" % (9 + 2 * terms - 1, terms), ["LINE_MAX_CHARS", "LINE_MAX_TOKENS"], ["10 PRINT " + "+".join("1" for _ in range(terms))])
for terms in (30, 35):
    add("line with a sum of %d variables" % terms, ["LINE_MAX_TOKENS"], ["10 PRINT " + "+".join("A" for _ in range(terms))])


def build():
    out = []
    for n, (what, features, lines, extra) in enumerate(CASES, 1):
        c = {"id": "L%d %s" % (n, what), "machines": ["3"], "lines": lines, "title": what,
             "description": "Feature question: %s (kinds %s)." % (what, ", ".join(features)) + OBS, "source": SRC, "covers": [], "features": features}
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
