"""NOT as a function: B17 showed that `NOT x` without parentheses gives E5.\n\nAppends the block B18-not to tests/comx35/tests.json: the 22 words of COMX35_BASIC_V100 that have no error row and no `no_errors` mark in the database
(request of the chat "COMX" of 18/12/2026): each word with the error cases it can plausibly raise AND the plain correct use, so that an error code or "no error"
is seen for each probe. Ids start with XW and are replaced at every run; nothing else in tests.json is touched.

  python tools/testsuite/gen_comx35_words_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_words_cases.py --dry

Every case: no printer, one key line per probe, the screen is the result (screenshot); an error prints ERR CODE n and the next line goes on. The probes
of a word are in the title; the order on the screen is the order of the list. The cases cover nothing new in the coverage report (the words are already
covered as candidates by B08); they give the codes for the error rows.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
BLOCK = "B18-not"
P = lambda *lines: ["NEW"] + list(lines) + ["RUN"]
CASES = []


def add(title, keys, why, wait=15):
    """One screen holds about 24 lines (a probe and its answer take two): a longer list goes in cases of at most 7 keys, titled (a), (b)..."""
    if "NEW" in keys:   # programs and EDIT cases were complete in B16
        return
    wait = 20
    if len(keys) <= 4:
        CASES.append((title, keys, wait, why))
        return
    parts = [keys[i:i + 4] for i in range(0, len(keys), 4)]
    for n, part in enumerate(parts):
        CASES.append(("%s (%s)" % (title, "abcdefgh"[n]), part, wait, why))


add("NOT with parentheses: values", ["PRINT NOT(0)", "PRINT NOT(1)", "PRINT NOT(255)", "PRINT NOT(256)", "PRINT NOT(32767)", "PRINT NOT(32768)", "PRINT NOT(65536)", "PRINT NOT(1.5)", "PRINT NOT(-1)", "PRINT NOT(5)", "PRINT NOT(0)+1", "A=NOT(1)"],
    "NOT as a function (`NOT x` without parentheses gave E5 in B17): plain values, above 255, above 32767, above 65535, fractional, negative.")
add("NOT with parentheses: errors", ['PRINT NOT("A")', "PRINT NOT()", "PRINT NOT(1,2)", "PRINT NOT(1E38)", "PRINT NOT(-1E38)", 'PRINT NOT("")', "IF NOT(0) THEN PRINT 1", "IF NOT(1) THEN PRINT 2"],
    "NOT with a text, no argument, two arguments, the largest values, inside IF.")


def main():
    cases = []
    for title, keys, wait, why in CASES:
        for x in keys:
            assert x == x.upper(), x
        cases.append({"id": "XU%d %s" % (len(cases) + 1, title), "machines": ["box"], "block": BLOCK, "title": title, "description": why + " [observation: screenshot; no printer]",
                      "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []})
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XU")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
