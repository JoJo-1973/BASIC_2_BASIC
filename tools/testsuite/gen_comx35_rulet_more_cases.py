"""Block B33-rulet-more (ids XZ...): the requests of comx35 (2026-12-27-1220) after the core and DOS batteries, results into data/sources/comx35/coverage_rulet_more.csv.
 A  line numbers (feature LINE_NUMBERS, core, bare PAL): 0 1 65534 65535 65536 -1 1.5, GOTO and LIST at the ends
 B  integer parameters: truncation, floor or rounding (FORMAT, POKE)
 C  STR$(5)+STR$(6) against a variable; Superboard USB SHAPE
 D  V1.04 (hsdc machine, no signal on the line): BAUD PSAVE PLOAD DSAVE DLOAD; box with the V1.04 ROM and a tape file: PSAVE/DSAVE write tape.wav, PLOAD/DLOAD read it
    (cassette_dir = the case that wrote it: found in names.json, so run this generator again after the first export)
 E  USB AIBO and USB CLS (Superboard);  F  CARD (box);  G  state of the HSDC pointers after the failed serial PLOAD (C1093)"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
NAMES = os.path.join(ROOT, "tests", "comx35", "names.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
ROM = "comix.1.04_hsdc.1.00_pal.bin"
BP = {"base": "bare_pal", "shot_title": T}
BX = {"base": "box", "shot_title": T}
SB = {"base": "superboard", "shot_title": T}
HS = {"base": "hsdc", "shot_title": T}
V4 = {"base": "box", "rom": ROM, "shot_title": T}
CASES = []
SKIPPED = []
COUNT = [0]
try:
    NAMEMAP = json.load(open(NAMES, encoding="utf-8"))["cases"]
except Exception:
    NAMEMAP = {}


def S(x):
    return Q + x + Q


def add(entry, prop, title, keys, wait=25, producer=None, **ex):
    COUNT[0] += 1
    c = {"id": "XZ%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B33-rulet-more", "title": "%s: %s" % (entry, title),
         "description": "Rule T battery, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    if producer:   # reads the tape.wav written by another case of this block
        fid = NAMEMAP.get(producer)
        if not fid:
            SKIPPED.append(c["id"])
            return c["id"]
        c["cassette_dir"] = fid
    CASES.append(c)
    return c["id"]


def D(entry, prop, title, cmds, **ex):
    return add(entry, prop, title, [CL] + cmds, **ex)


def P(entry, prop, title, lines, **ex):
    return add(entry, prop, title, ["NEW"] + lines + [CL, "RUN"], **ex)


# ---- A line numbers --------------------------------------------------------------------------------------------------------------------------------------
for ln in ("0", "1", "65534", "65535", "65536", "-1", "1.5"):
    add("LINE_NUMBERS", "LIMITS", "line %s PRINT 1 then LIST and RUN" % ln, ["NEW", CL, ln + " PRINT 1", "LIST", "RUN"], **BP)
add("LINE_NUMBERS", "EFFECT", "GOTO 0 with a program", ["NEW", "10 PRINT 1", CL, "GOTO 0"], **BP)
add("LINE_NUMBERS", "EFFECT", "GOTO 65534 with line 65534", ["NEW", "65534 PRINT 7", CL, "GOTO 65534"], **BP)
add("LINE_NUMBERS", "EFFECT", "LIST 65534 with line 65534", ["NEW", "65534 PRINT 7", "10 PRINT 1", CL, "LIST 65534"], **BP)
add("LINE_NUMBERS", "EFFECT", "GOTO 65535 with line 65535", ["NEW", "65535 PRINT 7", CL, "GOTO 65535"], **BP)
# ---- B integer parameters --------------------------------------------------------------------------------------------------------------------------------
for v in ("-0.5", "0.5", "15.5", "5.9"):
    add("FORMAT", "PARAMETER_TYPES", "FORMAT %s then PRINT 12345" % v, [CL, "FORMAT " + v, "PRINT 12345"], **BP)
for v in ("255.9", "-0.5", "0.5", "254.5", "256.1"):
    add("POKE", "PARAMETER_TYPES", "POKE 20000,%s then PEEK" % v, [CL, "POKE 20000,0", "POKE 20000," + v, "PRINT PEEK(20000)"], **BP)
add("PEEK", "PARAMETER_TYPES", "PEEK(20000.9) after POKE 20001,77 and POKE 20000,55", [CL, "POKE 20000,55", "POKE 20001,77", "PRINT PEEK(20000.9)"], **BP)
# ---- C STR$ and USB SHAPE ------------------------------------------------------------------------------------------------------------------------------------
add("STR$", "VARIABLE_TYPES", "STR$(5)+STR$(6) against a variable", [CL, "A$=STR$(5)+STR$(6)", "PRINT A$", "PRINT STR$(5)+STR$(6)", "PRINT LEN(A$)"], **BP)
for sh in ("0000111100001111", "00FF00FF00FF00FF", "0000111100", "00FF00FF00FF00FF00"):
    add("USB SHAPE", "LIMITS", "shape text of %d characters" % len(sh), [CL, "USB SHAPE (65,%s)" % S(sh), "PRINT CHR$(65)"], wait=40, **SB)
add("USB SHAPE", "SYNTAX", "no argument", [CL, "USB SHAPE"], wait=40, **SB)
add("USB SHAPE", "LIMITS", "code 0 and code 255", [CL, "USB SHAPE (0,%s)" % S("00FF00FF00FF00FF"), "USB SHAPE (255,%s)" % S("00FF00FF00FF00FF")], wait=40, **SB)
# ---- D V1.04 ----------------------------------------------------------------------------------------------------------------------------------------------
D("BAUD", "SYNTAX", "no argument, no signal", ["BAUD", "PRINT 1"], wait=30, **HS)
D("BAUD", "SYNTAX", "one argument", ["BAUD 1", "PRINT 1"], wait=30, **HS)
D("BAUD", "SYNTAX", "two arguments", ["BAUD 1,2", "PRINT 1"], wait=30, **HS)
D("BAUD", "PARAMETER_TYPES", "a string argument", ["BAUD " + S("A"), "PRINT 1"], wait=30, **HS)
D("BAUD", "SYNTAX", "with parentheses", ["BAUD ()", "PRINT 1"], wait=30, **HS)
P("BAUD", "EFFECT", "in a program", ["10 BAUD", '20 PRINT "AFTER"'], wait=30, **HS)
D("PSAVE", "SYNTAX", "no program (hsdc)", ["NEW", "PSAVE", "PRINT 1"], wait=30, **HS)
D("PSAVE", "SYNTAX", "program, no argument (hsdc)", ["10 PRINT 1", "PSAVE", "PRINT 1"], wait=30, **HS)
D("PSAVE", "SYNTAX", "one number argument (hsdc)", ["10 PRINT 1", "PSAVE 1", "PRINT 1"], wait=30, **HS)
D("PSAVE", "PARAMETER_TYPES", "a string argument (hsdc)", ["10 PRINT 1", "PSAVE " + S("A"), "PRINT 1"], wait=30, **HS)
D("PSAVE", "PARAMETER_TYPES", "a string variable (hsdc)", ["10 PRINT 1", 'A$="A"', "PSAVE A$", "PRINT 1"], wait=30, **HS)
D("PSAVE", "SYNTAX", "with parentheses (hsdc)", ["10 PRINT 1", "PSAVE ()", "PRINT 1"], wait=30, **HS)
P("PSAVE", "EFFECT", "in a program (hsdc)", ["10 PRINT 1", "20 PSAVE", '30 PRINT "AFTER"'], wait=30, **HS)
D("DSAVE", "SYNTAX", "no variables (hsdc)", ["NEW", "DSAVE", "PRINT 1"], wait=30, **HS)
D("DSAVE", "SYNTAX", "variables, no argument (hsdc)", ["A=5", "B=7", "DSAVE", "PRINT 1"], wait=30, **HS)
D("DSAVE", "SYNTAX", "one argument (hsdc)", ["A=5", "DSAVE 1", "PRINT 1"], wait=30, **HS)
D("DSAVE", "PARAMETER_TYPES", "a string argument (hsdc)", ["A=5", "DSAVE " + S("A"), "PRINT 1"], wait=30, **HS)
D("DSAVE", "VARIABLE_TYPES", "a string variable (hsdc)", ['A$="HI"', "DSAVE", "PRINT 1"], wait=30, **HS)
D("DSAVE", "VARIABLE_TYPES", "an array (hsdc)", ["DIM A(2)", "A(1)=5", "DSAVE", "PRINT 1"], wait=30, **HS)
D("DSAVE", "VARIABLE_TYPES", "an integer variable (hsdc)", ["I%=3", "DSAVE", "PRINT 1"], wait=30, **HS)
P("DSAVE", "EFFECT", "in a program (hsdc)", ["10 A=5", "20 DSAVE", '30 PRINT "AFTER"'], wait=30, **HS)
D("PLOAD", "SYNTAX", "no argument, no signal", ["NEW", "PLOAD", "PRINT 1"], wait=40, **HS)
D("PLOAD", "SYNTAX", "one number argument, no signal", ["NEW", "PLOAD 1", "PRINT 1"], wait=40, **HS)
D("PLOAD", "PARAMETER_TYPES", "a string argument, no signal", ["NEW", "PLOAD " + S("A"), "PRINT 1"], wait=40, **HS)
D("PLOAD", "SYNTAX", "with parentheses, no signal", ["NEW", "PLOAD ()", "PRINT 1"], wait=40, **HS)
P("PLOAD", "EFFECT", "in a program, no signal", ["10 PLOAD", '20 PRINT "AFTER"'], wait=40, **HS)
D("DLOAD", "SYNTAX", "no argument, no signal", ["DLOAD", "PRINT 1"], wait=40, **HS)
D("DLOAD", "SYNTAX", "one number argument, no signal", ["DLOAD 1", "PRINT 1"], wait=40, **HS)
D("DLOAD", "PARAMETER_TYPES", "a string argument, no signal", ["DLOAD " + S("A"), "PRINT 1"], wait=40, **HS)
D("DLOAD", "SYNTAX", "with parentheses, no signal", ["DLOAD ()", "PRINT 1"], wait=40, **HS)
P("DLOAD", "EFFECT", "in a program, no signal", ["10 DLOAD", '20 PRINT "AFTER"'], wait=40, **HS)
# tape in the box with the V1.04 ROM: producers write tape.wav, consumers read it
pa = add("PSAVE", "EFFECT", "box V1.04: program to tape (producer)", ["10 PRINT 1", "20 PRINT 2", "PSAVE", CL, "PRINT 1"], wait=60, cassette=True, **V4)
da = add("DSAVE", "EFFECT", "box V1.04: variables to tape (producer)", ["A=5", "B=7", "DSAVE", CL, "PRINT 1"], wait=60, cassette=True, **V4)
ds = add("DSAVE", "VARIABLE_TYPES", "box V1.04: string variable to tape (producer)", ['A$="HI"', "DSAVE", CL, "PRINT 1"], wait=60, cassette=True, **V4)
dr = add("DSAVE", "VARIABLE_TYPES", "box V1.04: array to tape (producer)", ["DIM A(2)", "A(1)=5", "A(2)=7", "DSAVE", CL, "PRINT 1"], wait=60, cassette=True, **V4)
add("PSAVE", "EFFECT", "box V1.04: no program to tape", ["NEW", "PSAVE", CL, "PRINT 1"], wait=60, cassette=True, **V4)
add("PSAVE", "SYNTAX", "box V1.04: argument 1", ["10 PRINT 1", "PSAVE 1", CL, "PRINT 1"], wait=60, cassette=True, **V4)
add("DSAVE", "SYNTAX", "box V1.04: argument 1", ["A=5", "DSAVE 1", CL, "PRINT 1"], wait=60, cassette=True, **V4)
add("PLOAD", "EFFECT", "box V1.04: tape of the program, then LIST and RUN", ["NEW", "PLOAD", CL, "LIST", "RUN"], wait=60, producer=pa, **V4)
add("PLOAD", "SYNTAX", "box V1.04: argument 1", ["NEW", "PLOAD 1", CL, "LIST"], wait=60, producer=pa, **V4)
add("PLOAD", "PARAMETER_TYPES", "box V1.04: a string argument", ["NEW", "PLOAD " + S("A"), CL, "LIST"], wait=60, producer=pa, **V4)
add("PLOAD", "EFFECT", "box V1.04: replaces a program in memory", ["10 PRINT 9", "PLOAD", CL, "LIST"], wait=60, producer=pa, **V4)
add("PLOAD", "ERRORS", "box V1.04: tape of variables", ["NEW", "PLOAD", CL, "LIST", "PRINT A"], wait=60, producer=da, **V4)
add("DLOAD", "EFFECT", "box V1.04: tape of variables", ["PRINT A,B", "DLOAD", CL, "PRINT A,B"], wait=60, producer=da, **V4)
add("DLOAD", "SYNTAX", "box V1.04: argument 1", ["DLOAD 1", CL, "PRINT A,B"], wait=60, producer=da, **V4)
add("DLOAD", "PARAMETER_TYPES", "box V1.04: a string argument", ["DLOAD " + S("A"), CL, "PRINT A,B"], wait=60, producer=da, **V4)
add("DLOAD", "VARIABLE_TYPES", "box V1.04: string variable tape", ["DLOAD", CL, "PRINT A$"], wait=60, producer=ds, **V4)
add("DLOAD", "VARIABLE_TYPES", "box V1.04: array tape", ["DIM A(2)", "DLOAD", CL, "PRINT A(1),A(2)"], wait=60, producer=dr, **V4)
add("DLOAD", "ERRORS", "box V1.04: tape of a program", ["DLOAD", CL, "LIST", "PRINT A"], wait=60, producer=pa, **V4)
add("DLOAD", "EFFECT", "box V1.04: in a program", ["NEW", "10 DLOAD", "20 PRINT A,B", CL, "RUN"], wait=60, producer=da, **V4)
# ---- E USB AIBO / CLS ----------------------------------------------------------------------------------------------------------------------------------------
for t, cmd in (("no argument", "USB AIBO"), ("one letter", "USB AIBO X"), ("one number", "USB AIBO 1"), ("with parentheses", "USB AIBO ()"), ("two arguments", "USB AIBO 1,2")):
    add("USB AIBO", "SYNTAX", t, [CL, cmd], wait=60, **SB)
add("USB AIBO", "EFFECT", "then PRINT 1 (does the screen return)", [CL, "USB AIBO", "PRINT 1"], wait=60, **SB)
add("USB AIBO", "EFFECT", "in a program", ["NEW", "10 USB AIBO", '20 PRINT "AFTER"', CL, "RUN"], wait=60, **SB)
add("USB CLS", "EFFECT", "no argument after text", ["PRINT 1", "PRINT 2", "USB CLS", "PRINT 3"], wait=40, **SB)
for t, cmd in (("one letter", "USB CLS X"), ("one number", "USB CLS 1"), ("with parentheses", "USB CLS ()"), ("two arguments", "USB CLS 1,2")):
    add("USB CLS", "SYNTAX", t, [CL, "PRINT 1", cmd, "PRINT 2"], wait=40, **SB)
add("USB CLS", "EFFECT", "cursor position after clear", ["PRINT 1", "PRINT 2", "USB CLS", "PRINT 3"], wait=40, **SB)
add("USB CLS", "EFFECT", "in a program", ["NEW", "10 PRINT 1", "20 USB CLS", '30 PRINT "AFTER"', CL, "RUN"], wait=40, **SB)
# ---- F CARD (box) ---------------------------------------------------------------------------------------------------------------------------------------
for c in ("CARD", "CARD S1", "CARD S0", "CARD S4", "CARD S5", "CARD S9", "CARD S", "CARD X", "CARD 1", "CARD S1 S2", "CARD S1,2", "CARD T0", "CARD T8", "CARD T9", "CARD T",
          "CARD P0", "CARD P11", "CARD P12", "CARD P", "CARD B0", "CARD B3", "CARD B4", "CARD B", "CARD V", "CARD Q", "CARD ()", "CARD S(1)"):
    add("CARD", "SYNTAX" if c in ("CARD", "CARD S", "CARD X", "CARD 1", "CARD ()", "CARD S(1)") else "LIMITS", c, [CL, c, "PRINT 1"], wait=30, **BX)
add("CARD", "EFFECT", "CARD M moves 256 bytes", [CL, "POKE 17408,77", "POKE 48965,68", "POKE 48966,0", "POKE 48967,80", "POKE 48968,0", "POKE 48969,1", "POKE 48970,0", "CARD M", "PRINT PEEK(20480)"], wait=30, **BX)
add("CARD", "EFFECT", "CARD V compares equal blocks", [CL, "POKE 48965,68", "POKE 48966,0", "POKE 48967,80", "POKE 48968,0", "POKE 48969,1", "POKE 48970,0", "CARD M", "CARD V", "PRINT 1"], wait=30, **BX)
add("CARD", "EFFECT", "in a program", ["NEW", "10 CARD S1", '20 PRINT "AFTER"', CL, "RUN"], wait=30, **BX)
# ---- G the HSDC pointers after the failed serial PLOAD ---------------------------------------------------------------------------------------------------
add("PLOAD", "EFFECT", "HSDC pointers after PLOAD with no signal", ["NEW", "PLOAD", CL, "PRINT PEEK(@4281),PEEK(@4282),PEEK(@4283),PEEK(@4284)", "PRINT PEEK(@4290),PEEK(@4291),PEEK(@4292),PEEK(@4293)",
                                                                  "PRINT PEEK(@4294),PEEK(@4295),PEEK(@4298),PEEK(@4299)", "PRINT PEEK(@429A),PEEK(@429B),PEEK(@429C),PEEK(@429D)"], wait=60, **HS)


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), c["id"]
    print("%d cases; consumers skipped (producer not exported yet): %d" % (len(CASES), len(SKIPPED)))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XZ")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
