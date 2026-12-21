"""Appends the block B24-arrays to tests/comx35/tests.json: the mandatory characteristics of arrays and strings (user decision 19/12/2026, feature kinds
32-36 of data/base.sql). Each case runs twice: ids XJ<n>a on V1.00 and XJ<n>b on V1.04 (field `rom`, `dialect` COMX35_BASIC_V104).

  DIM_REQUIREMENT        is an array usable without DIM (numeric A(n), string C$(n)); up to which size
  MAX_ARRAY_DIMENSIONS   DIM with 2, 3, ... 9 subscripts (numeric and string)
  STRINGS_AS_ARRAYS      a string addressed as an array of characters, an array of strings with one more dimension, DIM fixing the length
  SHARED_NAME_SPACE      A and A(1), A$ and A$(1) as one name or two
  FORMAL_PARAMETER_SCOPE not applicable: COMX BASIC has no DEF FN (only DEFINT and DEFUS)

  python tools/testsuite/gen_comx35_arrays_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_arrays_cases.py --dry

Every case: no printer, the screen is the result, 20 s, at most 5 typed lines. Ids XJ are replaced at every run.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
ROM = "comix.1.04_hsdc.1.00_pal.bin"
CODE = "COMX35_BASIC_V104"
Q = '"'
CASES = []


def add(title, keys, why, covers):
    CASES.append((title, keys, why, [c if ":" in c else "feature:" + c for c in covers]))


add("DIM requirement: numeric arrays", ["A(10)=1", "PRINT A(10)", "A(11)=1", "A(1,1)=1", "PRINT A(1)"], "A numeric array used without DIM: size 10 accepted? 11? two subscripts?", ["DIM_REQUIREMENT"])
add("DIM requirement: string arrays", ["C$(10)=" + Q + "X" + Q, "PRINT C$(10)", "C$(11)=" + Q + "X" + Q, "C$(1,1)=" + Q + "X" + Q, "PRINT C$(1)"], "A string array used without DIM.", ["DIM_REQUIREMENT"])
add("max dimensions: 2 to 5 (numeric)", ["DIM A(1,1)", "DIM B(1,1,1)", "DIM C(1,1,1,1)", "DIM D(1,1,1,1,1)", "PRINT 1"], "How many subscripts DIM accepts (error code if refused).", ["MAX_ARRAY_DIMENSIONS"])
add("max dimensions: 6 to 9 (numeric)", ["DIM E(1,1,1,1,1,1)", "DIM F(1,1,1,1,1,1,1)", "DIM G(1,1,1,1,1,1,1,1)", "DIM H(1,1,1,1,1,1,1,1,1)", "PRINT 1"], "Continues the previous case.", ["MAX_ARRAY_DIMENSIONS"])
add("max dimensions: string arrays", ["DIM C$(1,1)", "DIM D$(1,1,1)", "DIM E$(1,1,1,1)", "PRINT 1"], "Subscripts of string arrays.", ["MAX_ARRAY_DIMENSIONS"])
add("string as array of characters", ["A$=" + Q + "BASIC" + Q, "PRINT A$(2)", "PRINT A$(2,3)", "PRINT A$(2 TO 3)", "PRINT LEN(A$)"], "A$(2) is the second element of an array or an error? A$ and A$(2) are the same name or not? Slicing forms.", ["STRINGS_AS_ARRAYS", "SHARED_NAME_SPACE"])
add("array of strings as array of characters", ["DIM D$(2,5)", "D$(1,1)=" + Q + "AB" + Q, "PRINT D$(1,1)", "PRINT D$(1,2)", "PRINT LEN(D$(1,1))"], "A two-subscript string array: one string per pair or a character per pair? Length of an element.", ["STRINGS_AS_ARRAYS", "MAX_ARRAY_DIMENSIONS"])
add("DIM fixes the length of the strings", ["DIM C$(3)", "C$(1)=" + Q + "ABCDEFGHIJ" + Q, "PRINT LEN(C$(1))", "PRINT C$(1)", "PRINT C$(1,2)"], "A string longer than anything declared: kept, cut, or error.", ["STRINGS_AS_ARRAYS"])
add("shared names: numeric", ["A=5", "A(1)=7", "PRINT A", "PRINT A(1)", "PRINT A(0)"], "A and A(1) one variable or two.", ["SHARED_NAME_SPACE"])
add("shared names: after DIM", ["DIM A(3)", "A=9", "PRINT A", "PRINT A(0)", "PRINT A(1)"], "A scalar with the name of a DIMed array.", ["SHARED_NAME_SPACE"])
add("shared names: string", ["A$=" + Q + "X" + Q, "C$(1)=" + Q + "Y" + Q, "PRINT A$", "PRINT C$(1)", "PRINT C$"], "A string and a string array.", ["SHARED_NAME_SPACE"])

# the unary plus (mandatory check, user decision 20/12/2026; request of Organizzazione), appended at the end so that earlier ids stay
U = "mandatory:UNARY_PLUS"
add("unary plus: numbers", ["PRINT +5", "PRINT 3*+2", "A=+5", "PRINT A", "PRINT +(2+3)"], "Is +5 accepted? after an operator, in a LET, before parentheses.", [U])
add("unary plus: signs together", ["PRINT 3++2", "PRINT 3-+2", "PRINT -+2", "PRINT +-2", "PRINT +B"], "Plus followed by plus, minus plus, plus minus, plus a variable not set.", [U])
add("unary plus: precedence and strings", ["PRINT +2^2", "PRINT -+2^2", "PRINT +" + Q + "A" + Q, "A$=+" + Q + "A" + Q, "PRINT 3--2"], "Precedence against the power, on a string, and the unary minus for comparison.", [U])
add("unary plus: integer variables", ["DEFINT I", "I=+5", "PRINT I", "PRINT +I/2", "PRINT 5-+-5"], "An integer stays an integer under the unary plus?", [U])

# second round (20/12/2026): the string case of the shared names used two different names (A$ and C$); and the DIM of a string array was refused (ERR 3) even with one subscript
add("shared names: string, same name", ["A$=" + Q + "X" + Q, "A$(1)=" + Q + "Y" + Q, "PRINT A$", "PRINT A$(1)", "PRINT LEN(A$)"], "A$ and A$(1) with the same name: one string or two.", ["SHARED_NAME_SPACE"])
add("DIM of a string array: sizes", ["DIM C$(10)", "DIM D$(1)", "DIM E$(0)", "DIM F(10)", "PRINT 1"], "Which DIM of a string array with one subscript is accepted (ERR 3 seen for DIM C$(3)).", ["DIM_REQUIREMENT"])


def main():
    cases = []
    for i, (t, k, w, cv) in enumerate(CASES):
        base = {"machines": ["box"], "block": "B24-arrays", "raw_keys": k, "no_printer": True, "wait_s": 20, "screen_only": True}
        cases.append(dict(base, id="XJ%da V1.00 %s" % (i + 1, t), title="V1.00: " + t, description=w + " [observation: screenshot]", covers=cv))
        cases.append(dict(base, id="XJ%db V1.04 %s" % (i + 1, t), title="V1.04: " + t, description=w + " [V1.04 ROM in the box; observation: screenshot]", rom=ROM, dialect=CODE, covers=cv))
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XJ")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
