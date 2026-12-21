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
# second round (20/12/2026): the first PEEK cases printed the bytes without a separator (e.g. 162212249), so the split in four numbers is ambiguous: same values, with a space between the bytes
_P = ['PRINT PEEK(@4300);" ";PEEK(@4301);" ";PEEK(@4302);" ";PEEK(@4303)', 'PRINT PEEK(@4304);" ";PEEK(@4305);" ";PEEK(@4306);" ";PEEK(@4307)']
for _a, _b in (("1", "0.5"), ("1E10", "1E-10"), ("1E38", "-1"), ("-0.5", "16777217"), ("3", "1E-38"), ("0.1", "100")):
    CASES.append(("bytes with spaces: A=%s, B=%s" % (_a, _b), ["A=" + _a, "B=" + _b] + _P, "Same as the PEEK cases above, the four bytes of A (@4300) and B (@4304) separated by spaces."))
# third round (20/12/2026): the first byte of A (@4300) is always 13 (a CR written there?), so the floats are stored in B (@4304) and C (@4308): the exponent byte is readable.
_Q = ['PRINT PEEK(@4304);" ";PEEK(@4305);" ";PEEK(@4306);" ";PEEK(@4307)', 'PRINT PEEK(@4308);" ";PEEK(@4309);" ";PEEK(@4310);" ";PEEK(@4311)']
for _b, _c in (("1", "0.5"), ("1E10", "1E-10"), ("1/3", "2/3"), ("0.3", "0.1+0.2"), ("123456789", "16777215"), ("0", "-3"), ("1E38", "-1"), ("1.7E38", "1E-38"), ("-100", "100"), ("1E-37", "1E-39")):
    CASES.append(("bytes of B and C: B=%s, C=%s" % (_b, _c), ["B=" + _b, "C=" + _c] + _Q, "The four bytes of B (@4304) and C (@4308), separated by spaces; exponent byte, then sign bit and 23 bits of fraction (rounded?)."))
CASES.append(("bytes of A and B: B first, then A", ["B=2", "A=2"] + _P, "The byte @4300 of A when A is assigned after B (is it always 13?)."))
CASES.append(("bytes of A with nothing assigned", ["PRINT PEEK(@4300);" + '" ";PEEK(@4301);" ";PEEK(@4302);" ";PEEK(@4303)'], "@4300-@4303 on a fresh machine (A not used)."))
CASES.append(("bytes of A=1 read twice", ["A=1", "PRINT PEEK(@4300)", "PRINT PEEK(@4300)", "A=5", "PRINT PEEK(@4300);" + '" ";PEEK(@4301);" ";PEEK(@4302);" ";PEEK(@4303)'], "Does the first byte of A change with a PRINT in between?"))


# fourth round (20/12/2026): the addresses after @4309 were wrong: @ is hexadecimal, so @4310/@4311 are $4310/$4311, not the bytes 3 and 4 of C ($430A/$430B). C is read again with the right addresses.
_R = ['PRINT PEEK(@4304);" ";PEEK(@4305);" ";PEEK(@4306);" ";PEEK(@4307)', 'PRINT PEEK(@4308);" ";PEEK(@4309);" ";PEEK(@430A);" ";PEEK(@430B)']
for _b, _c in (("1E10", "1E-10"), ("1/3", "2/3"), ("0.3", "0.1+0.2"), ("123456789", "16777215"), ("1.7E38", "1E-38"), ("0.1", "100")):
    CASES.append(("bytes of B and C, C read at @4308-@430B: B=%s, C=%s" % (_b, _c), ["B=" + _b, "C=" + _c] + _R, "The four bytes of B (@4304) and of C (@4308, @4309, @430A, @430B), hexadecimal addresses."))
# the first byte of A: 13 in a long PRINT, 129 in a PRINT of its own (C1147)
CASES.append(("byte @4300 in a short PRINT list", ["A=1", 'PRINT PEEK(@4300);" ";PEEK(@4301)'], "A=1: the exponent byte (129) with two items in the list."))
CASES.append(("byte @4300 after another item", ["A=1", 'PRINT PEEK(@4304);" ";PEEK(@4300)'], "A=1: @4300 as the second item."))
CASES.append(("byte @4300 after a constant", ["A=1", 'PRINT 1;" ";PEEK(@4300)'], "A=1: @4300 after a constant."))
CASES.append(("byte @4300 twice", ["A=1", "PRINT PEEK(@4300);PEEK(@4300)"], "A=1: @4300 twice without a separator."))
CASES.append(("byte @4300 in the long list, A=7", ["A=7"] + _P[:1], "The first item of a list of four, A=7: 13 or 129+2 = 131?"))


# fifth round (20/12/2026): the first byte of A reads 13 in a PRINT list of 4 items (C1051-C1056, C1169) and 129 in the short ones (C1165-C1168). Is it the length of the typed line (more than 40 characters, the screen width)?
CASES.append(("byte @4300 through a variable", ["A=7", "P=PEEK(@4300)", "PRINT P"], "A=7: the exponent byte read in a short statement and printed afterwards (131 expected)."))
for _k in (4, 8, 9, 18):
    _ln = 'PRINT PEEK(@4300);"' + " " * _k + '";PEEK(@4301)'
    CASES.append(("byte @4300 in a typed line of %d characters" % len(_ln), ["A=7", _ln], "A=7: the first item of a line of %d characters (131 96 expected; 13 if the length matters)." % len(_ln)))
_ln = 'PRINT PEEK(@4301);"' + " " * 18 + '";PEEK(@4300)'
CASES.append(("byte @4300 as the last item of a line of %d characters" % len(_ln), ["A=7", _ln], "A=7: @4300 at the end of a long line."))


# sixth round (20/12/2026): the first byte of A is 131 in lines of up to 50 characters (C1174-C1179) and 13 (CR) in the line of 65 characters of the PRINT list of four items. Hypothesis: the line buffer overlaps the variable table and the CR that ends the line lands at @4300
# when the line has 65 characters (the buffer would start at @42BF); a longer line writes the CR and its characters over A, B ... Lines of 60-90 characters, A=7 (131 96 0 0), the bytes @4300-@4302 are printed.
for _L in (60, 62, 63, 64, 65, 66, 67, 68, 70, 80, 90):
    _k = _L - 49 + 1
    _ln = 'PRINT PEEK(@4300);"' + " " * _k + '";PEEK(@4301);" ";PEEK(@4302)'
    assert len(_ln) == _L, (len(_ln), _L)
    CASES.append(("variable table and a typed line of %d characters" % _L, ["A=7", _ln], "A=7 (131 96 0 0): the bytes @4300, @4301 and @4302 read by a line of %d characters; 13 where the end of the line was written?" % _L))


# seventh round (20/12/2026): the PEEKs @4300-@4302 read the typed line itself: the CR that ends it is at @4300 for 62 characters, @4301 for 63, @4302 for 64 (C1183-C1185), so the line buffer starts at @42C2 and overlaps the variable table.
# Does a long typed line destroy the variables A, B, C ...? A..H are set (1..8), a long REM line is typed (direct or numbered), then A..I are printed.
_SET = "A=1:B=2:C=3:D=4:E=5:F=6:G=7:H=8"
_PR = 'PRINT A;" ";B;" ";C;" ";D;" ";E;" ";F;" ";G;" ";H'
for _L in (50, 70, 94):
    CASES.append(("variables after a typed REM line of %d characters" % _L, [_SET, "REM " + "X" * (_L - 4), _PR], "A=1 ... H=8, then a REM line of %d characters (direct), then the values: 1 2 3 4 5 6 7 8 if nothing is destroyed." % _L))
CASES.append(("variables after a numbered REM line of 94 characters", [_SET, "10 REM " + "X" * 87, _PR], "As above with the numbered line 10 REM (94 characters in all)."))
CASES.append(("variables after a typed line of 94 characters with a calculation", [_SET, 'Z=1+1:' + "REM " + "X" * 84, _PR], "As above, a line with two statements of 94 characters."))


# eighth round (21/12/2026): C1193-C1197 printed garbage for A and B even after a REM line of 50 characters, and ERR CODE 9 followed the line "A=1:B=2:...": the colon may not separate statements.
# The assignments are typed one per line here; first a check of the colon.
CASES.append(("the colon between two statements", ["A=1:B=2", 'PRINT A;" ";B'], "Does `A=1:B=2` run (ERR CODE 9 in C1193-C1197)? 1 2 expected if it does."))
_PR2 = 'PRINT A;" ";B;" ";C;" ";D;" ";E;" ";F;" ";G;" ";H'
_AS = ["A=1", "B=2", "C=3", "D=4", "E=5", "F=6", "G=7", "H=8"]
CASES.append(("variables, no long line", _AS + [_PR2], "A=1 ... H=8 on separate lines, then the values: 1 2 3 4 5 6 7 8."))
for _L in (30, 50, 62, 70, 94):
    CASES.append(("variables after a typed REM line of %d characters, one assignment per line" % _L, _AS + ["REM " + "X" * (_L - 4), _PR2], "A=1 ... H=8 one per line, then a direct REM line of %d characters, then the values: 1 2 3 4 5 6 7 8 if nothing is destroyed." % _L))


# ninth round (21/12/2026): `A=1:B=2` works (C1198), so the ERR CODE 9 of C1193-C1197 came from the longer line. With the assignments on separate lines A and B are garbage already with a PRINT line of 49 characters (C1199-C1204: A -.23118E+24, B .12037E-34);
# a REM line of 62 characters destroys A-D, of 70 A-F, of 94 A-H. Map of the memory: the program that dumps $42B0-$432F is typed first, then a long REM line of numbered characters (the digits show the offset), then RUN
# (the short RUN line overwrites only the first characters of the buffer).
_DUMP = ["10 FOR N=0 TO 127", 'PRINT PEEK(@42B0+N);" ";'.join(["20 ", ""]), "30 NEXT"]
for _L in (94, 50):
    _txt = "REM " + ("0123456789" * 10)[: _L - 4]
    CASES.append(("memory $42B0-$432F after a typed REM line of %d characters" % _L, ["A=1", "B=2"] + _DUMP + [_txt, "RUN"],
                  "The 128 bytes from $42B0 printed after a REM line of %d characters (ASCII 48-57 are the digits of the line, 82 69 77 32 = REM ); A=1 and B=2 at $4300 (129 0 0 0 128 0 0 0) if they are intact." % _L))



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
