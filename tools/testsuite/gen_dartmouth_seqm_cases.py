"""Appends to tests/dartmouth/tests.json the DTSS-Win cases of the suite seqM asked by the chat Dartmouth (message 2026-12-31-1300; block `Z-seqm`,
ids `M<n> ...`): group 1 line length (PRINT label, LET formula, REM, IF...THEN at 78..200 characters, number included), group 2 T1403 with its jump
target defined, group 3 characters that are not letters, digits, blanks, quotes or the usual signs in four places, group 5 EXP near the limits.
Group 4 (procedures) is manual: tests/PROCEDURE.md, item 2e. The six programs that print nothing (group 2) are added to the batch by name
(dtss_queue.py --names). Each case is an observation: expected = what DTSS-Win prints.

Rule: a generator removes only the cases of its own block (D-0524). Programs already in tests.json (same text) are not added again.

  python tools/testsuite/gen_dartmouth_seqm_cases.py --dry
  python tools/testsuite/gen_dartmouth_seqm_cases.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "dartmouth", "tests.json")
BLOCK = "Z-seqm"
SRC = "Request of the chat Dartmouth, message 2026-12-31-1300 (suite seqM); expected = OBSERVED on DTSS-Win (compiler of February 1965)"
OBS = " [observation: expected = what DTSS-Win prints]"
CASES = []   # (what, tags, lines, extra)


def add(what, tags, body, **extra):
    lines = [b if b[:1].isdigit() else "%d %s" % (10 * (i + 1), b) for i, b in enumerate(body)]
    if not any(l.split(" ", 1)[1:2] == ["END"] for l in lines):
        lines.append("%d END" % (10 * len(lines) + 10))
    CASES.append((what, tags, lines, extra))


def pattern(n):
    return ("1234567890" * 30)[:n]


# group 1: lines of L characters, the line number counted; the digits show where a line is cut or changed
for L in (78, 79, 80, 81, 82, 83, 84, 85, 90, 100, 150, 200):
    head = '10 PRINT "'
    add("line of %d characters: PRINT with a label" % L, ["LINE_MAX_CHARS"], [head + pattern(L - len(head) - 1) + '"'])
    head = "10 LET A = "
    add("line of %d characters: LET with a formula" % L, ["LINE_MAX_CHARS"], [head + " " * ((L - len(head) - 1) % 2) + "1" + "+1" * ((L - len(head) - 1) // 2), "20 PRINT A"])
    head = "10 REM "
    add("line of %d characters: REM" % L, ["LINE_MAX_CHARS"], [head + pattern(L - len(head)), "20 PRINT 1"])
    add("line of %d characters: IF...THEN" % L, ["LINE_MAX_CHARS"], ["10 IF 1 = 1" + " " * (L - len("10 IF 1 = 1 THEN 30")) + " THEN 30", "20 PRINT 0", "30 PRINT 1"])
# group 2: T1403 with the target defined (the original T1403 jumps to line 50 and never reaches line 40: K stays 0 and the loop never ends)
add("a FOR left by a jump to a line that exists, and entered again", ["T1403"], ["FOR I = 1 TO 3", "IF I = 2 THEN 40", "NEXT I", "LET K = K + 1", "IF K < 3 THEN 10", "PRINT I; K"])
# group 3: characters
for ch in ["@", "%", "#", "[", "]", "\\", "{", "}", "~", "!", "?", "_", "|", "`", "^", "&", "'"]:
    add("character %s in a PRINT label" % ch, ["ILLEGAL_CHARACTER"], ['PRINT "A%sB"' % ch])
    add("character %s outside quotes in a PRINT" % ch, ["ILLEGAL_CHARACTER"], ["PRINT 1 %s 2" % ch])
    add("character %s at the start of a line" % ch, ["ILLEGAL_CHARACTER"], ["%s PRINT 1" % ch])
    add("character %s in a REM" % ch, ["ILLEGAL_CHARACTER"], ["REM A%sB" % ch, "PRINT 1"])
# group 5: EXP near the limits
for x in ("176.74", "176.76", "177.43", "177.45", "-169.02", "-169.06", "-169.10", "-169.12", "-169.14", "-169.18", "-169.22"):
    add("EXP(%s) alone" % x, ["EXP"], ["PRINT %s; EXP(%s)" % (x, x)])
add("EXP in a loop: positive values", ["EXP"], ["FOR I = 1 TO 4", "READ X", "PRINT X; EXP(X)", "NEXT I", "DATA 176.74, 176.76, 177.43, 177.45"])
add("EXP in a loop: negative values", ["EXP"], ["FOR I = 1 TO 7", "READ X", "PRINT X; EXP(X)", "NEXT I", "DATA -169.02, -169.06, -169.10, -169.12, -169.14, -169.18, -169.22"])


def build():
    out = []
    for n, (what, tags, lines, extra) in enumerate(CASES, 1):
        c = {"id": "M%d %s" % (n, what), "machines": ["3"], "lines": lines, "title": what,
             "description": "Suite seqM: %s." % what + OBS, "source": SRC, "covers": [], "tags": tags}
        c.update(extra)
        out.append(c)
    return out


def key(c):
    return "\n".join(x.replace("\u2191", "^") for x in c["lines"])


def main(argv):
    cases = json.load(open(PATH, encoding="utf-8"))
    cases = [c for c in cases if c.get("block") != BLOCK]
    seen = {key(c) for c in cases}
    new, dup = [], 0
    for c in build():
        k = key(c)
        if k in seen:
            dup += 1
            continue
        seen.add(k)
        c["block"] = BLOCK
        new.append(c)
    print("%d cases built, %d already in tests.json (same program), %d to add" % (len(new) + dup, dup, len(new)))
    if "--dry" in argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(cases + new, indent=1, ensure_ascii=False) + "\n")
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
