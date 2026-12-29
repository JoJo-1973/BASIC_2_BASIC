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


# ---- H reruns and probes after the first reading (appended; ids stay stable) ------------------------------------------------------------------------------
add("DSAVE", "SYNTAX", "variables, no argument (hsdc), rerun with a tape file", ["A=5", "B=7", "DSAVE", CL, "PRINT 1"], wait=60, cassette=True, **HS)
add("DSAVE", "VARIABLE_TYPES", "an array (hsdc), rerun with a tape file", ["DIM A(2)", "A(1)=5", "DSAVE", CL, "PRINT 1"], wait=60, cassette=True, **HS)
add("LINE_NUMBERS", "LIMITS", "line 1.5 PRINT 1 then LIST and RUN, rerun", ["NEW", CL, "1.5 PRINT 1", "LIST", "RUN"], wait=60, **BP)
add("LINE_NUMBERS", "EFFECT", "line 65535 entered, then LIST only", ["NEW", CL, "65535 PRINT 7", "LIST"], wait=40, **BP)
add("LINE_NUMBERS", "EFFECT", "line 65534 PRINT 7, then RUN", ["NEW", "65534 PRINT 7", CL, "RUN"], wait=40, **BP)
add("POKE", "LIMITS", "which addresses are writable on the bare PAL machine", [CL] + sum([["POKE %d,55" % a, "PRINT PEEK(%d)" % a] for a in (17500, 18000, 19000, 19500, 20000)], []), wait=40, **BP)


# ---- I does the tape file hold tones? core ROM V1.00 in the box, PSAVE and DSAVE with a tape file (the V1.04 tapes are silence) -----------------------------------
pc = add("PSAVE", "EFFECT", "box core V1.00: program to tape (tone probe)", ["10 PRINT 1", "20 PRINT 2", "PSAVE", CL, "PRINT 1"], wait=240, cassette=True, **BX)
dc = add("DSAVE", "EFFECT", "box core V1.00: variables to tape (tone probe)", ["A=5", "B=7", "DSAVE", CL, "PRINT 1"], wait=240, cassette=True, **BX)


# ---- J consumers of the core V1.00 tapes (C2433 program, C2434 variables) -----------------------------------------------------------------------------------
add("PLOAD", "EFFECT", "box core V1.00: program from tape", ["NEW", "PLOAD", CL, "LIST", "RUN"], wait=240, producer=pc, **BX)
add("DLOAD", "EFFECT", "box core V1.00: variables from tape", ["PRINT A,B", "DLOAD", CL, "PRINT A,B"], wait=240, producer=dc, **BX)


# ---- K POKE and PEEK with the parentheses of the syntax form (comx35 2026-12-28 0100: POKE (expr1, expr2)); the C2207-C2212 forms without parentheses were a syntax error ---------
for v in ("255.9", "-0.5", "0.5", "254.5", "256.1"):
    add("POKE", "PARAMETER_TYPES", "POKE (20000,%s) then PEEK, with parentheses" % v, [CL, "POKE (20000,0)", "POKE (20000,%s)" % v, "PRINT PEEK(20000)"], wait=70, **BP)
add("PEEK", "PARAMETER_TYPES", "PEEK(20000.9) after POKE (20001,77) and POKE (20000,55), with parentheses", [CL, "POKE (20000,55)", "POKE (20001,77)", "PRINT PEEK(20000.9)"], wait=70, **BP)


# ---- L DSAVE and DLOAD: do they act only on arrays? core V1.00 in the box, tape files, a DIM A(3) has the subscripts 1 to 3 (the entry DIM: first subscript 1) ----------
W = 240   # consumers
WP = 420   # producers: a DSAVE needed more than 240 s in C2443 (the screen was still typing PRINT 1)
p1 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: one numeric array (producer)", ["DIM A(3)", "A(1)=11", "A(2)=22", "A(3)=33", "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
p2 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: scalars X, Y and one array A (producer)", ["X=5", "Y=7", "DIM A(2)", "A(1)=1", "A(2)=2", "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
p3 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: two arrays A and B (producer)", ["DIM A(2)", "DIM B(2)", "A(1)=1", "A(2)=2", "B(1)=3", "B(2)=4", "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
p4 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: a two-dimensional array (producer)", ["DIM M(2,2)", "M(1,1)=1", "M(1,2)=2", "M(2,1)=3", "M(2,2)=4", "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
p5 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: scalars X, Y only (producer)", ["X=5", "Y=7", "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
p6 = add("DSAVE", "VARIABLE_TYPES", "core V1.00 box: string variable S$ (producer)", ['S$="HI"', "DSAVE", CL, "PRINT 1"], wait=WP, cassette=True, **BX)
add("DLOAD", "VARIABLE_TYPES", "array tape, DIM A(3) declared before", ["DIM A(3)", "DLOAD", CL, "PRINT A(1),A(2),A(3)"], wait=W, producer=p1, **BX)
add("DLOAD", "ERRORS", "array tape, no DIM before", ["DLOAD", CL, "PRINT A(1),A(2),A(3)"], wait=W, producer=p1, **BX)
add("DLOAD", "LIMITS", "array tape, DIM A(5) declared before (bigger array)", ["DIM A(5)", "DLOAD", CL, "PRINT A(1),A(2),A(3),A(4)"], wait=W, producer=p1, **BX)
add("DLOAD", "LIMITS", "array tape, DIM A(2) declared before (smaller array)", ["DIM A(2)", "DLOAD", CL, "PRINT A(1),A(2)"], wait=W, producer=p1, **BX)
add("DLOAD", "VARIABLE_TYPES", "scalars and array tape, X Y and DIM A(2) declared before", ["X=0", "Y=0", "DIM A(2)", "DLOAD", CL, "PRINT X,Y,A(1),A(2)"], wait=W, producer=p2, **BX)
add("DLOAD", "VARIABLE_TYPES", "scalars and array tape, only DIM A(2) declared before", ["DIM A(2)", "DLOAD", CL, "PRINT X,Y,A(1),A(2)"], wait=W, producer=p2, **BX)
add("DLOAD", "VARIABLE_TYPES", "two arrays tape, DIM A(2) and DIM B(2) declared before", ["DIM A(2)", "DIM B(2)", "DLOAD", CL, "PRINT A(1),A(2),B(1),B(2)"], wait=W, producer=p3, **BX)
add("DLOAD", "VARIABLE_TYPES", "two arrays tape, DIM B(2) and DIM A(2) declared in the other order", ["DIM B(2)", "DIM A(2)", "DLOAD", CL, "PRINT A(1),A(2),B(1),B(2)"], wait=W, producer=p3, **BX)
add("DLOAD", "VARIABLE_TYPES", "two-dimensional array tape, DIM M(2,2) declared before", ["DIM M(2,2)", "DLOAD", CL, "PRINT M(1,1),M(1,2),M(2,1),M(2,2)"], wait=W, producer=p4, **BX)
add("DLOAD", "VARIABLE_TYPES", "scalars only tape, X and Y declared before", ["X=0", "Y=0", "DLOAD", CL, "PRINT X,Y"], wait=W, producer=p5, **BX)
add("DLOAD", "VARIABLE_TYPES", "scalars only tape, nothing declared before", ["DLOAD", CL, "PRINT X,Y"], wait=W, producer=p5, **BX)
add("DLOAD", "VARIABLE_TYPES", "string variable tape, S$ declared before", ['S$="NO"', "DLOAD", CL, "PRINT S$"], wait=W, producer=p6, **BX)
add("DLOAD", "VARIABLE_TYPES", "string variable tape, nothing declared before", ["DLOAD", CL, "PRINT S$"], wait=W, producer=p6, **BX)


# ---- M USB SHAPE with the form of the manual (comx35 2026-12-28 1000: 32 hexadecimal digits, one byte per line of the character) and the thermal printer card ----------------
TJ = {"base": "thermal_joy", "shot_title": T}
G32 = "00112233445566778899AABBCCDDEEFF"
add("USB SHAPE", "SYNTAX", "manual example, 32 digits", [CL, 'USB SHAPE (65,"%s")' % G32, "PRINT CHR$(65)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "30 digits", [CL, 'USB SHAPE (65,"%s")' % G32[:30], "PRINT CHR$(65)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "34 digits", [CL, 'USB SHAPE (65,"%s00")' % G32, "PRINT CHR$(65)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "31 digits (odd length)", [CL, 'USB SHAPE (65,"%s")' % G32[:31], "PRINT CHR$(65)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "character code 0", [CL, 'USB SHAPE (0,"%s")' % G32, "PRINT CHR$(0)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "character code 255", [CL, 'USB SHAPE (255,"%s")' % G32, "PRINT CHR$(255)"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "character code 256", [CL, 'USB SHAPE (256,"%s")' % G32, "PRINT 1"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "character code -1", [CL, 'USB SHAPE (-1,"%s")' % G32, "PRINT 1"], wait=30, **SB)
add("USB SHAPE", "LIMITS", "empty string", [CL, 'USB SHAPE (65,"")', "PRINT 1"], wait=30, **SB)
add("USB SHAPE", "PARAMETER_TYPES", "a string variable for the pattern", ['A$="%s"' % G32, CL, "USB SHAPE (65,A$)", "PRINT CHR$(65)"], wait=30, **SB)
add("USB SHAPE", "PARAMETER_TYPES", "a number for the pattern", [CL, "USB SHAPE (65,1)", "PRINT 1"], wait=30, **SB)
add("USB SHAPE", "SYNTAX", "without parentheses", [CL, 'USB SHAPE 65,"%s"' % G32, "PRINT 1"], wait=30, **SB)
add("USB SHAPE", "EFFECT", "in a program", ["NEW", 'A$="%s"' % G32, '10 USB SHAPE (66,"%s")' % G32, '20 PRINT CHR$(66);"AFTER"', CL, "RUN"], wait=30, **SB)
for n in ("T0", "T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T"):
    add("CARD", "LIMITS", "thermal printer card present: CARD %s" % n, [CL, "CARD %s" % n, "PRINT 1"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal printer card: CARD T3, then PRINT HELLO, then CARD T1", [CL, "CARD T3", 'PRINT "HELLO"', "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)

# ---- N thermal card follow-ups (comx35 2026-12-28 1340: T5 answers S or P, CALL (@C0F0) for the graphic dump, T2/T6 then back with CARD T1) ----------------
add("CARD", "EFFECT", "thermal card: CARD T5 then answer S", [CL, "CARD T5", "S"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T5 then answer P", [CL, "CARD T5", "P"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T5 then answer X", [CL, "CARD T5", "X"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T3 then CALL (@C0F0), the graphic dump", [CL, "CARD T3", "CALL (@C0F0)", "PRINT 1"], wait=60, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CALL (@C0F0) without CARD T3", [CL, "CALL (@C0F0)", "PRINT 1"], wait=60, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T2, PRINT HELLO, CARD T1, PRINT 1", [CL, "CARD T2", 'PRINT "HELLO"', "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T6, PRINT HELLO, CARD T1, PRINT 1", [CL, "CARD T6", 'PRINT "HELLO"', "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)

# ---- O thermal card: read what the printer window shows (the backend now photographs it: results\<id>.printer.png) ----------------
add("CARD", "EFFECT", "thermal card: CARD T7 self test, printer window", [CL, "CARD T7", "PRINT 1"], wait=60, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T2, two PRINT lines, printer window", [CL, "CARD T2", 'PRINT "HELLO"', 'PRINT "LINE 2"', "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T3 and LIST of a program, printer window", ["NEW", '10 PRINT "ABC"', '20 PRINT 12345', CL, "CARD T3", "LIST", "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)
add("CARD", "EFFECT", "thermal card: CARD T3, PRINT with comma and semicolon, printer window", [CL, "CARD T3", 'PRINT "A","B";"C"', "CARD T1", "PRINT 1"], wait=40, no_printer=False, **TJ)
# ---- P USB commands of the Superboard without hardware needs: Rule T battery from data/sources/comx35/COMX_SB_usb_syntax_for_tests.csv (comx35 2026-12-28 1530) ----------------
def usb_bat(word, forms, lo=None, hi=None, bad_str=True, post=None):
    """forms: list of (property, description, argument text after the word)"""
    for prop, desc, arg in forms:
        ln = "USB %s%s" % (word, arg)
        add("USB " + word, prop, "%s: %s" % (word, desc), [CL, ln] + (post or []) + ["PRINT 1"], wait=30, **SB)

def one_arg(word, lo, hi, extra=()):
    f = [("SYNTAX", "no argument", ""), ("LIMITS", "lowest %s" % lo, " (%s)" % lo), ("LIMITS", "highest %s" % hi, " (%s)" % hi),
         ("LIMITS", "below the lowest %s" % (lo - 1), " (%s)" % (lo - 1)), ("LIMITS", "above the highest %s" % (hi + 1), " (%s)" % (hi + 1)),
         ("PARAMETER_TYPES", "a string", ' ("A")'), ("PARAMETER_TYPES", "a decimal number", " (%s.5)" % lo),
         ("SYNTAX", "one argument too many", " (%s,%s)" % (lo, lo)), ("SYNTAX", "without parentheses", " %s" % lo)]
    f += list(extra)
    usb_bat(word, f)

for w, lo, hi in (("HEX", 0, 65535), ("BIN", 0, 255), ("DCHAR", 0, 3), ("DWIDTH", 0, 1), ("DHEIGHT", 0, 1), ("GRAPH", 0, 7),
                  ("INP", 1, 7), ("EF", 1, 4), ("FLASH", 0, 1), ("LOGOTUNE", 0, 1), ("BOOTMSG", 0, 1), ("CHAR", 0, 7), ("CTONE", 0, 1),
                  ("COLOR", 1, 12), ("SCREEN", 1, 8)):
    one_arg(w, lo, hi)
# the picture off: switch it on again before the screen dump
usb_bat("TV", [("LIMITS", "state 0, then state 1", " (0)"), ("LIMITS", "state 1", " (1)"), ("LIMITS", "state 2", " (2)"), ("LIMITS", "state -1", " (-1)"),
               ("PARAMETER_TYPES", "a string", ' ("A")'), ("SYNTAX", "no argument", ""), ("SYNTAX", "one argument too many", " (1,1)")], post=["USB TV (1)"])
usb_bat("Q", [("SYNTAX", "no argument", ""), ("LIMITS", "value 0", " (0)"), ("LIMITS", "value 1", " (1)"), ("LIMITS", "value 2", " (2)"),
              ("PARAMETER_TYPES", "a string", ' ("A")'), ("SYNTAX", "one argument too many", " (1,1)")])
usb_bat("OUT", [("SYNTAX", "no argument", ""), ("LIMITS", "port 1, value 0", " (1,0)"), ("LIMITS", "port 7, value 0", " (7,0)"), ("LIMITS", "port 0", " (0,0)"),
                ("LIMITS", "port 8", " (8,0)"), ("LIMITS", "value 256", " (1,256)"), ("PARAMETER_TYPES", "a string value", ' (1,"A")'), ("SYNTAX", "one argument only", " (1)"),
                ("SYNTAX", "three arguments", " (1,0,0)")])
usb_bat("POS", [("SYNTAX", "no argument", ""), ("LIMITS", "row 0, column 0", " (0,0)"), ("LIMITS", "row 23, column 39", " (23,39)"), ("LIMITS", "row 24", " (24,0)"),
                ("LIMITS", "column 40", " (0,40)"), ("LIMITS", "row -1", " (-1,0)"), ("PARAMETER_TYPES", "a string row", ' ("A",0)'), ("SYNTAX", "one argument only", " (0)"),
                ("SYNTAX", "three arguments", " (0,0,0)")])
usb_bat("MEMDUMP", [("SYNTAX", "no argument", ""), ("LIMITS", "0 to 15", " (0,15)"), ("LIMITS", "one byte", " (0,0)"), ("LIMITS", "end below start", " (16,0)"),
                    ("LIMITS", "65535 to 65535", " (65535,65535)"), ("LIMITS", "start 65536", " (65536,65537)"), ("PARAMETER_TYPES", "a string", ' ("A",1)'),
                    ("PARAMETER_TYPES", "hexadecimal text", ' (@C000,@C00F)'), ("SYNTAX", "one argument only", " (0)")])
usb_bat("PPOKE", [("SYNTAX", "no argument", ""), ("LIMITS", "address 0, value 65", " (0,65)"), ("LIMITS", "address 1023", " (1023,65)"), ("LIMITS", "address 1024", " (1024,65)"),
                  ("LIMITS", "address -1", " (-1,65)"), ("LIMITS", "value 256", " (0,256)"), ("PARAMETER_TYPES", "a string value", ' (0,"A")'), ("SYNTAX", "one argument only", " (0)")])
usb_bat("MOVE", [("SYNTAX", "no argument", ""), ("EFFECT", "20000 to 20003 to 20010", " (20000,20003,20010)"), ("LIMITS", "end below start", " (20003,20000,20010)"),
                 ("LIMITS", "one byte", " (20000,20000,20010)"), ("PARAMETER_TYPES", "a string", ' ("A",1,2)'), ("SYNTAX", "two arguments only", " (20000,20003)")],
        post=[])
usb_bat("RSAVE", [("SYNTAX", "no argument", ""), ("LIMITS", "bank 8", " (8)"), ("LIMITS", "bank 14", " (14)"), ("LIMITS", "bank 7", " (7)"), ("LIMITS", "bank 15", " (15)"),
                  ("PARAMETER_TYPES", "a string", ' ("A")')], post=[])
add("USB RLOAD", "EFFECT", "RLOAD: program saved with RSAVE (8) comes back", ["NEW", '10 PRINT "SAVED"', "USB RSAVE (8)", "NEW", "USB RLOAD (8)", CL, "LIST", "RUN"], wait=30, **SB)
for b in (14, 7, 15):
    add("USB RLOAD", "LIMITS", "RLOAD: bank %d" % b, ["NEW", '10 PRINT "SAVED"', "USB RSAVE (8)", "NEW", CL, "USB RLOAD (%d)" % b, "LIST"], wait=30, **SB)
add("USB RLOAD", "SYNTAX", "RLOAD: no argument", [CL, "USB RLOAD", "PRINT 1"], wait=30, **SB)
add("USB RLOAD", "PARAMETER_TYPES", "RLOAD: a string", [CL, 'USB RLOAD ("A")', "PRINT 1"], wait=30, **SB)
add("USB OLD", "EFFECT", "OLD after NEW restores the program", ["NEW", '10 PRINT "OLD"', "NEW", "USB OLD", CL, "LIST"], wait=30, **SB)
add("USB OLD", "PARAMETER_TYPES", "OLD with an address", ["NEW", '10 PRINT "OLD"', "NEW", "USB OLD,@0401", CL, "LIST"], wait=30, **SB)
for w in ("LIGHTRM", "HIDERM"):
    add("USB " + w, "EFFECT", "%s line 10 of a REM line" % w, ["NEW", "10 REM TEST", '20 PRINT "X"', CL, "USB %s 10" % w, "LIST"], wait=30, **SB)
    add("USB " + w, "LIMITS", "%s with a line that does not exist" % w, ["NEW", "10 REM TEST", CL, "USB %s 99" % w, "LIST"], wait=30, **SB)
    add("USB " + w, "SYNTAX", "%s without line number" % w, ["NEW", "10 REM TEST", CL, "USB %s" % w, "LIST"], wait=30, **SB)
usb_bat("PLOT", [("SYNTAX", "no argument", ""), ("EFFECT", "x 10, y 10, colour 3", " (10,10,3)"), ("LIMITS", "colour 0", " (10,10,0)"), ("LIMITS", "colour 9", " (10,10,9)"),
                 ("EFFECT", "with a character", " (10,10,3,65)"), ("PARAMETER_TYPES", "a string colour", ' (10,10,"A")'), ("SYNTAX", "two arguments only", " (10,10)")])
usb_bat("CIRCLE", [("SYNTAX", "no argument", ""), ("EFFECT", "x 20, y 20, colour 3, radius 5", " (20,20,3,5)"), ("LIMITS", "radius 0", " (20,20,3,0)"), ("LIMITS", "colour 9", " (20,20,9,5)"),
                   ("PARAMETER_TYPES", "a string radius", ' (20,20,3,"A")'), ("SYNTAX", "three arguments only", " (20,20,3)")])
usb_bat("ELLIPSE", [("SYNTAX", "no argument", ""), ("EFFECT", "x 20, y 20, colour 3, a 5, b 3", " (20,20,3,5,3)"), ("LIMITS", "a 0", " (20,20,3,0,3)"), ("LIMITS", "colour 9", " (20,20,9,5,3)"),
                    ("PARAMETER_TYPES", "a string b", ' (20,20,3,5,"A")'), ("SYNTAX", "four arguments only", " (20,20,3,5)")])
# ---- Q plotter PL-80 (emulatori 2026-12-28 1620: Print_Mode=2; comx35 1000: CHR$(18) graphics mode, H home, D/M/I/R x,y, L n, P text, each line ended by CR); window photographed as results\<id>.printer.png ----------------
PL = {"base": "box", "no_printer": False, "print_mode": 2, "shot_title": T}
add("PLOTTER", "EFFECT", "printer on (CARD P5), text HELLO, printer off (CARD P1)", [CL, "CARD P5", 'PRINT "HELLO PLOTTER"', "CARD P1", "PRINT 1"], wait=60, **PL)
add("PLOTTER", "EFFECT", "graphics mode: home, draw a square", [CL, "CARD P5", "PRINT CHR$(18)", 'PRINT "H"', 'PRINT "D 100,0"', 'PRINT "D 100,100"', 'PRINT "D 0,100"', 'PRINT "D 0,0"', "PRINT CHR$(20)", "CARD P1", "PRINT 1"], wait=90, **PL)
add("PLOTTER", "EFFECT", "graphics mode: move then draw a line", [CL, "CARD P5", "PRINT CHR$(18)", 'PRINT "M 50,50"', 'PRINT "D 200,100"', "PRINT CHR$(20)", "CARD P1", "PRINT 1"], wait=90, **PL)
add("PLOTTER", "EFFECT", "graphics mode: label text with P", [CL, "CARD P5", "PRINT CHR$(18)", 'PRINT "M 20,20"', 'PRINT "P TEST"', "PRINT CHR$(20)", "CARD P1", "PRINT 1"], wait=90, **PL)
add("PLOTTER", "EFFECT", "graphics mode: line type L 3 then a line", [CL, "CARD P5", "PRINT CHR$(18)", 'PRINT "L 3"', 'PRINT "M 0,0"', 'PRINT "D 200,0"', "PRINT CHR$(20)", "CARD P1", "PRINT 1"], wait=90, **PL)
add("PLOTTER", "EFFECT", "pen change CHR$(15) then a line", [CL, "CARD P5", "PRINT CHR$(15)", "PRINT CHR$(18)", 'PRINT "M 0,0"', 'PRINT "D 150,150"', "PRINT CHR$(20)", "CARD P1", "PRINT 1"], wait=90, **PL)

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
