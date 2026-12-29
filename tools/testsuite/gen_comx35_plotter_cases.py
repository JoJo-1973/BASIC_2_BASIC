"""Block B35-plotter (ids XX...): the COMX PL-80 plotter on Emma 02 (Print_Mode=2, window "Plotter Output"), one program per command of the brochure (data/sources/comx35/PL80folder.pdf).
Pattern copied from the Emma demonstration programs (Plotter folder of Emma): CARD P1 and CALL (@C070) switch the printer on, PRINT sends the bytes, CALL (@C050) switches it off.
 A  the demonstration programs of Emma run as they are (reference: what a correct run looks like)
 B  text mode, one program per code: BS LF VT FF CR SO SI DC4 ESC (and plain text)
 C  graphics mode (DC2), one program per command: H D M I R L B X P S Q J O T
The window is photographed by the backend as results/<id>.printer.png. Results: data/sources/comx35/coverage_plotter.csv."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
CASES = []
COUNT = [0]
PL = {"base": "box", "no_printer": False, "print_mode": 2, "shot_title": T}
ON = ["10 CARD P3"]   # CARD P2 and CARD P3 send the output to the printer (the screen stays silent); P4/P5 leave it on the screen
T0 = ['PRINT CHR$(12);"0"']   # text needs a character set: FF n selects it (as the Fonts demo does)
OFF = "CALL (@C050)"


def add(entry, title, keys, wait=30, **ex):
    COUNT[0] += 1
    c = {"id": "XX%d PLOTTER %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B35-plotter", "title": "PLOTTER %s: %s" % (entry, title),
         "description": "PL-80 plotter, command %s: %s [observation: the plotter window, results/<id>.printer.png]" % (entry, title), "raw_keys": keys, "wait_s": wait,
         "screen_only": True, "covers": [], "rulet_entry": "PLOTTER " + entry, "rulet_property": "EFFECT"}
    c.update(PL)
    c.update(ex)
    if "RUN" in c["raw_keys"]:   # the plotter ROM is loaded by the script after the first run (the window exists then); RUN and the answers are pasted again afterwards
        i = c["raw_keys"].index("RUN"); c["late_keys"] = c["raw_keys"][i:]
    CASES.append(c)


def prog(entry, title, lines, wait=30, **ex):
    """lines: the plotter lines; the program switches the printer on, sends them with PRINT and switches it off"""
    body = ON + ["%d %s" % (20 + 10 * i, l) for i, l in enumerate(lines)]
    body.append("%d %s" % (20 + 10 * len(lines), OFF))
    add(entry, title, ["NEW"] + body + [CL, "RUN"], wait=wait, **ex)


def P(s):
    return 'PRINT "%s"' % s


G = ["PRINT CHR$(18)"]
# ---- A the demonstration programs of Emma ---------------------------------------------------------------------------------------------------------------
add("demo", "16 Line Types.comx as distributed", ["RUN"], wait=60, comx_load="-s|Plotter\\16 Line Types.comx")
add("demo", "Straight Line.comx as distributed", ["RUN"], wait=60, comx_load="-s|Plotter\\Straight Line.comx")
add("demo", "Fonts.comx, character set 0", ["CARD P3","RUN","0"], wait=60, comx_load="-s|Plotter\\Fonts.comx")
CASES[-1]["late_keys"] = ["0"]   # Fonts loops on its INPUT: after the ROM the answer goes to the prompt that is open, no second RUN
add("demo", "Character Set.comx as distributed", ["CARD P3","RUN"], wait=60, comx_load="-s|Plotter\\Character Set.comx")
# ---- B text mode ----------------------------------------------------------------------------------------------------------------------------------------
prog("text", "plain text, two lines", T0 + [P("HELLO PLOTTER"), P("SECOND LINE")])
prog("BS 8", "backspace: AB, BS, C", T0 + ['PRINT "AB";CHR$(8);"C"'])
prog("LF 10", "line feed: A, LF, B", T0 + ['PRINT "A";CHR$(10);"B"'])
prog("VT 11", "reverse line feed: A, B, VT, C", T0 + [P("A"), P("B"), 'PRINT CHR$(11);"C"'])
prog("FF 12", "character set 0 then 1 (FF n)", ['PRINT CHR$(12);"0"', P("SET 0 ABC 123"), 'PRINT CHR$(12);"1"', P("SET 1 ABC 123")])
prog("CR 13", "carriage return: AAAA, CR, BB", T0 + ['PRINT "AAAA";CHR$(13);"BB"'])
prog("SO 14", "enlarged text", T0 + ['PRINT CHR$(14);"BIG TEXT"', P("NORMAL AFTER")])
prog("SI 15", "change colour: red, green, blue", T0 + ['PRINT "BLACK";CHR$(15);"RED";CHR$(15);"GREEN";CHR$(15);"BLUE"'])
prog("DC4 20", "cancel enlarged", T0 + ['PRINT CHR$(14);"BIG";CHR$(20);" NORMAL"'])
prog("ESC 27", "line spacing 20 then 60 (ESC n)", T0 + ['PRINT CHR$(27);"20"', P("A"), P("B"), 'PRINT CHR$(27);"60"', P("C"), P("D")])
# ---- C graphics mode, one program per command -------------------------------------------------------------------------------------------------------
prog("DC2 18", "graphics mode then a line", G + [P("M100,-100"), P("D400,-100")])
prog("H 72", "home after a move", G + [P("M300,-300"), P("D400,-300"), P("H"), P("D200,0")])
prog("D 68", "draw a square", G + [P("M100,-100"), P("D400,-100"), P("D400,-400"), P("D100,-400"), P("D100,-100")])
prog("M 77", "move with the pen up, then draw", G + [P("M100,-100"), P("D200,-100"), P("M300,-300"), P("D400,-300")])
prog("I 73", "relative draw", G + [P("M100,-100"), P("I200,0"), P("I0,-200"), P("I-200,0"), P("I0,200")])
prog("R 82", "relative move then draw", G + [P("M100,-100"), P("R200,-200"), P("D400,-200")])
prog("L 76", "line types 0 to 3", G + [P("L0"), P("M50,-50"), P("D500,-50"), P("L1"), P("M50,-100"), P("D500,-100"), P("L2"), P("M50,-150"), P("D500,-150"), P("L3"), P("M50,-200"), P("D500,-200")])
prog("B 66", "line scale 1 to 4 with a broken line", G + [P("L1"), P("B1"), P("M50,-50"), P("D500,-50"), P("B2"), P("M50,-100"), P("D500,-100"), P("B4"), P("M50,-150"), P("D500,-150")])
prog("X 88", "axis: X 0,20,10 and X 1,60,8", G + [P("M100,-100"), P("X0,20,10"), P("M100,-100"), P("X1,60,8")])
prog("P 80", "print text in graphics mode", G + [P("M100,-100"), P("PHELLO GRAPHICS")])
prog("S 83", "alpha scale 0 to 3", G + [P("M50,-50"), P("S0"), P("PSIZE 0"), P("M50,-100"), P("S1"), P("PSIZE 1"), P("M50,-160"), P("S2"), P("PSIZE 2"), P("M50,-240"), P("S3"), P("PSIZE 3")])
prog("Q 81", "alpha rotate 0 to 3", G + [P("S1"), P("M300,-300"), P("Q0"), P("PROT0"), P("M300,-300"), P("Q1"), P("PROT1"), P("M300,-300"), P("Q2"), P("PROT2"), P("M300,-300"), P("Q3"), P("PROT3")])
prog("J 74", "pen colour 1 to 4", G + [P("J1"), P("M50,-50"), P("D400,-50"), P("J2"), P("M50,-100"), P("D400,-100"), P("J3"), P("M50,-150"), P("D400,-150"), P("J4"), P("M50,-200"), P("D400,-200")])
prog("O 79", "origin: set at 300,-300 then draw from 0,0 (the program puts the origin back at its end: it runs twice)", G + [P("M300,-300"), P("O"), P("M0,0"), P("D200,0"), P("D200,-200"), P("M-300,300"), P("O")])
prog("T 84", "back to text mode after graphics", G + [P("M100,-100"), P("D300,-100"), P("T"), P("TEXT AFTER T")])
# ---- limits worth one program each ------------------------------------------------------------------------------------------------------------------
prog("D 68", "highest coordinates 925,677", G + [P("M0,0"), P("D925,677")])
prog("D 68", "lowest coordinates -150,-250", G + [P("M0,0"), P("D-150,-250")])
prog("L 76", "line type 16 (outside 0-15)", G + [P("L16"), P("M50,-50"), P("D500,-50")])
prog("J 74", "pen 5 (outside 1-4)", G + [P("J5"), P("M50,-50"), P("D400,-50")])
prog("Q 81", "rotate 4 (outside 0-3)", G + [P("Q4"), P("M300,-300"), P("PROT4")])
prog("S 83", "scale 64 (outside 0-63)", G + [P("S64"), P("M50,-100"), P("PBIG")])
prog("D 68", "no coordinates", G + [P("M100,-100"), P("D")])
prog("M 77", "one coordinate only", G + [P("M100"), P("D200,-200")])
prog("Z", "an unknown command letter", G + [P("M100,-100"), P("Z5,5"), P("D200,-100")])

# ---- D ranges and forms taken from the related Daewoo DPL-400 manual (data/sources/comx35/dpl-400_operation-manual_3259628.pdf): same command language, other letters ----
prog("D 68", "several pairs in one line (polyline)", G + [P("D0,150,200,150,200,0,0,0")])
prog("I 73", "several pairs in one line (relative polyline)", G + [P("I0,150,200,0,0,-150,-200,0")])
prog("D 68", "highest coordinate 999", G + [P("M0,0"), P("D999,999")])
prog("D 68", "coordinate 1000 (outside -999..999)", G + [P("M0,0"), P("D1000,1000")])
prog("M 77", "lowest coordinate -999", G + [P("M-999,-999"), P("D0,0")])
prog("M 77", "coordinate -1000 (outside)", G + [P("M-1000,-1000"), P("D0,0")])
prog("L 76", "L without a number (DPL-400: type 0)", G + [P("L5"), P("M50,-50"), P("D500,-50"), P("L"), P("M50,-100"), P("D500,-100")])
prog("L 76", "line types 4 to 15", G + [P("L4"), P("M50,-20"), P("D500,-20"), P("L6"), P("M50,-40"), P("D500,-40"), P("L8"), P("M50,-60"), P("D500,-60"), P("L10"), P("M50,-80"), P("D500,-80"), P("L12"), P("M50,-100"), P("D500,-100"), P("L15"), P("M50,-120"), P("D500,-120")])
prog("S 83", "S without a number (smallest) and S63 (largest)", G + [P("S5"), P("M0,-50"), P("S"), P("PNO NUMBER"), P("S63"), P("M0,-100"), P("PX")])
prog("S 83", "scale 0 to 11 as in the DPL-400 example", G + ['FOR I=0 TO 11', 'PRINT "S"+STR$(I)', 'PRINT "PA"', 'NEXT I'])
prog("Q 81", "Q without a number", G + [P("S1"), P("M300,-300"), P("Q3"), P("PUP"), P("M300,-300"), P("Q"), P("PNOARG")])
prog("J 74", "J without a number", G + [P("J2"), P("M50,-50"), P("D400,-50"), P("J"), P("M50,-100"), P("D400,-100")])
prog("J 74", "pen 0 (the DPL-400 uses 0 to 3)", G + [P("J0"), P("M50,-50"), P("D400,-50")])
prog("X 88", "axis with negative step", G + [P("M300,-300"), P("O"), P("X0,-13,9"), P("H"), P("X1,-8,15"), P("M-300,300"), P("O")])
prog("X 88", "interval 255 and interval 256 (outside 1-255)", G + [P("M0,-100"), P("X1,2,255"), P("M0,-200"), P("X1,2,256")])
prog("X 88", "interval 0 (outside 1-255)", G + [P("M100,-100"), P("X1,10,0")])
prog("X 88", "axis number 2 (outside 0-1)", G + [P("M100,-100"), P("X2,10,10")])
prog("P 80", "text with digits and symbols", G + [P("M50,-100"), P("P0123456789 +-*/=")])
prog("O 79", "DPL-400 letters: I as set-origin, J as relative draw, A as return to text", G + [P("M100,-100"), P("J100,0,0,-100"), P("I"), P("D50,0"), P("A"), P("TEXT AFTER A")])
prog("T 84", "T inside a line with other commands", G + [P("M100,-100"), P("D300,-100T"), P("TEXT AFTER")])
prog("O 79", "two commands on one line without separator (as in the demos)", G + [P("M100,-100O"), P("D200,0"), P("M-100,100"), P("O")])
prog("DC1 17", "CHR$(17) back to text (DPL-400)", G + [P("M100,-100"), P("D300,-100"), 'PRINT CHR$(17);"AFTER 17"'])
prog("NC 29", "CHR$(29) next colour in text (DPL-400)", ['PRINT "A";CHR$(29);"B";CHR$(29);"C"'])

# ---- E how to switch the printer on (the first runs: CARD P1 + CALL (@C070) left the text on the screen) -------------------------------------------------
for sel in ["CARD P2", "CARD P3", "CARD P4", "CARD P5", "CALL (@C070)", "CALL (@C040,2)", "CARD P2:CALL (@C070)", "CARD P3:CALL (@C070)"]:
    add("on", "switch on with " + sel, ["NEW", "10 " + sel, '20 PRINT "HELLO PLOTTER"', '30 PRINT "SECOND LINE"', "40 CALL (@C050)", CL, "RUN"], wait=30)

# ---- F text mode probes after the first photos: text stayed invisible although the output went to the plotter ----------------------------------------
prog("text", "FF 0 then text (set 0 of the character ROM)", T0 + [P("TEXT AFTER FF0")])
prog("text", "FF 1, FF 2, FF 3 with a text line each", ['PRINT CHR$(12);"1"', P("SET ONE"), 'PRINT CHR$(12);"2"', P("SET TWO"), 'PRINT CHR$(12);"3"', P("SET THREE")])
prog("text", "explicit text mode: DC2 then T, then text", G + [P("T"), P("EXPLICIT TEXT MODE")])
prog("text", "explicit text mode: DC2 then DC4 (CHR$(20)), then text", G + ['PRINT CHR$(20)', P("AFTER DC4")])
prog("text", "text then CR and LF, five lines", T0 + [P("LINE ONE"), P("LINE TWO"), P("LINE THREE"), P("LINE FOUR"), P("LINE FIVE")])
prog("P 80", "graphics P with a set chosen first (FF 0)", T0 + G + [P("M100,-100"), P("PGRAPHIC TEXT")])


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XX")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
