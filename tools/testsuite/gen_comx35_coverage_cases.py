"""Appends the block B08-coverage to tests/comx35/tests.json: the cases that prove the items of the coverage report of the COMX-35
V1.00 (tests/coverage/COMX35_BASIC_V100.json): limits (task 2), returned values (3), errors (4), features (5), entries without recorded
error (7) and types (10). Reads that report (made by gen_from_db.py from the database) and writes only tests.json.

  python tools/testsuite/gen_comx35_coverage_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_coverage_cases.py --dry    (prints the groups and the keys that do not exist in the report)

Every case runs with NO printer card (an error switches the printer off and its text never reaches the printer file): the commands
are typed one per line, the screen is the result (screenshot, `screen_only`, wait 15 s). A case holds at most five probes (a screen is
24 rows). Ids start with XB and are replaced at every run. Results are observations (INFERRED); `covers` lists the items a case
tries, not that they passed. The probes are written by hand (the `probe` lines of the report are generic); an error probe is the
author's guess of what raises the recorded error: the screen decides.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
REPORT = os.path.join(ROOT, "tests", "coverage", "COMX35_BASIC_V100.json")
BLOCK = "B08-coverage"

# ---- task 2: (entry, parameter, probes min / below min / max / above max, commands after them)
LIMITS = [
    ("CHR$", "code", ['PRINT CHR$(0)', 'PRINT CHR$(-1)', 'PRINT CHR$(255)', 'PRINT CHR$(256)'], []),
    ("COLOR", "color", ["COLOR(1)", "COLOR(0)", "COLOR(12)", "COLOR(13)"], []),
    ("CTONE", "flag", ["CTONE(1)", "CTONE(0)", "CTONE(4)", "CTONE(5)"], []),
    ("DIM", "size_1", ["DIM A(1)", "DIM B(0)", "DIM C(255)", "DIM D(256)"], []),
    ("DIM", "size_2", ["DIM A(1,1)", "DIM B(1,0)", "DIM C(1,255)", "DIM D(1,256)"], []),
    ("FIXED", "digits", ["FIXED 0", "FIXED -1", "FIXED 6", "FIXED 7"], ["PRINT PI"]),
    ("FORMAT", "size", ["FORMAT 0", "FORMAT -1", "FORMAT 15", "FORMAT 16"], ["PRINT 12"]),
    ("LET", "subscript", ["A(0)=1", "A(-1)=1", "A(255)=1", "A(256)=1"], []),   # DIM A(255) is typed first
    ("MUSIC", "note", ["MUSIC(0,1,1)", "MUSIC(-1,1,1)", "MUSIC(7,1,1)", "MUSIC(8,1,1)"], []),
    ("MUSIC", "octave", ["MUSIC(1,1,1)", "MUSIC(1,0,1)", "MUSIC(1,8,1)", "MUSIC(1,9,1)"], []),
    ("MUSIC", "amplitude", ["MUSIC(1,1,0)", "MUSIC(1,1,-1)", "MUSIC(1,1,15)", "MUSIC(1,1,16)"], []),
    ("NOISE", "range", ["NOISE(0,1)", "NOISE(-1,1)", "NOISE(8,1)", "NOISE(9,1)"], []),
    ("NOISE", "amplitude", ["NOISE(1,0)", "NOISE(1,-1)", "NOISE(1,15)", "NOISE(1,16)"], []),
    ("POKE", "address", ["POKE(@4500,1)", "POKE(-1,1)", "POKE(@FFFF,1)", "POKE(65536,1)"], []),
    ("POKE", "value", ["POKE(@4500,0)", "POKE(@4500,-1)", "POKE(@4500,255)", "POKE(@4500,256)"], []),
    ("SCREEN", "colour", ["SCREEN(1)", "SCREEN(0)", "SCREEN(8)", "SCREEN(9)"], ["SCREEN(1)"]),
    ("TAB", "column", ['PRINT TAB(0);"X"', 'PRINT TAB(-1);"X"', 'PRINT TAB(39);"X"', 'PRINT TAB(40);"X"'], []),
    ("TONE", "frequency", ["TONE(1,1,1)", "TONE(0,1,1)", "TONE(128,1,1)", "TONE(129,1,1)"], []),
    ("TONE", "octave", ["TONE(1,1,1)", "TONE(1,0,1)", "TONE(1,8,1)", "TONE(1,9,1)"], []),
    ("TONE", "amplitude", ["TONE(1,1,0)", "TONE(1,1,-1)", "TONE(1,1,15)", "TONE(1,1,16)"], []),
    ("TRACE", "flag", ["TRACE 1", "TRACE 0", "TRACE 4", "TRACE 5"], []),
    ("VOLUME", "level", ["VOLUME(0)", "VOLUME(-1)", "VOLUME(15)", "VOLUME(16)"], []),
]
CPOS = [("row", 0, "(0,1)"), ("row", 1, "(-1,1)"), ("row", 2, "(23,1)"), ("row", 3, "(24,1)"),
        ("column", 0, "(1,0)"), ("column", 1, "(1,-1)"), ("column", 2, "(1,39)"), ("column", 3, "(1,40)")]
WHAT = ("min", "below min", "max", "above max")
# Items whose probe did not give a readable answer in the run of 18/12/2026 (the screen was cut by COS/SIN, EDIT, or garbled): they are covered by
# the block B10-retests (gen_comx35_retest_cases.py), not by these cases.
UNTRIED = {"limit:CPOS:%s:%s" % (p, w) for p in ("row", "column") for w in WHAT} | {"error:0:COS:E15", "error:0:CPOS:E29", "error:0:CTONE:E69",
           "error:0:DEFINT:E04", "error:0:DIM:E02", "error:0:SIN:E15", "error:0:SQR:E15", "error:0:STR$:E09", "no_errors:DEFUS:candidate",
           "no_errors:NEW:marked", "feature:LINE_NUMBERS"}

# ---- task 3: (name, probes, covers)
RETURNS = [
    ("SGN", ["PRINT SGN(-7)", "PRINT SGN(0)", "PRINT SGN(7)"], ["return:SGN:range"]),
    ("PEEK", ["POKE(@4500,0)", "PRINT PEEK(@4500)", "POKE(@4500,255)", "PRINT PEEK(@4500)"], ["return:PEEK:range"]),
    ("LEN of a string of 160", ["10 A$=\"0123456789\"", "20 FOR I=1 TO 4", "30 A$=A$+A$", "40 NEXT I", "50 PRINT LEN(A$)", "RUN"], ["return:LEN:range"]),
    ("TAB in an expression", ["PRINT 1+TAB(1)"], ["return:TAB:expression"]),
    ("comparisons 1", ["PRINT 1=1", "PRINT 1=2", "PRINT 1<>1", "PRINT 1<>2"], ["return:=:range", "return:<>:range"]),
    ("comparisons 2", ["PRINT 2>1", "PRINT 1>2", "PRINT 1<2", "PRINT 2<1", "PRINT 1>=1", "PRINT 1<=0"], ["return:>:range", "return:<:range", "return:>=:range", "return:<=:range"]),
]

# ---- task 4: groups of probes (entry, error number, lines)
ERRORS = [
    [("( )", 28, ["PRINT (1+2"]), ("ASC", 1, ["PRINT ASC(5)"]), ("ATN", 15, ["PRINT ATN(1E38)"]), ("CHR$", 37, ["PRINT CHR$()"]), ("COLOR", 67, ["COLOR(1,2)"])],
    [("COS", 15, ["PRINT COS(1E38)"]), ("CPOS", 29, ["CPOS(1)"]), ("CTONE", 69, ["CTONE(1,2)"]), ("DEFINT", 4, ["DEFINT 5"]), ("DIM", 2, ["A(300)=1"])],
    [("DIM", 3, ["DIM B(5)", "DIM B(5)"]), ("EXIT", 10, ["EXIT 1"]), ("EXP", 15, ["PRINT EXP(1E38)"]), ("FIXED", 6, ["FIXED 99"]), ("FOR...TO...STEP", 11, ["FOR I=1 TO 3"])],
    [("FOR...TO...STEP", 12, ["FOR I=1"]), ("FORMAT", 6, ["FORMAT 99"]), ("FVAL", 1, ['PRINT FVAL("A")']), ("FVAL", 17, ['FVAL("1")']), ("GOSUB", 46, ["GOSUB 999"])],
    [("GOTO", 46, ["GOTO 999"]), ("IF...THEN", 16, ["IF 1 PRINT 1"]), ("IF...THEN", 47, ["IF 1=1 REM"]), ("INPUT", 17, ["INPUT A"]), ("INUM", 15, ["PRINT INUM(1E38)"])],
    [("LEN", 20, ["PRINT LEN()"]), ("LEN", 54, ["PRINT LEN(Z$)"]), ("LET", 2, ["Z(5)=1"]), ("LET", 21, ["LET =1"]), ("LET", 34, ["LET A 1"])],
    [("LIST", 23, ["LIST A"]), ("LOG", 8, ["PRINT LOG(-1)"]), ("LOG", 15, ["PRINT LOG(1E38)"]), ("MID$", 25, ["PRINT MID$(A$)"]), ("MOD", 49, ["PRINT MOD(1)"])],
    [("MUSIC", 72, ["MUSIC(1,1)"]), ("NOISE", 71, ["NOISE(1)"]), ("POKE", 29, ["POKE(1)"]), ("PRINT", 30, ["PRINT 1+"]), ("RUN", 46, ["RUN 999"])],
    [("SCREEN", 68, ["SCREEN(1,2)"]), ("SHAPE", 72, ["SHAPE(1)"]), ("SIN", 15, ["PRINT SIN(1E38)"]), ("SQR", 15, ["PRINT SQR(1E38)"]), ("STR$", 9, ["PRINT STR$()"])],
    [("TIME", 29, ["TIME(1,2)"]), ("TIMOUT", 46, ["TIMOUT(1,2)"]), ("TONE", 72, ["TONE(1)"]), ("VOLUME", 70, ["VOLUME(1,2)"]), ("WAIT", 6, ["WAIT(-1)"])],
    [("DATA", 31, ["NEW", "10 DATA 1,,2", "20 READ A", "RUN"]), ("READ", 32, ["NEW", "10 READ A", "RUN"]), ("READ", 18, ["NEW", "10 READ 5", "RUN"])],
    [("NEXT", 26, ["NEW", "10 FOR I=1 TO 2", "20 NEXT J", "RUN"]), ("EXIT", 46, ["NEW", "10 GOSUB 100", "20 END", "100 EXIT 999", "RUN"])],
    [("GOSUB", 13, ["NEW", "10 GOSUB 10", "RUN"])],
]

# ---- task 7: try to make an entry without recorded error fail (entry, probe)
NOERR = [
    [("*", "PRINT 1E38*1E38"), ("+", "PRINT 1E38+1E38"), ("-", "PRINT -1E38-1E38"), ("/", "PRINT 1/0"), ("^", "PRINT 0^-1")],
    [("<", 'PRINT 1<"A"'), (">", 'PRINT "A">1'), ("=", 'PRINT 1="A"'), ("<>", 'PRINT 1<>"A"'), ("<=", 'PRINT 1<="A"')],
    [(">=", 'PRINT 1>="A"'), ("AND", 'PRINT "A" AND 1'), ("OR", "PRINT 1E10 OR 1"), ("XOR", "PRINT -1 XOR 1E10"), ("NOT", 'PRINT NOT("A")')],
    [("ABS", 'PRINT ABS("A")'), ("SGN", 'PRINT SGN("A")'), ("INT", "PRINT INT(1E38)"), ("FNUM", "PRINT FNUM(1E38)"), ("PEEK", "PRINT PEEK(65536)")],
    [("MEM", "PRINT MEM(1)"), ("PI", "PRINT PI(1)"), ("RND", "PRINT RND(-1)"), ("TAB", "PRINT TAB(1)"), ("KEY", "PRINT KEY(1)")],
    [("CLD", "CLD 1"), ("CLS", "CLS 1"), ("DEG", "DEG 1"), ("RAD", "RAD 1"), ("END", "END 1")],
    [("EOD", "EOD 1"), ("EOP", "EOP 1"), ("RESTORE", "RESTORE 999"), ("RETURN", "RETURN"), ("TRACE", "TRACE 9")],
    [("EDIT", "EDIT 9999"), ("DEFUS", "DEFUS 5"), ("NEW", "NEW 1")],
]

# ---- task 5 and 10: (name, lines, covers)
FEATURES = [
    ("array base", ["DIM A(3)", "A(0)=1", "A(1)=2", "PRINT A(1)"], ["feature:ARRAY_BASE"]),
    ("true and false", ["PRINT 1=1", "PRINT 1=2", "IF 1=1 PRINT 7", "IF 1 PRINT 8"], ["feature:TRUE_VALUE", "feature:FALSE_VALUE", "feature:TRUTH_TEST"]),
    ("print zones and separator", ['PRINT 1,2', 'PRINT "A","B"', "PRINT 1:PRINT 2"], ["feature:TAB_ZONE_WIDTH", "feature:MULTIPLE_STATEMENTS", "feature:STATEMENT_SEPARATOR"]),
    ("integer conversion", ["PRINT INT(2.7)", "PRINT INT(-2.7)", "PRINT INUM(2.5)", "PRINT INUM(-2.5)"], ["feature:INTEGER_CONVERSION"]),
    ("FOR runs once", ["NEW", "10 FOR I=5 TO 1", '20 PRINT "IN"', "30 NEXT I", "RUN"], ["feature:FOR_RUNS_ONCE"]),
    ("FOR value after the loop", ["NEW", "10 FOR I=1 TO 3", "20 NEXT I", "30 PRINT I", "RUN"], ["feature:FOR_VALUE_AFTER_LOOP"]),
    ("FOR step and NEXT without a variable", ["NEW", "10 FOR I=3 TO 1 STEP -1", "20 PRINT I", "30 NEXT", "RUN"], ["feature:FOR_STEP", "feature:NEXT_VARIABLE"]),
    ("LET optional and default type", ["A=5", "PRINT A", "PRINT 7/2"], ["feature:LET", "feature:DEFAULT_NUMERIC_TYPE"]),
    ("integer variables and mixed modes", ["DEFINT B", "B=7/2", "PRINT B", "PRINT B+0.5"], ["feature:TYPE_DECLARATION", "feature:MIXED_NUMERIC_MODES"]),
    ("relational signs", ['IF 2>=1 PRINT "A"', 'IF 2=>1 PRINT "B"', 'IF 1<>2 PRINT "C"', 'IF 1><2 PRINT "D"'], ["feature:RELATIONAL_COMPOUND", "feature:RELATIONAL_REVERSED"]),
    ("line numbers", ["NEW", "65534 PRINT 1", "65535 PRINT 2", "LIST"], ["feature:LINE_NUMBERS"]),
]
TYPES = [
    ("FLOAT range", ["PRINT 1.7E38", "PRINT 1.8E38", "PRINT -1.7E38", "PRINT 1E38*10"], ["type:FLOAT:range"]),
    ("FLOAT precision", ["PRINT 1/3", "PRINT 0.1+0.2", "PRINT 1234567.89", "PRINT 16777217"], ["type:FLOAT:precision", "type:FLOAT:bcd"]),
    ("INT32", ["DEFINT A", "A=2147483647", "PRINT A", "A=2147483648", "PRINT A"], ["type:INT32:range", "type:INT32:width", "type:INT32:precision", "type:INT32:bcd"]),
    ("variable names", ["AB=1", "PRINT A", 'A$="X"', 'AB$="Y"', "PRINT A$"], ["variable:FLOAT_VARIABLE:name", "variable:STRING_VARIABLE:name", "type:STRING:suffix"]),
    ("array indices", ["DIM A(2,2)", "A(2,2)=5", "PRINT A(2,2)", 'DIM B$(3)', 'B$(3)="Z"', "PRINT B$(3)"], ["variable:FLOAT_ARRAY:index", "variable:STRING_ARRAY:index"]),
    ("conversions", ["PRINT INT(-2.5)", "PRINT INUM(-2.5)", "PRINT FNUM(2.5)", 'PRINT ASC("A")', "PRINT CHR$(66)"], ["conversion:INT:SINGLE:SINGLE", "conversion:INUM:SINGLE:LONG", "conversion:FNUM:SINGLE:SINGLE", "conversion:ASC:STRING_DYNAMIC:SINGLE", "conversion:CHR$:SINGLE:STRING_DYNAMIC"]),
    ("conversions 2 and parameters", ['PRINT FVAL("12")', "PRINT STR$(12.5)", 'PRINT LEN("A"+"B")', "PRINT ABS(2+3)"], ["conversion:FVAL:STRING_DYNAMIC:SINGLE", "conversion:STR$:SINGLE:STRING_DYNAMIC", "parameter:STR_EXPR:accepts", "parameter:NUM_EXPR:accepts"]),
]

# Errors the machine gave (TESTED rows, 18/12/2026): the probe line that shows each one in a case of this block (the keys are added to the covers of that case)
MACHINE = {"PRINT 1E38*1E38": ["error:0:*:E15"], "PRINT 1E38+1E38": ["error:0:+:E15"], "PRINT -1E38-1E38": ["error:0:-:E15"], "PRINT 1/0": ["error:0:/:E08"],
           "PRINT 0^-1": ["error:0:^:E09"], "PRINT ASC(5)": ["error:0:ASC:E54"], "PRINT CHR$()": ["error:0:CHR$:E09"], "CLD 1": ["error:0:CLD:E42"],
           "CLS 1": ["error:0:CLS:E42"], "DEG 1": ["error:0:DEG:E42"], "RAD 1": ["error:0:RAD:E42"], "EOD 1": ["error:0:EOD:E42"], "EOP 1": ["error:0:EOP:E42"],
           "RESTORE 999": ["error:0:RESTORE:E42"], 'FVAL("1")': ["error:0:FVAL:E42"], "PRINT LEN()": ["error:0:LEN:E01"], "PRINT 1E10 OR 1": ["error:0:OR:E15"],
           "PRINT -1 XOR 1E10": ["error:0:XOR:E15"], "PRINT 1+": ["error:0:PRINT:E09"], 'PRINT TAB(-1);"X"': ["error:0:TAB:E06"], "TIMOUT(1,2)": ["error:0:TIMOUT:E28"],
           "A=2147483648": ["error:0:LET:E44"]}


def main():
    dry = "--dry" in sys.argv
    known = {i["key"] for i in json.load(open(REPORT, encoding="utf-8"))["items"]}
    cases, missing = [], set()

    def add(group, name, keys, cover, why):
        assert all(x == x.upper() for x in keys), "not in capitals: %s" % [x for x in keys if x != x.upper()]
        cover = sorted(set(cover) | {k for x in keys for k in MACHINE.get(x, [])})
        for k in cover:
            if k not in known:
                missing.add(k)
        cases.append({"id": "XB%d %s: %s" % (len(cases) + 1, group, name), "machines": ["box"], "block": BLOCK, "title": "%s: %s" % (group, name),
                      "description": why + " [observation: screenshot; no printer]", "raw_keys": keys, "no_printer": True, "wait_s": 15, "screen_only": True,
                      "covers": [k for k in cover if k in known and k not in UNTRIED]})

    for entry, par, probes, after in LIMITS:
        keys = (["DIM A(255)"] if entry == "LET" else []) + probes + after
        add("limit", "%s %s" % (entry, par), keys, ["limit:%s:%s:%s" % (entry, par, w) for w in WHAT],
            "Task 2: %s, parameter %s: the minimum, one below, the maximum, one above (the recorded limits)." % (entry, par))
    for par, k, probe in CPOS:
        add("limit", "CPOS %s %s" % (par, WHAT[k % 4]), ["CLS", "CPOS" + probe, 'PRINT "X"'], ["limit:CPOS:%s:%s" % (par, WHAT[k])],
            "Task 2: CPOS %s, %s: where does the X appear, or which error?" % (par, WHAT[k]))
    for name, probes, cov in RETURNS:
        add("return", name, probes, cov, "Task 3: the value an entry returns at its ends, or that it is an error.")
    for k, grp in enumerate(ERRORS, start=1):
        keys, cov = [], []
        for entry, num, lines in grp:
            keys += lines
            cov.append("error:0:%s:E%02d" % (entry, num))
        add("error", "group %d (%s)" % (k, ", ".join("%s E%d" % (e, n) for e, n, _ in grp)), keys, cov, "Task 4: one probe per recorded error; the author's guess of what raises it.")
    for k, grp in enumerate(NOERR, start=1):
        add("no error", "group %d (%s)" % (k, " ".join(e for e, _ in grp)), [p for _, p in grp], ["no_errors:%s:%s" % (e, "candidate" if "no_errors:%s:candidate" % e in known else "marked") for e, _ in grp],
            "Task 7: try to make the entry fail; an error means it must not be marked no_errors.")
    for name, lines, cov in FEATURES:
        add("feature", name, lines, cov, "Task 5: does the behaviour match the recorded answer?")
    for name, lines, cov in TYPES:
        add("type", name, lines, cov, "Task 10: types, variables, parameters and conversions of the formal model.")
    print("%d cases; %d keys covered; keys not in the report: %s" % (len(cases), len({k for c in cases for k in c["covers"]}), sorted(missing)))
    for c in cases:
        print("  %-60s %2d keys, %2d lines" % (c["id"][:60], len(c["covers"]), len(c["raw_keys"])))
    if dry:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XB")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
