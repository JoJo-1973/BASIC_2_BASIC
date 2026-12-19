"""Appends the block B25-float to tests/comx35/tests.json: range and exactness of the floating point type of COMX35_BASIC_V100 (request of comx35, 19/12/2026).

  python tools/testsuite/gen_comx35_float_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_float_cases.py --dry

Cases (box, V1.00, no printer, the screen is the result, 20 s, ids XF, replaced at every run):
  smallest numbers that are not 0 (1E-38, 1E-39, 1E-45, 1E-99), largest (1.7E38, 1.8E38, 3.4E38, 1E39), integers that are exact (16777216, 16777217, 8388608,
  8388609, 33554432) printed and added to. Then the bytes of the simple variables A and B (table at $4300, 4 bytes each, INFERRED by comx35) read with PEEK.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
CASES = [
    ("smallest numbers", ["PRINT 1E-38", "PRINT 1E-39", "PRINT 1E-45", "PRINT 1E-99", "PRINT 0.5E-38"], "The smallest positive number that is not 0: a value, 0 or an error."),
    ("largest numbers", ["PRINT 1.7E38", "PRINT 1.8E38", "PRINT 3.4E38", "PRINT 1E39", "PRINT 1E99"], "The largest number (1.7E38 and 1.8E38 are known), then above it."),
    ("exact integers: printed", ["PRINT 16777216", "PRINT 16777217", "PRINT 8388608", "PRINT 8388609", "PRINT 33554432"], "Which integers are printed exactly: the width of the mantissa."),
    ("exact integers: sums", ["PRINT 16777216+1", "PRINT 16777217-16777216", "PRINT 8388608+1", "PRINT 33554432+2", "PRINT 2^24+1"], "The same by arithmetic: does adding 1 to 2^24 change the value."),
    ("small values and exponents", ["PRINT 1E-10", "PRINT 1E10", "PRINT 0.5", "PRINT 2", "PRINT 4"], "Values used to read the bytes of the format (the PEEK part follows)."),
    ("bytes of A=1, B=0.5", ["A=1", "B=0.5", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
    ("bytes of A=2, B=4", ["A=2", "B=4", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
    ("bytes of A=1E10, B=1E-10", ["A=1E10", "B=1E-10", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
    ("bytes of A=1E38, B=-1", ["A=1E38", "B=-1", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
    ("bytes of A=-0.5, B=16777217", ["A=-0.5", "B=16777217", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
    ("bytes of A=3, B=1E-38", ["A=3", "B=1E-38", "PRINT PEEK(@4300);PEEK(@4301);PEEK(@4302);PEEK(@4303)", "PRINT PEEK(@4304);PEEK(@4305);PEEK(@4306);PEEK(@4307)"], "The four bytes of the simple variables A (@4300) and B (@4304), read with PEEK (layout inferred by comx35)."),
]


def main():
    cases = [{"id": "XF%d %s" % (i + 1, t), "machines": ["box"], "block": "B25-float", "title": t, "description": w + " [observation: screenshot; no printer]",
              "raw_keys": k, "no_printer": True, "wait_s": 20, "screen_only": True, "covers": []} for i, (t, k, w) in enumerate(CASES)]
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XF")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
