"""Appends the block B15-v104 to tests/comx35/tests.json: a first look at COMX BASIC V1.04 (ROM comix.1.04_hsdc.1.00_pal.bin). Ids start with XD and are
replaced at every run; nothing else in tests.json is touched. NOT a complete set: the question is whether the pipeline of V1.00 works with this ROM.

  python tools/testsuite/gen_comx35_v104_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_v104_cases.py --dry

Group A (field `rom`): the box of V1.00 with the V1.04 ROM instead of comx35.1.3.bin (no printer, screen only).
Group H (field `base` = "hsdc"): the XML of the High Speed Direct Connect machine of Emma 02 (no box, no cards): PSAVE goes to the VT100 on the serial
line (`vt_show` shows its window). F5 goes to the windows named in `shot_title` (separated by |).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
BLOCK = "B15-v104"
ROM = "comix.1.04_hsdc.1.00_pal.bin"
A = [
    ("banner and PRINT 1+1", ["PRINT 1+1"], 15, "Does the machine start with the V1.04 ROM in the box, and does it type the answer?", {}),
    ("errors 1/0 overflow LEN", ["PRINT 1/0", "PRINT 1E38*1E38", "PRINT LEN()", "PRINT ASC(5)", "NEW 1"], 15, "The first errors of V1.00: same codes (8, 15, 1, 54, 42)?", {}),
    ("DEFINT rounding and DIM", ["DEFINT Z", "A=5.7", "PRINT A", "DIM AB(2)", "A(3,1)=1"], 15, "Integer rounding (6 in V1.00), two-letter name (ERR 5), index outside (ERR 2).", {}),
    ("FOR and GOSUB", ["NEW", "10 N=3", "20 FOR I=1 TO N", "30 N=10", "40 PRINT I", "50 NEXT I", "60 GOSUB 100", "70 END", '100 PRINT "A"', "110 RETURN", "RUN"], 15, "The limit is evaluated once (1 2 3), GOSUB works (A).", {}),
    ("EDIT", ["10 PRINT 1", "EDIT 10"], 15, "EDIT is a changed zone of V1.04: what does it show?", {}),
    ("TOUT and BAUD", ["TOUT", "PRINT 1"], 15, "TOUT alone gave no error in V1.00; in V1.04 the token is BAUD.", {}),
    ("PSAVE with a tape file", ["10 PRINT 1", "PSAVE"], 90, "Does PSAVE write a tape.wav in the box with this ROM?", {"cassette": True}),
]
T = "MC6845|1870|COMX|VIS"
H = [
    ("HSDC banner and PRINT 1+1", ["PRINT 1+1"], 15, "The machine of Emma 02 for V1.04: does F5 reach a window?", {"base": "hsdc", "shot_title": T}),
    ("HSDC PSAVE with VT100 window", ["10 PRINT 1", "PSAVE"], 40, "PSAVE sends the program on the serial line: is anything in the VT100 window? Look at it and at its menu before the case ends.", {"base": "hsdc", "vt_show": True, "shot_title": T}),
    ("HSDC DSAVE with VT100 window", ["A=5", "DSAVE"], 40, "The same for DSAVE.", {"base": "hsdc", "vt_show": True, "shot_title": T}),
]


def main():
    cases = []
    for title, keys, wait, why, extra in A + H:
        d = {"id": "XD%d %s" % (len(cases) + 1, title), "machines": ["box"], "block": BLOCK, "title": title, "description": why + " [observation: screenshot; no printer]",
             "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []}
        if not extra.get("base"):
            d["rom"] = ROM
        d.update(extra)
        cases.append(d)
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XD")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
