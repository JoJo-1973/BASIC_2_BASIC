"""Block B38-fix (ids XU...): repeat of the B37-redo cases that were wrong or inconclusive, prepared on 2026-12-29 after reading B37 (results in data/sources/comx35/coverage_redo.csv).
Syntax checked before writing (rule of 2026-12-29): string arrays take no DIM (error 3, docs/systems/comx35-test-results.md); DOS commands need DOS NEW after an error above 100 and the file
reopened after it (DOS NEW closes the files); PUTRD/PUTWR/GETRD/GETWR `DOS PUTRD,*WN,P` (COMX_DOS_commands_analysis.md); the monitor menus show digits (MON: 1-5 and 0, DMON: 1-3).
 A  DOS pointer 255 and 256 with PUTRD and PUTWR: error 103, then DOS NEW, the file opened again, then GETRD / GETWR (B34 read the pointer right after the error)
 B  the manual example of DOS WRITE and APPF, without DIM, with a file name that is not on the disk
 C  PEEK of the card ROM and of the EPROM boards as numbers with a separator (B37 printed them without one)
 D  plotter BS and VT: the late keys start with an empty line (the first character after the window switch is lost)
 E  monitors: MON digits 1 2 3 4 5 0 without Enter; DMON digits with Enter and with filler lines
 F  CALL (@C040,n) and the bare CALL: the first typed line after the restart is lost, two empty lines absorb it
 G  DOS LABEL and DOS DATE on the box alone (the error line was scrolled out in B37); USB DATE with a date string
Results go into data/sources/comx35/coverage_fix.csv. Observation: the screenshot, short output (CPOS(0,0):CLS first)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
CASES = []
COUNT = [0]
BX = {"base": "box", "shot_title": T}
SB = {"base": "superboard", "shot_title": T}
FM = {"base": "fm_eprom", "shot_title": T}
SE = {"base": "serial_eprom", "shot_title": T}


def S(x):
    return Q + x + Q


def add(entry, prop, title, keys, wait=60, **ex):
    COUNT[0] += 1
    c = {"id": "XU%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B38-fix", "title": "%s: %s" % (entry, title),
         "description": "Fix block, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


NUM = ["DIM B(3)", "B(1)=1:B(2)=2:B(3)=3"]
MK = ["DOS CREATE,*1," + S("T1")]

# ---- A pointer 255 / 256: error, DOS NEW, open again, read the pointer -------------------------------------------------------------------------------
for _n, _g in (("PUTRD", "GETRD"), ("PUTWR", "GETWR")):
    for _p in (255, 256):
        add("DOS " + _n, "LIMITS", "pointer %d, then DOS NEW, OPEN again, then %s" % (_p, _g), ["DOS NEW"] + NUM + MK + ["DOS WRITE,*1,B(3)", "DOS CLOSE,*1", "DOS OPEN,*1," + S("T1"), CL,
            "DOS %s,*1,%d" % (_n, _p), "DOS NEW", "DOS OPEN,*1," + S("T1"), "DOS %s,*1,P" % _g, "PRINT P"], wait=90, **BX)

# ---- B the manual example, no DIM ---------------------------------------------------------------------------------------------------------------------------
add("DOS WRITE", "EFFECT", "manual example without DIM: Y$(3) filled by READ, CREATE, WRITE, CLOSE, APPF, WRITE, CLOSE, catalogue", ["DOS NEW", "NEW", "10 DATA " + S("AA") + "," + S("BB") + "," + S("CC"),
    "20 FOR I=1 TO 3", "30 READ Y$(I)", "40 NEXT I", "50 DOS CREATE,*1," + S("DEMOT"), "60 DOS WRITE,*1,Y$(3)", "70 DOS CLOSE,*1", "80 DOS APPF,*1," + S("DEMOT"),
    "90 DOS WRITE,*1,Y$(3)", "100 DOS CLOSE,*1", "110 PRINT " + S("AFTER"), CL, "RUN", "DOS CAT"], wait=150, **BX)

# ---- C PEEK as numbers with a separator ------------------------------------------------------------------------------------------------------------------------
add("USB card V1.0", "ENTRY", "PEEK of the 13 bytes at C00A as numbers, in a program", ["NEW", "10 FOR I=0 TO 12:PRINT PEEK(@C00A+I);" + S(",") + ";:NEXT I", CL, "RUN"], wait=60, **dict(BX, slot1_rom="usb_super.bin"))
add("EPROM switchboard", "ENTRY", "PEEK of the 8 bytes at C000 as numbers, in a program, F&M EPROM preset", ["NEW", "10 FOR I=0 TO 7:PRINT PEEK(@C000+I);" + S(",") + ";:NEXT I", CL, "RUN"], wait=60, **FM)
add("EPROM switchboard", "ENTRY", "PEEK of the 8 bytes at C000 as numbers, in a program, serial EPROM preset", ["NEW", "10 FOR I=0 TO 7:PRINT PEEK(@C000+I);" + S(",") + ";:NEXT I", CL, "RUN"], wait=60, **SE)

# ---- D plotter BS and VT -------------------------------------------------------------------------------------------------------------------------------------------
_OLD = json.load(open(PATH, encoding="utf-8"))
for pre in ("XV30", "XV31"):
    for c in _OLD:
        if c["id"].startswith(pre + " ") and c.get("block") == "B37-redo":
            COUNT[0] += 1
            n = dict(c)
            n["id"] = "XU%d AGAIN %s" % (COUNT[0], c["id"].split(" ", 1)[1].replace("REPEAT ", ""))
            n["title"] = "AGAIN %s" % c["title"].replace("REPEAT ", "")
            n["block"] = "B38-fix"
            n["late_keys"] = ["", "RUN"]   # the first character typed after the window switch is lost: an empty line first
            n["wait_s"] = 70
            CASES.append(n)
            break
    else:
        raise SystemExit("no case " + pre)

# ---- E monitors -----------------------------------------------------------------------------------------------------------------------------------------------------
for k in ("1", "2", "3", "4", "5", "0"):
    add("USB MON", "KEYS", "menu key %s without Enter" % k, [CL, "USB MON", k + "~"], wait=40, **SB)
for k in ("1", "2", "3"):
    add("USB DMON", "KEYS", "menu key %s followed by Enter" % k, [CL, "USB DMON", k], wait=40, **SB)
add("USB DMON", "KEYS", "menu key 1 without Enter after three filler lines", [CL, "USB DMON", "", "", "", "1~"], wait=40, **SB)

# ---- F CALL (@C040,n): the restart and the line that follows it ----------------------------------------------------------------------------------------
for t, k in (("CALL (@C040,2), two empty lines, PRINT 1", ["CALL (@C040,2)", "", "", "PRINT 1"]), ("CALL (@C040,1), two empty lines, PRINT 1", ["CALL (@C040,1)", "", "", "PRINT 1"]),
             ("CALL (@C040,3), two empty lines, PRINT 1", ["CALL (@C040,3)", "", "", "PRINT 1"]), ("no card selected, CALL (@C040), two empty lines, PRINT 1", ["CALL (@C040)", "", "", "PRINT 1"])):
    add("CALL (@C040)", "R8", t, [CL] + k, wait=60, **BX)

# ---- G DOS LABEL and DATE on the box alone; USB DATE with a string ------------------------------------------------------------------------------------------
add("DOS LABEL", "EFFECT", "box, after DOS NEW, the name alone", [CL, "DOS NEW", "DOS LABEL," + S("NEWNAME")], wait=60, **BX)
add("DOS DATE", "EFFECT", "box, after DOS NEW, the date alone", [CL, "DOS NEW", "DOS DATE," + S("01-01-85")], wait=60, **BX)
add("USB DATE", "EFFECT", "CARD S1, a date string, then USB DATE, Superboard preset", [CL, "CARD S1", "USB DATE," + S("01-01-85"), "USB DATE"], wait=60, **dict(SB, slot1_rom="usb_super.bin"))


def main():
    for c in CASES:
        if "PLOTTER BS 8" in c["title"]:
            c["hold_note"] = "The script loads pl80.bin and types RUN. Close any window over the desktop first (for example Windows Security). If RUN arrived as UN, type RUN and Enter. The control is yours: take the screenshot of the plotter result yourself (A, B, backspace, C), then press Enter here."
        if "PLOTTER VT 11" in c["title"]:
            c["hold_note"] = "The script loads pl80.bin and types RUN. Close any window over the desktop first (for example Windows Security). If RUN arrived as UN, type RUN and Enter. The control is yours: take the screenshot of the plotter result yourself (A, B, reverse line feed, C), then press Enter here."
    for c in CASES:
        if c["raw_keys"] and c["raw_keys"][-1] == "DOS CAT":
            c["hold_note"] = "The catalogue stops after 16 entries: press SPACE (look at page 2; press SPACE again if it stops again). Say what the last page shows, then press Enter here."
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    keep = [c for c in _OLD if c.get("block") != "B38-fix"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
