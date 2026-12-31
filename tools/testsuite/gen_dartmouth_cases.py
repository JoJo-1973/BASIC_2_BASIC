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
        case("S8 STOP: in a subroutine", "2", ["10 GOSUB 40", "20 PRINT 2", "30 GO TO 70", "40 PRINT 1", "50 STOP", "60 RETURN", "70 END"], "STOP inside a GOSUB", "STOP with a GOSUB open.", SRC2),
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
    return out + build_db_groups() + build_error_groups() + build_noend_groups() + build_type_groups() + build_battery_groups()


def build_battery_groups():
    """B01..B14, the numeric battery (request of the chat Emulatori 2026-12-26-0300, run 2026-12-30 by tests/dartmouth/RUN_DTSS.ps1; log
    tests/dartmouth/logs/LOG_B01_B14.TXT). The programs are the files B01..B14 of tools/emulators/external/DTSS-Win/ (the name typed after OLD is
    the field `file`, so --export does not give them a Tnnn). Every case is an observation: expected = what DTSS-Win prints. The emulator
    predictions (tools/emulators/_battery/predictions/B*.out) are INFERRED and are compared by the chat Emulatori."""
    titles = {1: "SIN", 2: "COS", 3: "TAN", 4: "ATN", 5: "EXP", 6: "LOG", 7: "SQR", 8: "number printing around .1 and 10^6", 9: "INT and ABS",
              10: "+ - * /", 11: "powers", 12: "a DATA line of 75 characters", 13: "a DATA line of 76 characters", 14: "SGN probe"}
    src = "request of the chat Emulatori, 2026-12-26-0300 (numeric battery B01-B14); expected = OBSERVED on DTSS-Win, predictions INFERRED"
    out = []
    for n in range(1, 15):
        path = os.path.join(ROOT, "tests", "dartmouth", "paste", "3", "B%02d" % n)   # archived with the T programs (the copy in the DTSS-Win folder is no longer kept)
        lines = [l.rstrip("\r\n") for l in open(path, encoding="latin-1") if l.strip()]
        out.append(case("B%02d %s" % (n, titles[n]), "3", lines, "Numeric battery B%02d: %s" % (n, titles[n]),
                        "Run the program B%02d and report every output line." % n, src, covers=[], file="B%02d" % n))
    return out


def build_db_groups():
    """Groups U1..U3 V1..V4, W1..W11 and X1..X6: tasks 2 and 3 of docs/rules/test-suites.md for the 3rd edition, from `tests/coverage/DARTMOUTH_BASIC_3.json`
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
    # U4: the largest line number the system really accepts (the manuals say 99999, DTSS-Win refused 99999 in U1: T384, T388, T392; 10001 was accepted).
    for n in (20000, 30000, 32767, 32768, 50000, 65535, 65536, 99998, 11000, 12000, 13000, 14000, 15000, 16000, 16383, 16384, 17000, 18000, 19000, 19999,
              10002, 10010, 10100, 10200, 10300, 10400, 10500, 10600, 10700, 10800, 10900, 10999):
        out.append(case("U4 GO TO line %d" % n, "3", ["10 GO TO %d" % n, "%d END" % n], "GO TO with line number %d (largest accepted)" % n,
                        "Line number %d as the target of GO TO: accepted or which error? (search for the real maximum: 10001 accepted, 11000 refused)" % n,
                        "Dartmouth 3rd edition, task 2: the recorded maximum 99999 was refused on DTSS-Win; the real maximum is not measured", covers=[]))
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
    for op, a, b in (("*", "1E40", "1E40"), ("+", "5E76", "5E76"), ("-", "5E76", "-5E76"), ("/", "1E40", "1E-40")):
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


def build_type_groups():
    """Groups X1..X6: task 10 of docs/rules/test-suites.md (types) for the Dartmouth editions 1-3, from the items `type:`, `variable:`,
    `parameter:`, `conversion:` of tests/coverage/DARTMOUTH_BASIC_n.json. The same program stands for the editions listed in `editions`
    (the item exists with the same name in each); observations: expected = OBSERVED."""
    SRC = "database (data_type, variable_kind, parameter_kind, form_conversion of the Dartmouth editions) via tools/testsuite/gen_from_db.py: item(s) %s; expected values INFERRED: expected = OBSERVED"
    out = []

    def add(cid, lines, title, desc, keys, machine="1", editions=("1", "2", "3"), **extra):
        c = case(cid, machine, lines, title, desc, SRC % ", ".join(keys), covers=list(keys), editions=list(editions), **extra)
        out.append(c)
    P = lambda *ls: [("%d %s" % (10 * (i + 1), l)) for i, l in enumerate(ls)] + ["%d END" % (10 * (len(ls) + 1))]
    # X1: the ends of the range of REAL, +-5.7896E76
    for k, v in enumerate(("5.78E76", "5.79E76", "-5.78E76", "-5.79E76")):
        add("X1 REAL range: %s" % v, P("PRINT %s" % v), "REAL near its end: %s" % v, "Recorded range of the type: -5.7896E76 .. 5.7896E76; the value is %s." % v, ["type:REAL:range"])
    # X2: digits kept
    for e in (7, 8, 9, 10):
        add("X2 REAL precision: 1+1E-%d" % e, P("LET A=1+1E-%d" % e, "PRINT A-1"), "1+1E-%d minus 1" % e, "Does the sum keep the 1E-%d? (recorded: mantissa 30 bits, 9 digits)" % e, ["type:REAL:precision"])
    for e in (29, 30, 31, 32):
        add("X2 REAL precision: 2^%d plus 1" % e, P("LET A=2^%d" % e, "LET B=A+1", "PRINT B-A"), "2^%d + 1 - 2^%d" % (e, e), "1 if the mantissa still holds the unit at 2^%d, 0 if it does not (recorded: 30 bits)." % e, ["type:REAL:precision"])
    add("X2 REAL precision: 1/3 and 2/3", P("PRINT 1/3", "PRINT 2/3", "PRINT 1/7"), "Thirds and sevenths", "Digits printed and rounded of 1/3, 2/3 and 1/7.", ["type:REAL:precision"])
    # X3: binary or BCD
    add("X3 REAL binary: 0.1+0.2-0.3", P("PRINT .1+.2-.3", "PRINT .1*3-.3", "LET A=.1", "PRINT A+A+A-.3"), "0.1 three times against 0.3", "A binary type leaves a tiny difference, a decimal one gives 0.", ["type:REAL:bcd", "type:LONG:bcd"])
    # X4: names and indices
    for nm, ok in (("A1", True), ("Z9", True), ("AB", False), ("A10", False), ("1A", False)):
        add("X4 name: %s" % nm, P("LET %s=5" % nm, "PRINT %s" % nm), "Variable named %s" % nm, "Recorded name rule: one letter, or one letter and one digit; this name is %s." % ("legal" if ok else "illegal"), ["variable:NUMERIC:name"])
    add("X4 name: A and A1 differ", P("LET A=1", "LET A1=2", "PRINT A,A1"), "A and A1 are two variables", "Two names that share their first letter stay separate.", ["variable:NUMERIC:name"])
    for nm in ("A1", "AB"):
        add("X4 list name: %s" % nm, P("DIM %s(5)" % nm, "LET %s(1)=2" % nm, "PRINT %s(1)" % nm), "List named %s" % nm, "Recorded rule: a list is one letter with a subscript.", ["variable:LIST:name"])
        add("X4 table name: %s" % nm, P("DIM %s(2,2)" % nm, "LET %s(1,1)=2" % nm, "PRINT %s(1,1)" % nm), "Table named %s" % nm, "Recorded rule: a table is one letter with two subscripts.", ["variable:TABLE:name"])
    for nm in ("I", "I1", "IJ"):
        add("X4 loop variable: %s" % nm, P("FOR %s=1 TO 2" % nm, "PRINT %s" % nm, "NEXT %s" % nm), "FOR variable %s" % nm, "Loop control variable: one letter in the 1st edition, one letter and a digit from the 2nd.", ["variable:LOOP_VAR:name", "variable:LOOP_VAR:role"])
    for nm in ("X", "X1", "XY"):
        add("X4 function parameter: %s" % nm, P("DEF FNA(%s)=%s+1" % (nm, nm), "PRINT FNA(1)"), "DEF FNA(%s)" % nm, "Formal parameter of a function: recorded rule one letter, or one letter and a digit.", ["variable:FN_PARAM:name", "variable:FN_PARAM:role"])
    for a in ("10", "11"):
        add("X4 list index: A(%s)" % a, P("LET A(%s)=1" % a, "PRINT A(%s)" % a), "List element %s without DIM" % a, "Without DIM a list has 10 elements (index from 1).", ["variable:LIST:index"])
    for a in ("10,10", "11,11", "1,11", "11,1"):
        add("X4 table index: A(%s)" % a, P("LET A(%s)=1" % a, "PRINT A(%s)" % a), "Table element %s without DIM" % a, "Without DIM a table is 10 by 10 (indices from 1).", ["variable:TABLE:index"])
    # X5: what each kind of parameter accepts
    cases = [
        ("NUM_LITERAL", "DATA literal", P("DATA 5", "READ A", "PRINT A"), "A number in DATA."),
        ("NUM_LITERAL", "DATA expression", P("DATA 1+2", "READ A", "PRINT A"), "An expression in DATA: refused if DATA takes literals only."),
        ("NUM_LITERAL", "DATA variable", P("LET B=3", "DATA B", "READ A", "PRINT A"), "A variable in DATA."),
        ("LINE_NUMBER", "GO TO literal", ["10 GO TO 30", "20 PRINT 1", "30 END"], "A literal line number."),
        ("LINE_NUMBER", "GO TO expression", ["10 GO TO 20+10", "20 PRINT 1", "30 END"], "A computed line number."),
        ("LINE_NUMBER", "GO TO variable", ["10 LET A=30", "20 GO TO A", "30 END"], "A variable as line number."),
        ("LABEL", "PRINT label", P('PRINT "AB"'), "A label in PRINT."),
        ("LABEL", "PRINT label sum", P('PRINT "A"+"B"'), "Two labels added: not an expression."),
        ("NUM_EXPR", "PRINT expression", P("PRINT (1+2)*3", "PRINT 2^3-1"), "Expressions in PRINT."),
        ("NUM_EXPR", "LET expression", P("LET A=1+2*3", "PRINT A"), "An expression in LET."),
        ("NUM_VAR", "READ variable", P("DATA 4", "READ A", "PRINT A"), "A variable in READ."),
        ("NUM_VAR", "READ literal", P("DATA 4", "READ 5", "PRINT 1"), "A literal in READ: refused."),
        ("NUM_VAR", "READ expression", P("DATA 4", "READ A+1", "PRINT 1"), "An expression in READ: refused."),
        ("ANY_VAR", "READ element", P("DATA 4", "READ A(1)", "PRINT A(1)"), "A list element in READ."),
        ("FN_ARGUMENT", "DEF argument literal", P("DEF FNA(5)=1", "PRINT FNA(2)"), "A literal as formal parameter: refused."),
        ("FN_LETTER", "DEF function name AB", P("DEF FNAB(X)=X", "PRINT FNAB(2)"), "A function name with two letters."),
        ("FN_LETTER", "DEF function name 1", P("DEF FN1(X)=X", "PRINT FN1(2)"), "A function name with a digit."),
        ("CONDITION", "IF without relation", ["10 LET A=1", "20 IF A THEN 40", "30 PRINT 0", "40 END"], "A value alone as condition."),
        ("CONDITION", "IF relation", ["10 IF 1=1 THEN 30", "20 PRINT 0", "30 END"], "A relation as condition."),
        ("ARRAY_NAME", "DIM literal name", P("DIM 5(5)", "PRINT 1"), "A number where the array name goes: refused."),
        ("LOOP_VAR", "FOR literal variable", P("FOR 5=1 TO 2", "PRINT 1", "NEXT 5"), "A number as loop variable: refused."),
        ("LIST_ELEMENT", "LET list element", P("LET A(1)=1", "PRINT A(1)"), "A list element on the left of LET."),
        ("TABLE_ELEMENT", "LET table element", P("LET A(1,1)=1", "PRINT A(1,1)"), "A table element on the left of LET."),
        ("NUM_LITERAL", "DIM size expression", P("DIM A(2+3)", "PRINT 1"), "An expression as the size of a DIM: refused if DIM takes a literal."),
    ]
    for kind, name, lines, desc in cases:
        add("X5 parameter %s: %s" % (kind, name), lines, name, desc + " Recorded kind: %s." % kind, ["parameter:%s:accepts" % kind])
    # X6: INT, floor in the 3rd edition (the compiler of 1965 truncates)
    add("X6 INT: rounding rule", P("PRINT INT(2.5)", "PRINT INT(-2.5)", "PRINT INT(2.4)", "PRINT INT(.5)", "PRINT INT(-.5)"), "INT at both sides of the rule",
        "Recorded: FLOOR in the 3rd edition (-3 for -2.5); the compiler of February 1965 that DTSS-Win runs may truncate (-2).", ["conversion:INT:SINGLE:SINGLE"], machine="3", editions=("3",))
    # U5/U6 (18/12/2026): in T604 LIST shows line 10999 stored, yet GO TO 10002..10999 is refused at RUN: the limit seen in U4 is on the TARGET of GO TO, not on the line number.
    for n in (100, 999, 1000, 2000, 5000, 9000, 9999, 10000):
        out.append(case("U5 GO TO target %d" % n, "3", ["10 GO TO %d" % n, "%d END" % n], "GO TO with target %d (search for the largest target accepted)" % n,
                        "Target %d of GO TO: accepted or which error? (10002 and up refused, the line itself is listed)" % n,
                        "Dartmouth 3rd edition, task 2: the largest GO TO target is not measured", covers=[]))
    for n in (11000, 20000, 32767, 99999):
        out.append(case("U6 line number %d stored" % n, "3", ["10 PRINT 1", "%d END" % n], "Program with the last line numbered %d" % n,
                        "Is the line number %d accepted as a line (10001 and 10999 are)? The run prints 1 if it is." % n,
                        "Dartmouth 3rd edition, task 2: the largest line number is not measured", covers=[]))
    # U7 (request of the chat "Dartmouth", 18/12/2026): the maximum length of a program line. Type OLD, RUN and then LIST: LIST shows whether the line is stored whole, cut or refused.
    SRC7 = "Dartmouth 3rd edition, task 2: the maximum length of a program line is not measured (request of the chat Dartmouth)"
    for n in (60, 70, 72, 73, 75, 80, 100, 150, 200):
        out.append(case("U7 REM line with %d letters" % n, "3", ["10 REM " + "A" * n, '20 PRINT "OK"', "30 END"], "Line 10 is REM with %d letters" % n,
                        "Is a REM line with %d letters stored whole, cut or refused? RUN prints OK if the program is whole; then type LIST." % n, SRC7, covers=[]))
    for n in (60, 70, 72, 73, 75, 80, 100, 150, 200):
        out.append(case("U7 PRINT label of %d letters" % n, "3", ['10 PRINT "' + "A" * n + '"', "20 END"], "Line 10 prints a label of %d letters" % n,
                        "Is the label of %d letters printed whole, cut or refused? Then type LIST." % n, SRC7, covers=[]))
    for k, what in ((60, "60 blanks between PRINT and 1"), (150, "150 blanks between PRINT and 1")):
        out.append(case("U7 blanks: %s" % what, "3", ["10 PRINT" + " " * k + "1", "20 END"], "Line 10 has %s" % what,
                        "The compiler deletes blanks: do they count in the length? A line of about %d characters with %s; RUN prints 1 if it is accepted. Then type LIST." % (k + 8, what), SRC7, covers=[]))
    for k in (20, 40):
        out.append(case("U7 REM with blanks: %d letters spaced" % k, "3", ["10 REM " + "A " * k, '20 PRINT "OK"', "30 END"], "Line 10 is REM with %d letters, each followed by a blank" % k,
                        "The line is %d characters long with %d letters: does the limit count the blanks? RUN prints OK if whole; then type LIST." % (7 + 2 * k, k), SRC7, covers=[]))
    # U8 (request of the chat "Dartmouth" and of Organizzazione, 20/12/2026): the unary plus is a mandatory check of every dialect.
    SRC8 = "Dartmouth 3rd edition, mandatory check: the unary plus (request of the chats Organizzazione and Dartmouth)"
    for title, lines, what in (
            ("+5 and 3*+2", ["10 PRINT +5", "20 PRINT 3*+2", "30 END"], "Is the unary plus accepted in front of a number (+5) and after an operator (3*+2)?"),
            ("LET A=+5", ["10 LET A=+5", "20 PRINT A", "30 END"], "Unary plus in a LET."),
            ("3++2 and 3-+2", ["10 PRINT 3++2", "20 PRINT 3-+2", "30 END"], "Binary plus followed by unary plus, and minus followed by unary plus."),
            ("+(2+3) and +A", ["10 PRINT +(2+3)", "20 PRINT +A", "30 END"], "Unary plus before a parenthesised expression and before a variable that is not set."),
            ("IF +1<2", ["10 IF +1<2 THEN 30", "20 PRINT 0", "30 PRINT 1", "40 END"], "Unary plus inside a relation."),
            ("-+2 and +-2", ["10 PRINT -+2", "20 PRINT +-2", "30 END"], "The two orders of the signs."),
            ("+2^2 and -+2^2", ["10 PRINT +2^2", "20 PRINT -+2^2", "30 END"], "Precedence of the unary plus against the power."),
            ("+ on a string", ['10 PRINT +"A"', "20 END"], "Unary plus before a string literal (a syntax or type error?)."),
            ("comparison: -5, 3*-2, 3--2", ["10 PRINT -5", "20 PRINT 3*-2", "30 PRINT 3--2", "40 END"], "For comparison: the unary minus in the same places."),
            # 24/12/2026: in T639, T645 and T647 the first PRINT printed nothing because a later line gave ILLEGAL FORMULA (probably found when the program is compiled at RUN, before any line runs); the same statements alone
            ("+5 alone", ["10 PRINT +5", "20 END"], "The line 10 of T639 alone: is a unary plus before a constant accepted after PRINT (no other faulty line, so the program runs)?"),
            ("+2^2 alone", ["10 PRINT +2^2", "20 END"], "The line 10 of T645 alone: unary plus before a power."),
            ("-5 alone", ["10 PRINT -5", "20 END"], "The line 10 of T647 alone: the unary minus before a constant after PRINT.")):
        out.append(case("U8 unary plus: %s" % title, "3", lines, "Unary plus: %s" % title, what + " Report each output line or the error with its line.", SRC8, covers=["mandatory:UNARY_PLUS"]))
    # U9 (24/12/2026): T626-T634 showed an error for labels of 72-73 letters, whole output at 60-70, and a garbled pair `'0` at the columns 73-74 for labels of 75 and more; is the cause the label (compiler) or the output column (terminal)?
    ab = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    for title, lines, what in (
            ("label of 71 letters", ['10 PRINT "' + "A" * 71 + '"', "20 END"], "A label of 71 letters (between 70, which prints whole, and 72, which gives INCORRECT FORMAT)."),
            ("label of 74 letters", ['10 PRINT "' + "A" * 74 + '"', "20 END"], "A label of 74 letters (between 73, INCORRECT FORMAT, and 75, which prints with the pair at the columns 73-74)."),
            ("label of 75 different characters", ['10 PRINT "' + (ab * 3)[:75] + '"', "20 END"], "A label of 75 different characters: which of them are replaced at the columns 73-74?"),
            ("two labels of 40 letters", ['10 PRINT "' + "A" * 40 + '";"' + "B" * 40 + '"', "20 END"], "Two short labels in one PRINT: 80 columns in one line from labels that are each short. A garbled pair at the columns 73-74 would belong to the output column."),
            ("label of 70 letters and one of 5", ['10 PRINT "' + "A" * 70 + '";"BCDEF"', "20 END"], "A label of 70 letters (prints whole alone) followed by one of 5 in the same PRINT: the second one crosses the columns 73-74.")):
        out.append(case("U9 PRINT label: %s" % title, "3", lines, "PRINT label: %s" % title, what + " Report each output line or the error with its line.", "request of the chat Dartmouth, 2026-12-24-1330 (is the limit of the compiler line or of the terminal?); proposed by Test 2026-12-24-1345, TESTED on DTSS-Win when run"))
    # U10 (24/12/2026, request of the chat GE-235, message 2026-12-24-1150, via Emulatori): three questions of the internal emulator that DTSS-Win can settle.
    SRC10 = "request of the chat GE-235 (2026-12-24-1150): points the internal emulator cannot settle; proposed by Test 2026-12-24-1500, TESTED on DTSS-Win when run"
    # A. where between 2000 (accepted, T046) and 2500 (refused, T071) does DIM stop?
    for n in (2050, 2060, 2061, 2100, 2250, 2400):
        out.append(case("U10 DIM A(%d)" % n, "3", ["10 DIM A(%d)" % n, '20 PRINT "OK"', "30 END"], "DIM A(%d) then PRINT OK" % n,
                        "Is DIM A(%d) accepted (OK printed) or refused (which message)? Accepted at 2000 (T046), refused at 2500 (T071)." % n, SRC10, covers=[]))
    # B. DATA: 64 values (all read), 65 values (all read), 65 values (64 read): is the output before the restart lost and does the 65th value alone trigger it?
    def data_lines(count, first=60):
        vals = [str(k) for k in range(1, count + 1)]
        return ["%d DATA %s" % (first + 10 * (k // 10), ",".join(vals[k:k + 10])) for k in range(0, count, 10)]
    for title, count, read in (("64 values, 64 read", 64, 64), ("65 values, 65 read", 65, 65), ("65 values, 64 read", 65, 64)):
        lines = ['10 PRINT "START"', "20 FOR I=1 TO %d" % read, "30 READ X", "40 PRINT X;", "50 NEXT I"] + data_lines(count) + ["900 PRINT", '910 PRINT "END OF RUN"', "920 END"]
        out.append(case("U10 DATA: %s" % title, "3", lines, "DATA with %d values, %d read, a PRINT before the first READ" % (count, read),
                        "Is START printed? Are all %d values printed? Is a message printed (NO END INSTRUCTION, restart)? Report each output line." % read, SRC10, covers=[]))
    # C. does a line of exactly 80 characters wrap (an empty second line)? Two PRINT with a semicolon build the line, the labels stay short.
    for k in (39, 40, 41):
        lines = ['10 PRINT "' + "A" * 40 + '";', '20 PRINT "' + "B" * k + '";', "30 PRINT", '40 PRINT "NEXT LINE"', "50 END"]
        out.append(case("U10 line of %d characters" % (40 + k), "3", lines, "An output line of exactly %d characters, then PRINT, then NEXT LINE" % (40 + k),
                        "Report each output line: is there an empty line between the %d characters and NEXT LINE (wrap at 80)?" % (40 + k), SRC10, covers=[]))
    return out


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    old = len(cases)
    cases = [c for c in cases if c["id"][:1] not in ("B", "S", "U", "V", "W", "X")]       # groups S1..S9 and U1..U3 V1..V4, W1..W11 and X1..X6 are rebuilt (they are all at the end)
    z_cases = [c for c in cases if c.get("block") in ("Z-rulet", "Z-ge235", "Z-obs2", "Z-obs3", "Z-seqj", "Z-seqjerr", "Z-seqjfeat", "Z-seqm")]                             # the Rule T battery has its own generator (gen_dartmouth_rulet_cases.py): kept as it is, at the end
    cases = [c for c in cases if c.get("block") not in ("Z-rulet", "Z-ge235", "Z-obs2", "Z-obs3", "Z-seqj", "Z-seqjerr", "Z-seqjfeat", "Z-seqm")]
    assert len(cases) == 277, len(cases)
    have = {c["id"] for c in cases}
    new = [c for c in build() if c["id"] not in have]
    ids = [c["id"] for c in build()]
    assert len(ids) == len(set(ids)), "duplicate ids"
    print("%d cases in the file, %d to add" % (len(cases), len(new)))
    if "--dry" in argv:
        return 0
    text = json.dumps(cases + new + z_cases, indent=1, ensure_ascii=False) + "\n"
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(text)
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
