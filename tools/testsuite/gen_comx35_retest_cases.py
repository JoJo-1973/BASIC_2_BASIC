"""Appends the block B10-retests to tests/comx35/tests.json: one probe per case, for the probes of B08-coverage and B09-mysteries that
gave no readable answer on 18/12/2026 (the screen was cut by COS/SIN or EDIT, CPOS garbled, line numbers garbled, @1F3 not accepted,
GOSUB recursion). Ids start with XT and are replaced at every run; nothing else in tests.json is touched.

  python tools/testsuite/gen_comx35_retest_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_retest_cases.py --dry

Every case: no printer, keys typed one per line, screen is the result (screenshot). CPOS and line numbers are tried inside a program that
ends in GOTO 40 so that no READY prompt overwrites the picture; COS, SIN and GOSUB recursion wait 60 s.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
REPORT = os.path.join(ROOT, "tests", "coverage", "COMX35_BASIC_V100.json")
BLOCK = "B10-retests"
TAPE_BLOCK = "B11-tape"
NAMES = os.path.join(ROOT, "tests", "comx35", "names.json")
WHAT = ("min", "below min", "max", "above max")

CPOS = [("row", 0, "(0,1)"), ("row", 1, "(-1,1)"), ("row", 2, "(23,1)"), ("row", 3, "(24,1)"), ("row", None, "(1,1)"),
        ("column", 0, "(1,0)"), ("column", 1, "(1,-1)"), ("column", 2, "(1,39)"), ("column", 3, "(1,40)")]
# (name, keys, wait_s, covers, why)
SINGLE = [
    ("COS(1E38)", ["PRINT COS(1E38)"], 60, ["error:0:COS:E15"], "The first probe of B08 group 2 left the machine busy for more than 15 s: wait 60 s."),
    ("SIN(1E38)", ["PRINT SIN(1E38)"], 60, ["error:0:SIN:E15"], "Same for SIN."),
    ("SQR(1E38)", ["PRINT SQR(1E38)"], 15, ["error:0:SQR:E15"], "Was behind SIN in B08."),
    ("STR$()", ["PRINT STR$()"], 15, ["error:0:STR$:E09"], "Was behind SIN in B08."),
    ("CPOS(1)", ["CPOS(1)"], 15, ["error:0:CPOS:E29"], "Was behind COS in B08."),
    ("CTONE(1,2)", ["CTONE(1,2)"], 15, ["error:0:CTONE:E69"], "Was behind COS in B08."),
    ("DEFINT 5", ["DEFINT 5"], 15, ["error:0:DEFINT:E04"], "Was behind COS in B08."),
    ("A(300)=1", ["A(300)=1"], 15, ["error:0:DIM:E02"], "Was behind COS in B08 (an array that is not dimensioned, index 300)."),
    ("EDIT 9999 alone", ["EDIT 9999"], 15, [], "In B08 the editor swallowed DEFUS and NEW: what does EDIT of a missing line show?"),
    ("DEFUS 5", ["DEFUS 5"], 15, ["no_errors:DEFUS:candidate"], "Was behind EDIT in B08."),
    ("NEW 1", ["NEW 1"], 15, ["no_errors:NEW:marked"], "Was behind EDIT in B08."),
    ("line 65534", ["NEW", "65534 PRINT 1", "LIST"], 15, ["feature:LINE_NUMBERS"], "Highest line numbers, one line at a time (B08 was garbled)."),
    ("line 65535", ["NEW", "65535 PRINT 2", "LIST"], 15, [], "Highest line number."),
    ("line 65536", ["NEW", "65536 PRINT 3", "LIST"], 15, [], "One above."),
    ("GOSUB recursion", ["NEW", "10 GOSUB 10", "RUN"], 60, [], "B08 showed no error in 15 s (E13 expected): wait 60 s."),
    ("LET with @ and four digits", ["LET C=@01F3", "PRINT C"], 15, [], "B09: LET C=@1F3 gave ERR CODE 27; does @01F3 work?"),
    ("PRINT @1F3", ["PRINT @1F3"], 15, [], "Same prefix in PRINT, three digits."),
    ("PRINT @01F3", ["PRINT @01F3"], 15, [], "Same prefix in PRINT, four digits."),
]


def main():
    dry = "--dry" in sys.argv
    known = {i["key"] for i in json.load(open(REPORT, encoding="utf-8"))["items"]}
    cases, missing = [], set()

    def add(name, keys, wait, cover, why):
        for k in cover:
            if k not in known:
                missing.add(k)
        cases.append({"id": "XT%d %s" % (len(cases) + 1, name), "machines": ["box"], "block": BLOCK, "title": name,
                      "description": why + " [observation: screenshot; no printer]", "raw_keys": keys, "no_printer": True, "wait_s": wait,
                      "screen_only": True, "covers": [k for k in cover if k in known]})

    for par, k, probe in CPOS:
        cover = [] if k is None else ["limit:CPOS:%s:%s" % (par, WHAT[k])]
        add("CPOS %s %s" % (par, probe), ["NEW", "10 CLS", "20 CPOS" + probe, '30 PRINT "X"', "40 GOTO 40", "RUN"], 40 if probe == "(1,40)" else 15, cover,
            "Where does the X appear (row 0 is the top row)? Row %s with column 1, or column %s with row 1." % (probe, probe))
    for name, keys, wait, cover, why in SINGLE:
        add(name, keys, wait, cover, why)
    # B11-tape: the tape written by a case is read by another one (PSAVE -> PLOAD, DSAVE -> DLOAD). A case that reads the tape of another needs its
    # file id (names.json, made by --export): the first run of this script writes the saving cases, the second (after an export) the loading one.
    names = json.load(open(NAMES, encoding="utf-8"))["cases"] if os.path.exists(NAMES) else {}

    def tape(name, keys, why, **kw):
        cases.append({"id": "XT%d %s" % (len(cases) + 1, name), "machines": ["box"], "block": TAPE_BLOCK, "title": name, "description": why + " [observation: screenshot; no printer]",
                      "raw_keys": keys, "no_printer": True, "wait_s": 40, "screen_only": True, "covers": [], **kw})
    tape("PLOAD of the tape of C241", ["NEW", "PLOAD", "LIST", "RUN"], "C241 saved `10 PRINT 1` with PSAVE: does PLOAD bring it back (LIST, RUN)? Do not run C241 again before this case.", cassette_dir="C241")
    tape("DSAVE with variables", ["A=5", "B=7", "DSAVE"], "Saves two variables to a tape file in the folder of the case.", cassette=True)
    src = names.get("XT%d DSAVE with variables" % (len(cases)))
    if src:
        tape("DLOAD of the tape of the DSAVE case", ["PRINT A", "DLOAD", "PRINT A,B"], "A is 0 before DLOAD; are A=5 and B=7 back after it? Do not run %s again before this case." % src, cassette_dir=src)
    else:
        print("DLOAD case not written: run suite.py comx35 --export, then this script again")
    # B12-input: the form of the INPUT example of the manual without the semicolon (comx35, 18/12/2026: `INPUT "NAME" A$`; the `;` gave ERR CODE 21).
    # These cases come after the tape cases so that the ids XT of the earlier ones do not move.
    for name, prog, why in (("INPUT prompt without a separator", ['10 INPUT "NAME" A$', "20 PRINT A$"], 'The example of the manual written as `INPUT "NAME" A$`: prompt, answer JOHN, then PRINT A$.'),
                            ("INPUT prompt with a comma", ['10 INPUT "NAME",A$', "20 PRINT A$"], "The same with a comma after the prompt.")):
        cases.append({"id": "XT%d %s" % (len(cases) + 1, name), "machines": ["box"], "block": "B12-input", "title": name, "description": why + " [observation: screenshot; no printer]",
                      "raw_keys": ["NEW"] + prog + ["RUN", "JOHN"], "no_printer": True, "wait_s": 15, "screen_only": True, "covers": []})
    # B13-tape2: why did DLOAD bring back nothing (C245: A and B stayed 0)? Pairs: an array typed directly; variables set by a program. The loading
    # case of a pair needs the file id of the saving case (names.json): written after an export.
    pairs = (("DSAVE of an array", ["DIM A(2)", "A(1)=5", "A(2)=7", "DSAVE"], "DLOAD of the array", ["DIM A(2)", "PRINT A(1),A(2)", "DLOAD", "PRINT A(1),A(2)"]),
             ("DSAVE of variables set by a program", ["NEW", "10 A=5", "20 B=7", "30 DSAVE", "RUN"], "DLOAD in a program", ["NEW", "10 PRINT A,B", "20 DLOAD", "30 PRINT A,B", "RUN"]))
    for sname, skeys, lname, lkeys in pairs:
        cases.append({"id": "XT%d %s" % (len(cases) + 1, sname), "machines": ["box"], "block": "B13-tape2", "title": sname, "description": "C245: DLOAD left A and B at 0. [observation: screenshot; no printer]",
                      "raw_keys": skeys, "no_printer": True, "wait_s": 40, "screen_only": True, "covers": [], "cassette": True})
        src = names.get("XT%d %s" % (len(cases), sname))
        if src:
            cases.append({"id": "XT%d %s" % (len(cases) + 1, lname), "machines": ["box"], "block": "B13-tape2", "title": lname, "description": "Reads the tape of %s. Do not run %s again before this case. [observation: screenshot; no printer]" % (src, src),
                          "raw_keys": lkeys, "no_printer": True, "wait_s": 40, "screen_only": True, "covers": [], "cassette_dir": src})
        else:
            print("loading case %r not written: export first, then run this script again" % lname)
    print("%d cases; keys not in the report: %s" % (len(cases), sorted(missing)))
    if dry:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") not in (BLOCK, TAPE_BLOCK)]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
