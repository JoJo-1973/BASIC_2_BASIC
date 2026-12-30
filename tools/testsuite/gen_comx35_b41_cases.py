"""Block B41-usbfunc (ids XO...): the function form of USB HEX, USB BIN, USB INP, USB EF and USB POS, and six plotter cases repeated with the ROM reload step.
The syntax file (data/sources/comx35/COMX_SB_usb_syntax_for_tests.csv, comx35_syntax_notation.csv) says: STR = USB HEX (value), STR = USB BIN (value), INT = USB INP (port),
INT = USB EF (flag), INT = USB POS (row, column). Block B33 used the statement form and got NON-EXECUTABLE FUNCTION ENCOUNTERED for every argument.
Ranges from the manual: INP port 1 to 7 (p. 25), EF flag 1 to 4 (p. 25), POS row 0 at the top, column 0 at the left (p. 50); HEX and BIN: no range stated.
Superboard preset for the five functions (short wait, 12 s); box with the plotter for the six plotter cases (hand run, queue RUN_QUEUE_HOLD2.ps1).
Results go into data/sources/comx35/coverage_usbfunc.csv. Observation: the screenshot."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
SB = dict(base="superboard", shot_title=T)
CASES = []
COUNT = [0]
BLOCK = "B41-usbfunc"


def add(entry, prop, title, keys, wait=12, **ex):
    COUNT[0] += 1
    c = {"id": "XO%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": BLOCK, "title": "%s: %s" % (entry, title),
         "description": "Function form, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


def conv(word, vals):
    e = "USB " + word
    for v, p, t in vals:
        add(e, p, t, [CL, "PRINT USB %s(%s)" % (word, v)], **SB)
    add(e, "SYNTAX", "no argument: empty parentheses", [CL, "PRINT USB %s()" % word], **SB)
    add(e, "SYNTAX", "no parentheses and no argument", [CL, "PRINT USB %s" % word], **SB)
    add(e, "SYNTAX", "without parentheses", [CL, "PRINT USB %s 5" % word], **SB)
    add(e, "SYNTAX", "one argument too many", [CL, "PRINT USB %s(5,5)" % word], **SB)
    add(e, "SYNTAX", "a string", [CL, 'PRINT USB %s("A")' % word], **SB)
    add(e, "EFFECT", "variable as the argument", [CL, "A=5", "PRINT USB %s(A)" % word], **SB)
    add(e, "EFFECT", "result assigned to a string variable", [CL, "A$=USB %s(5)" % word, "PRINT A$"], **SB)
    add(e, "EFFECT", "inside a program line", ["NEW", "10 PRINT USB %s(5)" % word, CL, "RUN"], **SB)


conv("HEX", [("0", "LIMITS", "lowest 0"), ("255", "EFFECT", "255"), ("65535", "LIMITS", "65535"), ("65536", "LIMITS", "65536"), ("-1", "LIMITS", "below zero -1"),
             ("0.5", "LIMITS", "a decimal number")])
conv("BIN", [("0", "LIMITS", "lowest 0"), ("255", "EFFECT", "255"), ("256", "LIMITS", "256"), ("65535", "LIMITS", "65535"), ("-1", "LIMITS", "below zero -1"),
             ("0.5", "LIMITS", "a decimal number")])


def one(word, lo, hi, what):
    e = "USB " + word
    for v, p, t in ((lo, "LIMITS", "lowest %s" % lo), (hi, "LIMITS", "highest %s" % hi), (lo - 1, "LIMITS", "below the lowest %s" % (lo - 1)), (hi + 1, "LIMITS", "above the highest %s" % (hi + 1)),
                    (str(lo) + ".5", "LIMITS", "a decimal number")):
        add(e, p, t, [CL, "PRINT USB %s(%s)" % (word, v)], **SB)
    add(e, "SYNTAX", "no argument: empty parentheses", [CL, "PRINT USB %s()" % word], **SB)
    add(e, "SYNTAX", "without parentheses", [CL, "PRINT USB %s %d" % (word, lo)], **SB)
    add(e, "SYNTAX", "one argument too many", [CL, "PRINT USB %s(%d,%d)" % (word, lo, lo)], **SB)
    add(e, "SYNTAX", "a string", [CL, 'PRINT USB %s("A")' % word], **SB)
    add(e, "EFFECT", "variable as the argument", [CL, "A=%d" % lo, "PRINT USB %s(A)" % word], **SB)
    add(e, "EFFECT", "inside a program line", ["NEW", "10 PRINT USB %s(%d)" % (word, lo), CL, "RUN"], **SB)


one("INP", 1, 7, "port")
one("EF", 1, 4, "flag")
# POS (row, column): the top left character is an A
A00 = [CL, "CPOS(0,0):PRINT " + Q + "A" + Q]
for a, p, t in (("0,0", "EFFECT", "row 0, column 0 (the A at the top left)"), ("23,39", "LIMITS", "row 23, column 39 (last)"), ("24,0", "LIMITS", "row 24"),
                ("0,40", "LIMITS", "column 40"), ("-1,0", "LIMITS", "row -1"), ("0,-1", "LIMITS", "column -1"), ("0.5,0", "LIMITS", "a decimal row")):
    add("USB POS", p, t, A00 + ["PRINT USB POS(%s)" % a], **SB)
add("USB POS", "SYNTAX", "no argument: empty parentheses", A00 + ["PRINT USB POS()"], **SB)
add("USB POS", "SYNTAX", "one argument only", A00 + ["PRINT USB POS(0)"], **SB)
add("USB POS", "SYNTAX", "three arguments", A00 + ["PRINT USB POS(0,0,0)"], **SB)
add("USB POS", "SYNTAX", "without parentheses", A00 + ["PRINT USB POS 0,0"], **SB)
add("USB POS", "SYNTAX", "a string row", A00 + ['PRINT USB POS("A",0)'], **SB)
add("USB POS", "EFFECT", "variables as the arguments", A00 + ["R=0:C=0", "PRINT USB POS(R,C)"], **SB)
add("USB POS", "EFFECT", "inside a program line", ["NEW", "10 CPOS(0,0):PRINT " + Q + "A" + Q, "20 PRINT USB POS(0,0)", CL, "RUN"], **SB)

# plotter: program form that worked in B38 (CARD P3, FF 0, CALL (@C050)), late RUN, the user takes the screenshot of the plotter window
PL = dict(base="box", shot_title=T, no_printer=False, print_mode=2, late_keys=["", "RUN"])
NOTE = ("The script loads pl80.bin and types RUN. Close any window over the desktop first (for example Windows Security). If RUN arrived as UN, type RUN and Enter. "
        "The control is yours: take the screenshot of the plotter window yourself (%s), then press Enter here.")
for t, body, what in (
        ("text HELLO PLOTTER", ['30 PRINT "HELLO PLOTTER"'], "the text HELLO PLOTTER"),
        ("graphics: home, draw a square", ["30 PRINT CHR$(18)", '40 PRINT "H"', '50 PRINT "D 100,0"', '60 PRINT "D 100,100"', '70 PRINT "D 0,100"', '80 PRINT "D 0,0"', "90 PRINT CHR$(20)"], "a square"),
        ("graphics: move then draw a line", ["30 PRINT CHR$(18)", '40 PRINT "M 50,50"', '50 PRINT "D 200,100"', "60 PRINT CHR$(20)"], "a line"),
        ("graphics: label text with P", ["30 PRINT CHR$(18)", '40 PRINT "M 20,20"', '50 PRINT "P TEST"', "60 PRINT CHR$(20)"], "the text TEST"),
        ("graphics: line type L 3 then a line", ["30 PRINT CHR$(18)", '40 PRINT "L 3"', '50 PRINT "M 0,0"', '60 PRINT "D 200,0"', "70 PRINT CHR$(20)"], "a dashed line"),
        ("pen change CHR$(15) then a line", ["30 PRINT CHR$(15)", "40 PRINT CHR$(18)", '50 PRINT "M 0,0"', '60 PRINT "D 150,150"', "70 PRINT CHR$(20)"], "a line in the next pen colour")):
    n = 10 * (len(body) + 3)
    add("PLOTTER", "EFFECT", t, ["NEW", "10 CARD P3", '20 PRINT CHR$(12);"0"'] + body + ["%d CALL (@C050)" % (30 + 10 * len(body)), CL], wait=70, hold_note=NOTE % what, **PL)


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != BLOCK]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
