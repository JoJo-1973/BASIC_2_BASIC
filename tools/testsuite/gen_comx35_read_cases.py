"""Appends the block B23-read to tests/comx35/tests.json: DATA / READ / RESTORE on the ROM of V1.04 (box) and, as a control, on V1.00.

In B19 every program with `10 DATA 3`, `20 READ B`, `30 PRINT B`, `RUN` gave "ERR CODE 21 AT LINE 20" on V1.04 and printed 3 on V1.00. This block asks what READ does on
V1.04: DATA before and after the READ, two values, a string, RESTORE, READ typed alone, and an empty DATA. Each case runs twice: ids XQ<n>a on V1.04 (field `rom`,
`dialect` COMX35_BASIC_V104) and XQ<n>b on V1.00 (no ROM change, same keys).

  python tools/testsuite/gen_comx35_read_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_read_cases.py --dry

Every case: no printer, the screen is the result, 20 s. Ids XQ are replaced at every run.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
ROM = "comix.1.04_hsdc.1.00_pal.bin"
CODE = "COMX35_BASIC_V104"
CASES = []


def add(title, keys, why):
    CASES.append((title, keys, why))


add("DATA 3, READ B, PRINT B", ["NEW", "10 DATA 3", "20 READ B", "30 PRINT B", "RUN"], "The case of B19 that fails on V1.04.")
add("READ before DATA", ["NEW", "10 READ B", "20 PRINT B", "30 DATA 3", "RUN"], "DATA after the READ.")
add("DATA 3,4 and two READ", ["NEW", "10 DATA 3,4", "20 READ A,B", "30 PRINT A;B", "RUN"], "Two values in one READ.")
add("two READ and RESTORE", ["NEW", "10 DATA 5,6", "20 READ A", "30 RESTORE", "40 READ B", "50 PRINT A;B", "RUN"], "RESTORE then READ again.")
add("DATA string and READ B$", ["NEW", "10 DATA \"X\"", "20 READ B$", "30 PRINT B$", "RUN"], "A text value.")
add("READ typed alone", ["DATA 3", "READ A", "PRINT A", "NEW", "READ A"], "DATA and READ typed in direct mode, then READ with no program.")
add("empty DATA and READ", ["NEW", "10 DATA", "20 READ A", "30 PRINT A", "RUN"], "DATA without values.")
add("READ with no DATA, then DATA at 5", ["NEW", "5 DATA 7", "10 READ A", "20 PRINT A", "RUN"], "DATA on a line before the READ.")

add("abbreviation PR and near misses", ["PR 1+1", "PR \"A\"", "PR", "PRI 1", "P. 1"], "The abbreviation PR of PRINT (database table abbreviation) and strings that are not abbreviations.")
add("symbol ! as REM", ["!HELLO", "NEW", "10 !HELLO", "20 PRINT 2", "LIST", "RUN"], "The symbol ! is replaced by the REM token (database table abbreviation): direct mode, a program line, LIST, RUN.")


def main():
    cases = []
    for i, (t, k, w) in enumerate(CASES):
        base = {"machines": ["box"], "block": "B23-read", "raw_keys": k, "no_printer": True, "wait_s": 20, "screen_only": True}
        a = dict(base, id="XQ%da V1.04 %s" % (i + 1, t), title="V1.04: " + t, description=w + " [V1.04 ROM in the box; observation: screenshot]", rom=ROM, dialect=CODE, covers=[])
        b = dict(base, id="XQ%db V1.00 %s" % (i + 1, t), title="V1.00: " + t, description=w + " [control on V1.00; observation: screenshot]", covers=[])
        cases += [a, b]
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XQ")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
