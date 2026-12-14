"""Appends the cases of the groups S1..S9 to tests/dartmouth/tests.json (the requests of the chat Dartmouth of 2026-12-06 and
2026-12-14). Reads the file, adds the cases whose id is missing at the END (names Tnnn are stable: tests/dartmouth/names.json),
writes it back (indent 1, ensure_ascii False). It never touches the database, data/*.py or the site. Re-running rebuilds the same groups (ids starting with S or U).

  python tools/testsuite/gen_dartmouth_cases.py          (writes tests.json)
  python tools/testsuite/gen_dartmouth_cases.py --dry    (only counts)

Every case is an observation (no `screen`): expected = what DTSS-Win prints. Programs: upper case, END present, one per run.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
OBS = " [observation: expected = what DTSS-Win prints; %s]"
SRC1 = "request of the chat Dartmouth, 2026-12-06-1505 (point %s); expected values INFERRED, not proved on DTSS-Win: expected = OBSERVED"
SRC2 = "request of the chat Dartmouth, 2026-12-14-0230 (point 3): try to make the statement fail; no error = the entry can get no_errors (TESTED)"


def case(cid, machine, lines, title, desc, source, **extra):
    c = {"id": cid, "machines": [machine], "lines": lines, "title": title, "description": desc + OBS % "report every output line and whether the program runs on",
         "source": source}
    c.update(extra)
    return c


def long_prog(n, prints):
    lines = ["10 DIM A(%d)" % n] + ["%d PRINT 1" % (20 + 10 * k) for k in range(prints)]
    return lines + ["%d END" % (20 + 10 * prints)]


def build():
    out = []
    # S1: DIM, 40-line program (point 1); the 3-line controls 2068 and 2069 already are R4
    for n in (2041, 2050, 2060, 2064, 2068, 2069, 2070, 2100):
        out.append(case("S1 DIM long: %d" % n, "1", long_prog(n, 40), "DIM %d in a 42-line program" % n,
                        "42 lines (DIM, 40 x PRINT 1, END): is DIMENSION TOO LARGE a fixed bound or does it depend on the length?", SRC1 % 1))
    # S2: other lengths (point 2): 3 lines + extra lines, n-4..n+4 around the predicted limit 2063 - round(2.925 x extra)
    # ranges: 10 lines around the prediction; 80 and 160 lines widened down to the thresholds estimated by the emulator (about 1823 and 1583)
    for extra, pred, lo, hi in ((10, 2034, 2030, 2038), (80, 1829, 1816, 1833), (160, 1595, 1576, 1599)):
        for n in range(lo, hi + 1):
            out.append(case("S2 DIM %d extra lines: %d" % (extra, n), "1", long_prog(n, extra + 1), "DIM %d with %d lines added" % (n, extra),
                            "3 lines plus %d lines of PRINT 1; predicted limit about %d: last accepted and first refused value?" % (extra, pred), SRC1 % 2))
    # S3: two dimensions (point 3)
    for r, c_, words in ((19, 102, 2060), (42, 47, 2064), (34, 58, 2065), (43, 46, 2068)):
        out.append(case("S3 DIM 2-D: A(%d,%d)" % (r, c_), "1", ["10 DIM A(%d,%d)" % (r, c_), "20 PRINT 1", "30 END"], "DIM A(%d,%d): %d elements" % (r, c_, words),
                        "3-line program, (rows+1) x (columns+1) = %d: accepted or refused?" % words, SRC1 % 3))
    # S4: relations typed backwards (point 4)
    for rel in ("<=", ">=", "<>", "=<", "=>", "><", "< =", "> =", "< >", "= <", "= >", "> <"):
        out.append(case("S4 IF relation: %s" % rel, "1", ["10 LET A=3", "20 LET B=3", "30 IF A %s B THEN 60" % rel, '40 PRINT "NO"', "50 GO TO 70", '60 PRINT "YES"', "70 END"],
                        "IF with the relation '%s'" % rel, "A=B=3: YES, NO or an error message for '%s'?" % rel, SRC1 % 4))
    # S5: INPUT with a wrong answer (point 5): one run each; the answer is typed after RUN
    # the programs differ by the number of the END line: one name (Tnnn) per answer, T092 already is `10 INPUT X / 20 PRINT X / 30 END`
    for i, (ans, name) in enumerate((("", "empty line"), (",", "comma"), ("1,2", "1,2"), (".", "point"), ("1.2.3", "1.2.3"), ("E5", "E5"), ("--1", "--1"), ("1E", "1E"), ("+", "plus"), ("12ABC", "12ABC"))):
        shown = "an empty line (press RETURN)" if ans == "" else ans
        out.append(case("S5 INPUT answer: %s" % name, "3", ["10 INPUT X", "20 PRINT X", "%d END" % (40 + 10 * i)], "INPUT answered with %s" % name,
                        "Type %s at the question mark. Does a second question mark appear (then type 5)? What is printed?" % shown, SRC1 % 5))
    # S6: overflow and underflow with computed values (point 6)
    out.append(case("S6 Overflow: 1E38 squared", "1", ["10 LET A=1E38", "20 LET B=A*A", "30 PRINT B", "40 LET C=B*10", "50 PRINT C", "60 END"],
                    "Computed overflow", "A*A then *10: printed values and messages?", SRC1 % 6))
    out.append(case("S6 Underflow: 1E-38 squared", "1", ["10 LET A=1E-38", "20 LET B=A*A", "30 PRINT B", "40 END"],
                    "Computed underflow", "A*A with A=1E-38: printed value and message?", SRC1 % 6))
    out.append(case("S6 Power: 2^255 and 2^256", "1", ["10 PRINT 2^255", "20 PRINT 2^256", "30 END"],
                    "Large powers", "2^255 and 2^256: printed values and messages?", SRC1 % 6))
    # S7..S9: try to make REM, STOP, RND, RESTORE fail (2026-12-14, point 3). DET, NUM, MAT PRINT, RANDOMIZE, PAGE, FNEND and the
    # apostrophe are 4th edition / Card BASIC: the compiler of 1965 answers ILLEGAL INSTRUCTION, so they are not testable on DTSS-Win.
    out += [
        case("S7 REM: at line 1", "1", ["1 REM FIRST LINE", "10 PRINT 1", "20 END"], "REM as line 1", "REM at the very first line.", SRC2),
        case("S7 REM: empty", "1", ["10 REM", "20 PRINT 1", "30 END"], "REM with no text", "REM with nothing after it.", SRC2),
        case("S7 REM: last before END", "1", ["10 PRINT 1", "20 REM LAST", "30 END"], "REM just before END", "REM as the last line before END.", SRC2),
        case("S7 REM: 70 characters", "1", ["10 REM " + "X" * 70, "20 PRINT 1", "30 END"], "REM with 70 characters", "A long REM text.", SRC2),
        case("S7 REM: jump target", "1", ["10 GO TO 30", "20 PRINT 1", "30 REM TARGET", "40 PRINT 2", "50 END"], "GO TO a REM line", "A jump to a REM line.", SRC2),
        case("S8 STOP: as first line", "2", ["1 STOP", "10 PRINT 1", "20 END"], "STOP as line 1", "STOP at the very first line.", SRC2),
        case("S8 STOP: before END", "2", ["10 PRINT 1", "20 STOP", "30 PRINT 2", "40 END"], "STOP in the middle", "Does the program stop silently, and what is printed?", SRC2),
        case("S8 STOP: in a subroutine", "2", ["10 GOSUB 100", "20 PRINT 2", "30 END", "100 PRINT 1", "110 STOP", "120 RETURN"], "STOP inside a GOSUB", "STOP with a GOSUB open.", SRC2),
        case("S8 STOP: no END reached", "2", ["10 STOP", "20 END"], "STOP only", "STOP as the only statement.", SRC2),
        case("S9 RND: argument 0", "1", ["10 PRINT RND(0)", "20 END"], "RND(0)", "RND with argument 0.", SRC2),
        case("S9 RND: negative argument", "1", ["10 PRINT RND(-1)", "20 END"], "RND(-1)", "RND with a negative argument.", SRC2),
        case("S9 RND: huge argument", "1", ["10 PRINT RND(1E10)", "20 END"], "RND(1E10)", "RND with a huge argument.", SRC2),
        case("S9 RND: undefined variable", "1", ["10 PRINT RND(X)", "20 END"], "RND(X), X never assigned", "RND with a variable that was never assigned.", SRC2),
        case("S9 RND: expression", "1", ["10 PRINT RND(2*3-6)", "20 END"], "RND(2*3-6)", "RND with an expression that is 0.", SRC2),
        case("S9 RESTORE: no DATA", "3", ["10 RESTORE", "20 PRINT 1", "30 END"], "RESTORE with no DATA", "RESTORE in a program with no DATA at all.", SRC2),
        case("S9 RESTORE: as line 1", "3", ["1 RESTORE", "10 DATA 5", "20 READ A", "30 PRINT A", "40 END"], "RESTORE as line 1", "RESTORE at the first line, DATA after it.", SRC2),
        case("S9 RESTORE: then READ twice", "3", ["10 DATA 5", "20 READ A", "30 RESTORE", "40 READ B", "50 PRINT A,B", "60 END"], "RESTORE rereads the list", "READ, RESTORE, READ the same value.", SRC2),
        case("S9 RESTORE: after the end of DATA", "3", ["10 DATA 5", "20 READ A", "30 RESTORE", "40 READ B", "50 READ C", "60 END"], "RESTORE then one READ too many", "After RESTORE one more READ than the list holds.", SRC2),
    ]
    tag = {"S7": "REM", "S8": "STOP", "S9 RESTORE": "RESTORE"}                 # task 7 of test-suites.md: the entry the case tries to break
    for c in out:
        for pre, ent in tag.items():
            if c["id"].startswith(pre):
                c["covers"] = ["no_errors:%s:candidate" % ent]
    return out + build_db_groups() + build_error_groups() + build_noend_groups()


def build_db_groups():
    """Groups U1..U3 V1..V4 and W1..W11: tasks 2 and 3 of docs/rules/test-suites.md for the 3rd edition, from `tests/coverage/DARTMOUTH_BASIC_3.json`
    (python tools/testsuite/gen_from_db.py): limits of the line numbers, relations used as values, extremes of the numeric functions.
    The `covers` keys are those of the coverage report."""
    SRC = "database (parameter_limit / syntax_form of the Dartmouth 3rd edition) via tools/testsuite/gen_from_db.py: item %s; expected values INFERRED: expected = OBSERVED"
    out = []
    for stmt, fmt in (("GO TO", "GO TO %d"), ("GOSUB", "GOSUB %d"), ("IF...THEN", "IF 1=1 THEN %d")):
        for n, what in ((1, "min"), (0, "below min"), (99999, "max"), (100000, "above max")):
            if n == 99999:
                lines = ["10 " + fmt % n, "99999 END"]
            elif n == 1:
                lines = ["1 PRINT 1", "3 GO TO 20", "5 " + fmt % n, "20 END"]
            else:
                lines = ["10 " + fmt % n, "20 END"]
            key = "limit:%s:line:%s" % (stmt, what)
            out.append(case("U1 %s line %d" % (stmt, n), "3", lines, "%s with line number %d (%s)" % (stmt, n, what),
                            "Line number %d as the target of %s: accepted or which error?" % (n, stmt), SRC % key, covers=[key]))
    for op in ("=", "<>", ">", ">=", "<", "<="):
        key = "return:%s:expression" % op
        out.append(case("U2 relation as a value: %s" % op, "3", ["10 PRINT 1 %s 1" % op, "20 END"], "PRINT 1 %s 1" % op,
                        "A relation has no value: is it an error when used in an expression?", SRC % key, covers=[key]))
    ext = {"SIN": ("1.5708", "4.7124", "0"), "COS": ("0", "3.1416", "1.5708"), "ABS": ("-5", "0", "5"), "RND": ("1", "1", "0"), "SGN": ("-3", "0", "5"),
           "SQR": ("0", "100", "2"), "EXP": ("0", "1", "-100")}
    for fn, args in ext.items():
        key = "return:%s:range" % fn
        lines = ["%d PRINT %s(%s)" % (10 * (i + 1), fn, a) for i, a in enumerate(args)] + ["40 END"]
        out.append(case("U3 %s extremes" % fn, "3", lines, "%s at the ends of its range" % fn,
                        "Extreme and middle arguments of %s: the returned values stay inside the declared range?" % fn, SRC % key, covers=[key]))
    return out


def build_error_groups():
    """Groups V1..V4: task 4, the errors that the database records for every use of a formula (ILLEGAL_FORMULA, UNDEFINED_FUNCTION),
    the arithmetic overflow and underflow of the operators, and three constant/relation/subscript errors. One case per entry and
    error; the program is run once (edition 1); `covers` holds the keys of the coverage report for the editions 1, 2 and 3 (the same program in the three editions; a key an edition does not have is ignored)."""
    SRC = "database (v_entry_error of the Dartmouth editions) via tools/testsuite/gen_from_db.py: %s; expected values INFERRED: expected = OBSERVED"
    out = []

    def add(cid, lines, entry, err, desc):
        keys = ["error:%s:%s:%s" % (e, entry, err) for e in "123"]
        out.append(case(cid, "1", lines, "%s: %s" % (entry, err), desc, SRC % ("%s %s" % (entry, err)), covers=keys))
    funcs = ["ABS", "ATN", "COS", "EXP", "INT", "LOG", "RND", "SIN", "SGN", "SQR", "TAN"]
    for f in funcs:
        add("V1 %s: ILLEGAL_FORMULA" % f, ["10 PRINT %s(1+)" % f, "20 END"], f, "ILLEGAL_FORMULA", "A badly written formula inside %s(...)." % f)
        add("V2 %s: UNDEFINED_FUNCTION" % f, ["10 PRINT %s(FNQ(1))" % f, "20 END"], f, "UNDEFINED_FUNCTION", "A call of a function FNQ that no DEF defines, inside %s(...)." % f)
    for op in ("+", "-", "*", "/", "=", "<>", "<", "<=", ">", ">="):
        stmt = "10 PRINT 1 %s %s" if op in "+-*/" else "10 IF 1 %s %s THEN 30"
        end = ["20 END"] if op in "+-*/" else ["20 PRINT 1", "30 END"]
        add("V1 %s: ILLEGAL_FORMULA" % op, [stmt % (op, "+")] + end, op, "ILLEGAL_FORMULA", "The right operand of '%s' is missing or wrong." % op)
        add("V2 %s: UNDEFINED_FUNCTION" % op, [stmt % (op, "FNQ(1)")] + end, op, "UNDEFINED_FUNCTION", "The right operand of '%s' calls a function never defined." % op)
    add("V1 ( ): ILLEGAL_FORMULA", ["10 PRINT (1+", "20 END"], "( )", "ILLEGAL_FORMULA", "An unclosed parenthesis.")
    add("V2 ( ): UNDEFINED_FUNCTION", ["10 PRINT (FNQ(1))", "20 END"], "( )", "UNDEFINED_FUNCTION", "A parenthesis around a call of a function never defined.")
    for ent, bad, undef in (("PRINT", "10 PRINT 1+", "10 PRINT FNQ(1)"), ("LET", "10 LET A=1+", "10 LET A=FNQ(1)"), ("DEF", "10 DEF FNA(X)=X+", "10 DEF FNA(X)=FNQ(X)"),
                            ("FOR...TO...STEP", "10 FOR I=1 TO 2+", "10 FOR I=1 TO FNQ(1)"), ("FN", "10 PRINT FNA(1+)", "10 PRINT FNA(FNQ(1))")):
        tail = ["20 NEXT I", "30 END"] if ent.startswith("FOR") else (["20 END"] if ent != "FN" else ["20 DEF FNA(X)=X", "30 END"])
        add("V1 %s: ILLEGAL_FORMULA" % ent, [bad] + tail, ent, "ILLEGAL_FORMULA", "A badly written formula in %s." % ent)
        add("V2 %s: UNDEFINED_FUNCTION" % ent, [undef] + tail, ent, "UNDEFINED_FUNCTION", "A formula in %s that calls a function never defined." % ent)
    for op, a, b in (("*", "1E30", "1E30"), ("+", "1E38", "1E38"), ("-", "1E38", "-1E38"), ("/", "1E30", "1E-30")):
        add("V3 %s: OVERFLOW" % op, ["10 LET A=%s" % a, "20 LET B=%s" % b, "30 PRINT A %s B" % op, "40 END"], op, "OVERFLOW", "A result above the largest number.")
    for op, a, b in (("*", "1E-30", "1E-30"), ("/", "1E-30", "1E30"), ("+", "1E-38", "-1E-38"), ("-", "1E-38", "1E-38")):
        add("V3 %s: UNDERFLOW" % op, ["10 LET A=%s" % a, "20 LET B=%s" % b, "30 PRINT A %s B" % op, "40 END"], op, "UNDERFLOW", "A result below the smallest number.")
    add("V4 DATA: ILLEGAL_CONSTANT", ["10 DATA 1,A,3", "20 END"], "DATA", "ILLEGAL_CONSTANT", "A DATA item that is not a number.")
    add("V4 DIM: ILLEGAL_CONSTANT", ["10 DIM A(X)", "20 END"], "DIM", "ILLEGAL_CONSTANT", "The size of an array is not a constant.")
    add("V4 IF...THEN: ILLEGAL_RELATION", ["10 IF 1 ? 2 THEN 30", "20 PRINT 1", "30 END"], "IF...THEN", "ILLEGAL_RELATION", "A relation that does not exist.")
    add("V4 LET: SUBSCRIPT_ERROR", ["10 DIM A(5)", "20 LET A(1,2)=3", "30 END"], "LET", "SUBSCRIPT_ERROR", "A table element on a list (wrong number of subscripts).")
    return out


def build_noend_groups():
    """Groups W1..W11: the programs without END of the message 2026-12-14-1145 of the chat Dartmouth (the rule by which DTSS-Win
    feeds the compiler after the last line). Probe 12 (T052 typed twice, RUN only the second time) is typed by hand, not a file."""
    SRC = "request of the chat Dartmouth, 2026-12-14-1145 (probe %d); the raw log is needed: the characters after IN, the number of messages, the TIME line"
    progs = [
        (["1 PRINT 5"], "one-digit line number"), (["123 PRINT 5"], "three-digit line number"), (["10 PRINT 5", "20 PRINT 6"], "two lines"),
        (["10 LET A=1", "20 LET B=2", "30 PRINT A+B"], "three lines"), (["10 X"], "one character after the number"),
        (["10"], "a line with only the number (a file line: may be read as a deletion)"), (["10 REM " + "ABCDEFGHIJ" * 6], "a long last line (60 characters after REM)"),
        (["10 PRINT 5   "], "as T052 with 3 trailing blanks"), (["10 PRINT 5", "20 LET", "30 PRINT 6"], "one wrong line in the middle"),
        (["30 PRINT 1", "20 PRINT 2"], "line numbers not increasing"), (["10 END", "20 PRINT 5"], "END is not the last line"),
    ]
    out = []
    for k, (lines, what) in enumerate(progs, 1):
        out.append(case("W%d no END: %s" % (k, what), "1", lines, "Without END: %s" % what, "Program %d of the probes without END." % k, SRC % k,
                        no_end=(k != 11)))
    return out


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    old = len(cases)
    cases = [c for c in cases if c["id"][:1] not in ("S", "U", "V", "W")]       # groups S1..S9 and U1..U3 V1..V4 and W1..W11 are rebuilt (they are all at the end)
    assert len(cases) == 277, len(cases)
    have = {c["id"] for c in cases}
    new = [c for c in build() if c["id"] not in have]
    ids = [c["id"] for c in build()]
    assert len(ids) == len(set(ids)), "duplicate ids"
    print("%d cases in the file, %d to add" % (len(cases), len(new)))
    if "--dry" in argv:
        return 0
    text = json.dumps(cases + new, indent=1, ensure_ascii=False) + "\n"
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(text)
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
