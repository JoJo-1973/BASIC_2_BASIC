"""Rerun of the typed probes of B16 (the screen of B16 held 7 probes: the first ones scrolled off, the last ones were cut by the wait time): 4 probes per case, 20 s.\n\nAppends the block B17-words-again to tests/comx35/tests.json: the 22 words of COMX35_BASIC_V100 that have no error row and no `no_errors` mark in the database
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
BLOCK = "B17-words-again"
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


for op in ("<", "<=", "<>", "=", ">", ">="):
    add("relation %s: numbers, text, IF" % op,
        ["PRINT 1%s2" % op, "PRINT 2%s1" % op, 'PRINT "A"%s"B"' % op, 'PRINT "A"%s1' % op, 'PRINT 1%s"A"' % op,
         'IF 1%s2 THEN PRINT "Y"' % op, 'IF "A"%s"B" THEN PRINT "Y"' % op, 'IF "A"%s1 THEN PRINT "Y"' % op],
        "Relation %s of numbers, of texts, of text against number, as a value and after IF: a code, or the value." % op)
add("AND: numbers, text, big values", ["PRINT 1 AND 1", "PRINT 5 AND 3", 'PRINT "A" AND 1', "PRINT 255 AND 1", "PRINT 256 AND 1", "PRINT 32767 AND 1", "PRINT 32768 AND 1", "PRINT 65536 AND 1", "PRINT 1.5 AND 1", "PRINT AND 1"],
    "AND with plain, text, above 255, above 32767, above 65535, fractional operands and a missing left operand.")
add("NOT: numbers, text, big values", ["PRINT NOT 0", "PRINT NOT 1", 'PRINT NOT "A"', "PRINT NOT 255", "PRINT NOT 256", "PRINT NOT 32767", "PRINT NOT 32768", "PRINT NOT 65536", "PRINT NOT 1.5", "PRINT NOT"],
    "NOT with plain, text, above 255, above 32767, above 65535, fractional operands and no operand.")
add("ABS: plain, text, none, 1E38", ["PRINT ABS(-5)", "PRINT ABS(5)", 'PRINT ABS("A")', "PRINT ABS()", "PRINT ABS", "PRINT ABS(1E38)", "PRINT ABS(-1E38)", "PRINT ABS(1,2)"], "ABS: plain use, text argument, no argument, the largest values, two arguments.")
add("INT: plain, text, none, 1E38", ["PRINT INT(2.5)", "PRINT INT(-2.5)", 'PRINT INT("A")', "PRINT INT()", "PRINT INT", "PRINT INT(1E38)", "PRINT INT(-1E38)", "PRINT INT(32768.5)"], "INT: plain use, text argument, no argument, the largest values.")
add("SGN: plain, text, none, 1E38", ["PRINT SGN(5)", "PRINT SGN(-5)", "PRINT SGN(0)", 'PRINT SGN("A")', "PRINT SGN()", "PRINT SGN", "PRINT SGN(1E38)", "PRINT SGN(-1E38)"], "SGN: plain use, text argument, no argument, the largest values.")
add("RND: no argument, 0, negative, text", ["PRINT RND", "PRINT RND(1)", "PRINT RND(10)", "PRINT RND(0)", "PRINT RND(-1)", 'PRINT RND("A")', "PRINT RND()", "PRINT RND(1E38)"], "RND: without argument, with 1 and 10, with 0, negative, text, empty parentheses, 1E38.")
add("PI: plain, with an argument", ["PRINT PI", "PRINT PI*2", "PRINT PI(1)", 'PRINT PI("A")', "PRINT PI()", "A=PI", "PRINT A"], "PI: plain use, in an expression, with an argument, with text, with empty parentheses.")
add("PEEK: plain, negative, big, text, @", ["PRINT PEEK(0)", "PRINT PEEK(16384)", "PRINT PEEK(65535)", "PRINT PEEK(-1)", "PRINT PEEK(65536)", 'PRINT PEEK("A")', "PRINT PEEK(@4400)", "PRINT PEEK(1.5)", "PRINT PEEK()", "PRINT PEEK"],
    "PEEK: plain addresses, negative, above 65535, text, a hexadecimal constant, fractional, no argument.")
add("FNUM: plain, text, empty string, none", ["PRINT FNUM(5)", "PRINT FNUM(2.5)", "PRINT FNUM(-2.5)", 'PRINT FNUM("A")', 'PRINT FNUM("")', 'PRINT FNUM("5")', "PRINT FNUM()", "PRINT FNUM", "PRINT FNUM(1E38)"], "FNUM: plain use, rounding, text, empty string, numeric text, no argument.")
add("EDIT: missing line, text", ["NEW", "10 PRINT 1", "EDIT 99", 'EDIT "A"', "PRINT 7"], "EDIT of a line that does not exist and with a text: the following PRINT 7 shows whether the keyboard is still free.")
add("EDIT: no argument", ["NEW", "10 PRINT 1", "EDIT", "PRINT 7"], "EDIT without a line number.")
add("EDIT: the line given, then Enter", ["NEW", "10 PRINT 1", "EDIT 10", "", "PRINT 7", "LIST"], "EDIT of an existing line closed with Enter: no error, the line is unchanged.")
add("END: plain use and with an argument", P("10 PRINT 1", "20 END") + P("10 PRINT 2", "20 END 5"), "END as the last line and with an argument.")
add("END: inside a loop, and typed alone", P("10 FOR I=1 TO 3", "20 PRINT I", "30 IF I=2 THEN END", "40 NEXT I") + ["END", "PRINT 9"], "END inside a loop (stops at 2?), and END typed alone.")
add("KEY: plain, argument, text", ["PRINT KEY", "PRINT KEY(1)", "PRINT KEY(0)", "PRINT KEY(-1)", "PRINT KEY(256)", 'PRINT KEY("A")', "PRINT KEY()", "A=KEY", "PRINT A"], "KEY: plain use, with arguments out of range, with text, with empty parentheses.")
add("MEM: plain, with an argument", ["PRINT MEM", "PRINT MEM(1)", 'PRINT MEM("A")', "PRINT MEM()", "A=MEM", "PRINT A"], "MEM: plain use, with an argument, with text, with empty parentheses.")
add("RETURN: typed alone and in a program without GOSUB", ["RETURN", "PRINT 1"] + P("10 RETURN"), "RETURN typed alone and in a program without GOSUB.")
add("RETURN: with an argument and the plain use", P("10 GOSUB 100", "20 PRINT 2", "30 END", "100 RETURN 5") + P("10 GOSUB 100", "20 PRINT 3", "30 END", "100 RETURN"), "RETURN with an argument, and the plain use.")
add("TRACE: typed with 1, 0, text, none", ["TRACE 1", "PRINT 1", "TRACE 0", "PRINT 2", 'TRACE "A"', "TRACE", "PRINT 3"], "TRACE with 1 and 0, with a text, without argument.")
add("TRACE: set and cleared by a program", P("10 TRACE 1", "20 PRINT 4", "30 TRACE 0", "40 PRINT 5"), "TRACE set and cleared by the program while it runs.")
add("DEFUS: kinds of argument (last: DEFUS 4400)", ["DEFUS 4400", "PRINT MEM", 'DEFUS "A"', "DEFUS", "DEFUS -1", "DEFUS 65536", "DEFUS 4399", "DEFUS 5000", "PRINT MEM", "DEFUS 4400", "PRINT MEM"],
    "DEFUS with 4400, text, none, negative, above 65535, below 4400, a page value; MEM shows the effect; the case ends with DEFUS 4400.")


def main():
    cases = []
    for title, keys, wait, why in CASES:
        for x in keys:
            assert x == x.upper(), x
        cases.append({"id": "XV%d %s" % (len(cases) + 1, title), "machines": ["box"], "block": BLOCK, "title": title, "description": why + " [observation: screenshot; no printer]",
                      "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": []})
    print("%d cases" % len(cases))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XV")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + cases, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + len(cases)))


if __name__ == "__main__":
    sys.exit(main())
