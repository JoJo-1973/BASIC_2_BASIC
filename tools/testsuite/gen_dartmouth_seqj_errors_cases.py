"""Appends to tests/dartmouth/tests.json the DTSS-Win cases of the suite seqJ, area 2 (message of the chat Dartmouth 2026-12-30-2350): a program
that provokes each error of the entries (table entry_error, layers 200001-200005). One program serves every row with the same error code and
operation in the several layers; the target rows are listed in the field `errors` as `<error_code>/<operation>`. Block `Z-seqjerr`, ids `K<n> ...`.
Where DTSS-Win has no such statement (MAT, ON...GO TO, CHANGE, DEF with several lines...) the program is still run: the message observed
(usually ILLEGAL INSTRUCTION) says the row cannot be reached on DTSS-Win. Each case is an observation: expected = what DTSS-Win prints.

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.

  python tools/testsuite/gen_dartmouth_seqj_errors_cases.py --dry
  python tools/testsuite/gen_dartmouth_seqj_errors_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-seqjerr"
SRC = "Request of the chat Dartmouth, message 2026-12-30-2350 (suite seqJ, area 2: errors of the entries); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints]"

CASES = []   # (what, errors, lines, extra)


def add(what, errors, body, **extra):
    """body: the statements; they are numbered 10, 20, ... and END is appended unless the case says no_end or the body has its own."""
    lines = []
    for i, b in enumerate(body):
        lines.append(b if b[:1].isdigit() else "%d %s" % (10 * (i + 1), b))
    if not extra.get("no_end") and not any(l.split(" ", 1)[1:2] == ["END"] for l in lines):
        lines.append("%d END" % (10 * len(lines) + 10))
    CASES.append((what, errors, lines, extra))


def data(n):
    out, k = [], 0
    while k < n:
        m = min(30, n - k)
        out.append("DATA " + ",".join("1" for _ in range(m)))
        k += m
    return out


# statements and formats
add("LET: the name on the left is a number", ["ILLEGAL_VARIABLE/LET"], ["LET 5 = 3"])
add("LET: the statement is incomplete", ["INCORRECT_FORMAT/LET"], ["LET X 3"])
add("LET: nothing after the equal sign", ["INCORRECT_FORMAT/LET"], ["LET X ="])
for n in (20, 60):
    add("PRINT: %d lines of 60-character labels" % n, ["TOO_MANY_LABELS/PRINT"], ['PRINT "%s"' % ("LABEL%d " % i).ljust(58, "X") for i in range(n)])
add("PRINT: open parenthesis", ["INCORRECT_FORMAT/PRINT"], ["PRINT ("])
add("PRINT: dangling operator", ["INCORRECT_FORMAT/PRINT"], ["PRINT 3 +"])
add("PRINT: two values without a separator", ["INCORRECT_FORMAT/PRINT"], ["PRINT 1 2"])
add("END: a statement after END", ["END_NOT_LAST/END"], ["PRINT 1", "END", "PRINT 2"])
add("END: the program has no END", ["NO_END/END"], ["PRINT 1"], no_end=True)
# loops
add("FOR: no TO", ["INCORRECT_FORMAT/FOR...TO...STEP"], ["FOR X = 1", "NEXT X"])
add("FOR: no limit after TO", ["INCORRECT_FORMAT/FOR...TO...STEP"], ["FOR X = 1 TO", "NEXT X"])
add("FOR: a number as the variable", ["INCORRECT_FORMAT/FOR...TO...STEP"], ["FOR 5 = 1 TO 3", "NEXT X"])
add("FOR: STEP with nothing after it", ["INCORRECT_FORMAT/FOR...TO...STEP"], ["FOR X = 1 TO 3 STEP", "NEXT X"])
for n in (26, 27, 30):
    add("FOR: %d loops one after the other" % n, ["TOO_MANY_LOOPS/FOR...TO...STEP"], sum([["FOR I = 1 TO 1", "NEXT I"] for _ in range(n)], []))
add("FOR: 14 loops inside each other", ["TOO_MANY_LOOPS/FOR...TO...STEP"], ["FOR %s = 1 TO 1" % ch for ch in "ABCDEFGHIJKLMN"] + ["NEXT %s" % ch for ch in "NMLKJIHGFEDCBA"])
add("FOR: no NEXT", ["FOR_WITHOUT_NEXT/FOR...TO...STEP"], ["FOR I = 1 TO 3", "PRINT I"])
add("NEXT: another variable", ["NOT_MATCH_WITH_FOR/NEXT"], ["FOR I = 1 TO 3", "NEXT J"])
add("NEXT: loops crossed", ["NOT_MATCH_WITH_FOR/NEXT"], ["FOR I = 1 TO 2", "FOR J = 1 TO 2", "NEXT I", "NEXT J"])
add("NEXT: no FOR", ["NOT_MATCH_WITH_FOR/NEXT"], ["NEXT I"])
add("NEXT: no variable", ["INCORRECT_FORMAT/NEXT"], ["FOR I = 1 TO 3", "NEXT"])
add("NEXT: a number as the variable", ["INCORRECT_FORMAT/NEXT"], ["FOR I = 1 TO 3", "NEXT 5"])
# jumps
add("GO TO: no line", ["INCORRECT_FORMAT/GO TO"], ["GO TO"])
add("GO TO: six digits", ["ILLEGAL_LINE_NUMBER/GO TO"], ["GO TO 100000"])
add("GO TO: a fraction", ["ILLEGAL_LINE_NUMBER/GO TO"], ["GO TO 1.5"])
add("GO TO: a line that does not exist", ["UNDEFINED_NUMBER/GO TO"], ["GO TO 99"])
add("IF: no relation", ["INCORRECT_FORMAT/IF...THEN"], ["IF X THEN 20"])
add("IF: no THEN", ["INCORRECT_FORMAT/IF...THEN"], ["IF X = 1 20"])
add("IF: six digits after THEN", ["ILLEGAL_LINE_NUMBER/IF...THEN"], ["IF 1 = 1 THEN 100000"])
add("IF: a line that does not exist", ["UNDEFINED_NUMBER/IF...THEN"], ["IF 1 = 1 THEN 99"])
add("GOSUB: no line", ["INCORRECT_FORMAT/GOSUB"], ["GOSUB"])
add("GOSUB: six digits", ["ILLEGAL_LINE_NUMBER/GOSUB"], ["GOSUB 100000"])
add("GOSUB: a line that does not exist", ["UNDEFINED_NUMBER/GOSUB"], ["GOSUB 99"])
add("RETURN: before any GOSUB", ["ILLEGAL_RETURN/RETURN", "RETURN_BEFORE_GOSUB/RETURN"], ["RETURN"])
add("GOSUB: a call that calls itself", ["GOSUB_TOO_DEEP/GOSUB"], ["GOSUB 10"])
add("GOSUB: nested 20 deep", ["GOSUB_TOO_DEEP/GOSUB"], ["GOSUB %d" % (10 * (i + 2)) for i in range(20)] + ["PRINT 1", "RETURN"][:0] + ["END"], no_end=True)
# functions, data
add("DEF: no argument", ["INCORRECT_FORMAT/DEF"], ["DEF FNA = 1"])
add("DEF: a number as the argument", ["ILLEGAL_VARIABLE/DEF"], ["DEF FNA(5) = 5"])
add("DEF: nested definition", ["NESTED_DEF/DEF"], ["DEF FNA(X)", "DEF FNB(Y) = Y", "FNEND"])
add("DEF: several lines with no FNEND", ["UNFINISHED_DEF/DEF"], ["DEF FNA(X)", "LET FNA = X"])
add("READ: no DATA in the program", ["NO_DATA/READ"], ["READ X"])
add("READ: a number as the variable", ["ILLEGAL_VARIABLE/READ"], ["READ 5", "DATA 1"])
add("READ: not enough data", ["OUT_OF_DATA/READ"], ["READ X, Y", "PRINT X, Y", "DATA 1"])
add("READ: a number where the data hold a string", ["NO_NUMERIC_DATA/READ"], ["READ X", 'DATA "A"'])
add("READ: a string where the data hold a number", ["NO_STRING_DATA/READ"], ["READ A$", "DATA 5"])
for n in (200, 201, 300):
    add("DATA: %d values" % n, ["TOO_MUCH_DATA/DATA"], data(n))
# arrays and matrices
add("DIM: 600 by 600", ["DIMENSION_TOO_LARGE/DIM"], ["DIM A(600,600)"])
add("DIM: several large arrays", ["CUT_PROGRAM_OR_DIMS/DIM"], ["DIM A(500,1), B(500,1), C(500,1), D(500,1), E(500,1)", "DIM F(500,1), G(500,1), H(500,1), I(500,1), J(500,1)"])
add("DIM: no size", ["INCORRECT_FORMAT/DIM"], ["DIM A"])
add("DIM: open parenthesis", ["INCORRECT_FORMAT/DIM"], ["DIM A("])
add("DIM: a number as the name", ["ILLEGAL_VARIABLE/DIM"], ["DIM 5(3)"])
add("DIM: a fraction as the size", ["ILLEGAL_LINE_NUMBER/DIM"], ["DIM A(1.5)"])
add("DIM: six digits as the size", ["ILLEGAL_LINE_NUMBER/DIM"], ["DIM A(100000)"])
add("MAT READ: no data left", ["OUT_OF_DATA/MAT READ"], ["DIM A(2,2)", "MAT READ A(2,2)"])
add("MAT READ: too large", ["DIMENSION_TOO_LARGE/MAT READ"], ["DIM A(100,100)", "MAT READ A(100,100)", "DATA 1"])
add("MAT: sum of matrices of different sizes", ["DIMENSION_ERROR/MAT"], ["DIM A(2,2), B(3,3), C(2,2)", "MAT C = A + B", "MAT PRINT C"])
add("MAT: inverse of a zero matrix", ["NEARLY_SINGULAR/MAT"], ["DIM A(2,2), B(2,2)", "MAT A = ZER", "MAT B = INV(A)", "MAT PRINT B"])
add("MAT: the result is a factor", ["ILLEGAL_MAT_MULTIPLE/MAT"], ["DIM A(2,2), B(2,2)", "MAT READ A, B", "MAT A = A * B", "DATA 1,2,3,4,5,6,7,8"])
add("MAT: transpose in place", ["ILLEGAL_MAT_TRANSPOSE/MAT"], ["DIM A(2,2)", "MAT READ A", "MAT A = TRN(A)", "DATA 1,2,3,4"])
add("MAT: a function that is not a MAT function", ["ILLEGAL_MAT_FUNCTION/MAT"], ["DIM A(2,2), B(2,2)", "MAT B = SIN(A)"])
add("MAT INPUT: a letter as an answer", ["INPUT_FORMAT/MAT INPUT"], ["DIM A(2)", "MAT INPUT A", "MAT PRINT A"], inputs=["ABC", "1,2"])
# arithmetic
add("power: 0 to a negative power", ["ZERO_NEGATIVE_POWER/\u2191"], ["PRINT 0^(-1)"])
add("power: negative base, fractional exponent", ["ABS_RAISED_TO_POWER/\u2191"], ["PRINT (-8)^.5"])
add("division by zero", ["DIVISION_BY_ZERO//"], ["PRINT 1/0"])
add("SQR of a negative number", ["SQR_NEGATIVE/SQR"], ["PRINT SQR(-4)"])
add("LOG of a negative number", ["LOG_NEGATIVE/LOG"], ["PRINT LOG(-1)"])
add("LOG of zero", ["LOG_ZERO/LOG"], ["PRINT LOG(0)"])
add("EXP too large", ["EXP_TOO_LARGE/EXP"], ["PRINT EXP(1000)"])
# INPUT (answers typed after RUN)
add("INPUT: a number as the variable", ["ILLEGAL_VARIABLE/INPUT"], ["INPUT 5"])
add("INPUT: no variable", ["INCORRECT_FORMAT/INPUT"], ["INPUT"])
add("INPUT: a letter as the answer", ["INPUT_FORMAT/INPUT"], ["INPUT X", "PRINT X"], inputs=["ABC", "5"])
add("INPUT: fewer values than variables", ["NOT_ENOUGH_INPUT/INPUT"], ["INPUT X, Y", "PRINT X;Y"], inputs=["1", "2"])
add("INPUT: more values than variables", ["TOO_MUCH_INPUT/INPUT"], ["INPUT X", "PRINT X"], inputs=["1,2"])
add("ON...GO TO: the value is 0", ["ON_OUT_OF_RANGE/ON...GO TO"], ["LET K = 0", "ON K GO TO 40, 50", "STOP", "PRINT 1", "PRINT 2"])
add("ON...GO TO: the value is beyond the lines", ["ON_OUT_OF_RANGE/ON...GO TO"], ["LET K = 5", "ON K GO TO 40, 50", "STOP", "PRINT 1", "PRINT 2"])
add("CHANGE: the two sides are not a string and a list", ["MISMATCHED_STRING/CHANGE...TO"], ["LET X = 1", "CHANGE X TO Y"])

# area 3: errors of the dialects that no entry uses (error rows of the layers 200001-200005 with no entry_error)
add("constant: ten digits", ["ILLEGAL_CONSTANT/ADD"], ["PRINT 1234567890"])
add("constant: two decimal points", ["ILLEGAL_CONSTANT/ADD"], ["PRINT 1.2.3"])
add("constant: exponent with no digits", ["ILLEGAL_CONSTANT/ADD"], ["PRINT 1E"])
add("formula: operator at the end", ["ILLEGAL_FORMULA/ADD"], ["PRINT 3 *"])
add("formula: missing parenthesis", ["ILLEGAL_FORMULA/ADD"], ["PRINT (1 + 2"])
add("formula: variable name of two letters", ["ILLEGAL_FORMULA/ADD"], ["LET AB = 1"])
add("formula: missing multiplication sign", ["ILLEGAL_FORMULA/ADD"], ["LET A = 2", "PRINT 3A"])
add("instruction: a word that is not a statement", ["ILLEGAL_INSTRUCTION/ADD"], ["FOO 3"])
add("instruction: RESTORE", ["ILLEGAL_INSTRUCTION/ADD"], ["RESTORE"])
add("relation: <<", ["ILLEGAL_RELATION/ADD"], ["IF 1 << 2 THEN 30", "PRINT 1"])
add("relation: =<", ["ILLEGAL_RELATION/ADD"], ["IF 1 =< 2 THEN 30", "PRINT 1"])
add("relation: no relation sign", ["ILLEGAL_RELATION/ADD"], ["IF 1 2 THEN 30", "PRINT 1"])
add("program of 240 lines (PRINT 1 and END)", ["PROGRAM_TOO_LONG/ADD"], ["PRINT 1"] * 239)
add("program of 241 lines (PRINT 1 and END)", ["PROGRAM_TOO_LONG/ADD"], ["PRINT 1"] * 240)
add("program of 245 lines (PRINT 1 and END)", ["PROGRAM_TOO_LONG/ADD"], ["PRINT 1"] * 244)
add("subscript: beyond DIM", ["SUBSCRIPT_ERROR/ADD"], ["DIM A(5)", "PRINT A(6)"])
add("subscript: beyond DIM, on the left", ["SUBSCRIPT_ERROR/ADD"], ["DIM A(5)", "LET A(6) = 1", "PRINT A(6)"])
add("subscript: beyond the default range", ["SUBSCRIPT_ERROR/ADD"], ["PRINT A(11)"])
add("subscript: zero", ["SUBSCRIPT_ERROR/ADD"], ["DIM A(5)", "PRINT A(0)"])
add("subscript: negative", ["SUBSCRIPT_ERROR/ADD"], ["DIM A(5)", "PRINT A(-1)"])
add("function: FNA never defined", ["UNDEFINED_FUNCTION/ADD"], ["PRINT FNA(1)"])
add("function: defined after its use", ["UNDEFINED_FUNCTION/ADD"], ["PRINT FNA(1)", "DEF FNA(X) = X + 1"])
add("overflow: 5.8E76 times 10", ["OVERFLOW/ADD"], ["PRINT 5.8E76 * 10"])
add("overflow: 1E40 times 1E40", ["OVERFLOW/ADD"], ["PRINT 1E40 * 1E40"])
add("underflow: 1E-70 times 1E-70", ["UNDERFLOW/ADD"], ["PRINT 1E-70 * 1E-70"])
add("underflow: 1E-38 divided by 1E38", ["UNDERFLOW/ADD"], ["PRINT 1E-38 / 1E38"])
add("character: at sign", ["ILLEGAL_CHARACTER/ADD"], ["PRINT @"])
add("character: number sign in a formula", ["ILLEGAL_CHARACTER/ADD"], ["LET X = 3 # 4"])
add("character: percent", ["ILLEGAL_CHARACTER/ADD"], ["PRINT 5 % 2"])
add("line reference: a letter after GO TO", ["ILLEGAL_LINE_REFERENCE/ADD"], ["GO TO X"])
add("line reference: a letter after GOSUB", ["ILLEGAL_LINE_REFERENCE/ADD"], ["GOSUB A"])
add("line reference: a letter after THEN", ["ILLEGAL_LINE_REFERENCE/ADD"], ["IF 1 = 1 THEN X"])
add("parentheses: 30 levels", ["TOO_COMPLICATED/ADD"], ["PRINT " + "(" * 30 + "1" + ")" * 30])
add("parentheses: 33 levels", ["TOO_COMPLICATED/ADD"], ["PRINT " + "(" * 33 + "1" + ")" * 33])
add("constants: 120 different decimals", ["TOO_MANY_CONSTANTS/ADD"], ["PRINT " + ";".join("%.2f" % (1.01 + i * 0.01 + 1) for i in range(j, j + 8)) for j in range(0, 120, 8)])
add("constants: 60 different decimals", ["TOO_MANY_CONSTANTS/ADD"], ["PRINT " + ";".join("%.2f" % (1.01 + i * 0.01 + 1) for i in range(j, j + 8)) for j in range(0, 56, 8)])
add("loop: FOR and NEXT with nothing between", ["USELESS_LOOP/ADD"], ["FOR I = 1 TO 10", "NEXT I"])
add("loop: a long empty loop", ["USELESS_LOOP/ADD"], ["FOR I = 1 TO 1000000", "NEXT I", "PRINT I"])
add("function: DEF with one argument, call with two", ["WRONG_ARGUMENTS/ADD"], ["DEF FNA(X) = X", "PRINT FNA(1, 2)"])
add("function: DEF with two arguments, call with one", ["WRONG_ARGUMENTS/ADD"], ["DEF FNA(X, Y) = X + Y", "PRINT FNA(1)"])
add("function: SIN with two arguments", ["WRONG_ARGUMENTS/ADD"], ["PRINT SIN(1, 2)"])
add("function: SIN with no argument", ["WRONG_ARGUMENTS/ADD"], ["PRINT SIN()"])
add("subscripts: two on a list", ["WRONG_SUBSCRIPTS/ADD"], ["DIM A(5)", "PRINT A(1, 2)"])
add("subscripts: one on a table", ["WRONG_SUBSCRIPTS/ADD"], ["DIM B(2,2)", "PRINT B(1)"])
add("room: arrays and a long program", ["OUT_OF_ROOM/ADD"], ["DIM A(500,1), B(500,1), C(500,1), D(500,1), E(500,1)"] + ["PRINT 1"] * 150)
add("loop: FOR nested 12 and 13 deep", ["FORS_TOO_DEEP/ADD"], ["FOR %s = 1 TO 1" % ch for ch in "ABCDEFGHIJKLM"] + ["NEXT %s" % ch for ch in "MLKJIHGFEDCBA"])
add("loop: FOR nested 13 deep plus a loop inside", ["FORS_TOO_DEEP/ADD"], ["FOR %s = 1 TO 1" % ch for ch in "ABCDEFGHIJKLM"] + ["FOR Z = 1 TO 1", "NEXT Z"] + ["NEXT %s" % ch for ch in "MLKJIHGFEDCBA"])
add("0^0 and 0/0 (SYSTEM ERROR has no known cause: tried only by chance)", ["SYSTEM_ERROR/ADD"], ["PRINT 0 ^ 0", "PRINT 0 / 0"])



def build():
    out = []
    for n, (what, errors, lines, extra) in enumerate(CASES, 1):
        c = {"id": "K%d %s" % (n, what), "machines": ["3"], "lines": lines, "title": what,
             "description": "Error of the entries: %s (rows %s)." % (what, ", ".join(errors)) + OBS, "source": SRC, "covers": [], "errors": errors}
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
