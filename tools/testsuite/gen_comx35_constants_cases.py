"""Appends the block B22-constants to tests/comx35/tests.json: the numeric constants of COMX35_BASIC_V100 with a base mark (data/comx35.py BASE_MARKS): hexadecimal
`#hh` (8 bits), `@hhhh` (16 bits) and binary `\\10011010\\` (8 bits, closing backslash, error 38 for a bad digit). The database says: "digits limit and letter case
not tested". Ids start with XK; replaced at every run.

  python tools/testsuite/gen_comx35_constants_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_constants_cases.py --dry

Every case: no printer, 4 probes (one screen holds 5), the screen is the result. The backslash typed through the key file is itself an experiment: if the screen
shows another character, the key file does not pass it. The limits asked: number of digits (0, 1, 8, 9), values above the range (#100, @10000), letter case (not testable: capitals only),
characters that are not digits, a missing closing mark, the constant in an expression, in a variable, in a program line (LIST).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
B = "\\"
CASES = []


def add(title, keys, why, wait=20, covers=()):
    CASES.append((title, keys, why, wait, list(covers)))


def bn(x):
    return B + x + B


add("binary: 0, 1, 10011010, 11111111", ["PRINT " + bn("0"), "PRINT " + bn("1"), "PRINT " + bn("10011010"), "PRINT " + bn("11111111")], "Binary constants of 1 and 8 digits: the value printed.", covers=["base:\\:digits", "base:\\:range"])
add("binary: 9 digits, empty, 102, no closing", ["PRINT " + bn("111111111"), "PRINT " + B + B, "PRINT " + bn("102"), "PRINT " + B + "1"], "Nine digits (above 8 bits), no digit, a character that is not a digit (E38?), no closing backslash.", covers=["base:\\:digits", "base:\\:range", "base:\\:invalid"])
add("binary: in an expression", ["PRINT " + bn("1") + "+" + bn("1"), "A=" + bn("101"), "PRINT A", "PRINT " + bn("00000001")], "Binary constants in a sum, in a variable, with leading zeros.", covers=["base:\\:use"])
add("binary: negative, fraction, blank, two", ["PRINT -" + bn("1"), "PRINT " + B + "1.1" + B, "PRINT " + B + " 1" + B, "PRINT " + bn("1") + "1" + B], "Minus sign, a point inside, a blank inside, a closing mark followed by another digit.")
add("hex #: 0, F, FF, F8", ["PRINT #0", "PRINT #F", "PRINT #FF", "PRINT #F8"], "Eight-bit hexadecimal constants.", covers=["base:#:digits", "base:#:range"])
add("hex #: 100, FFF, none, G", ["PRINT #100", "PRINT #FFF", "PRINT #", "PRINT #G"], "Above 8 bits (3 digits), no digit, a letter that is not a digit.", covers=["base:#:digits", "base:#:range", "base:#:invalid"])
add("hex #: in an expression", ["PRINT #FF+1", "A=#10", "PRINT A", "PRINT #A+#B"], "A sum, a variable, two constants. (Lowercase letters cannot be typed: the key file is in capitals.)", covers=["base:#:use"])
add("hex #: negative, fraction, 1G, blank", ["PRINT -#1", "PRINT #F.5", "PRINT #1G", "PRINT # 1"], "Minus sign, a point inside, a bad digit after a good one, a blank after the mark.")
add("hex @: 0, 1, 1F3, FFFF", ["PRINT @0", "PRINT @1", "PRINT @1F3", "PRINT @FFFF"], "Sixteen-bit hexadecimal constants.", covers=["base:@:digits", "base:@:range"])
add("hex @: 10000, FFFFF, none, G", ["PRINT @10000", "PRINT @FFFFF", "PRINT @", "PRINT @G"], "Above 16 bits (5 and 6 digits), no digit, a letter that is not a digit.", covers=["base:@:digits", "base:@:range", "base:@:invalid"])
add("hex @: in an expression", ["PRINT @1F23", "PRINT @FFFF+1", "A=@10", "PRINT A"], "A longer value, a sum, a variable.", covers=["base:@:use"])
add("hex @: negative, fraction, 1G, blank", ["PRINT -@1", "PRINT @1F.5", "PRINT @1G", "PRINT @ 1"], "Minus sign, a point inside, a bad digit after a good one, a blank after the mark.")
add("constants in a program line", ["NEW", "10 PRINT " + bn("101") + ",#F8,@1F3", "LIST", "RUN"], "The three kinds in one program line: LIST shows what is stored, RUN the values.", covers=["base:\\:use", "base:#:use", "base:@:use"])


def main():
    cases = [{"id": "XK%d %s" % (i + 1, t), "machines": ["box"], "block": "B22-constants", "title": t, "description": w + " [observation: screenshot; no printer]",
              "raw_keys": k, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": cv} for i, (t, k, w, wait, cv) in enumerate(CASES)]
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != "B22-constants"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
