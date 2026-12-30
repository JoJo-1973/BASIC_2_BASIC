"""Block B36-last (ids XW...): the last groups of the COMX-35 test points, prepared on 2026-12-29 from docs/systems/comx35-open.md and the survey of B33, B34 and B35.
 A  USB CARD V1.0 (usb_super.bin, 8 KB at $C000-$DFFF, three LBR entries at $C010) in the slot of the box: entries, the selector, the CARD forms
 B  R8 at CALL (@C040) with no argument after a call with an argument (open question R8 of comx35-open.md)
 C  RAM card: CARD B15 and B16, CARD B with expressions, CALL (@EAF0) and (@EAD0) (WHO), CALL (@EA5D) and (@EA6D) (BANK)
 D  HSDC: the pointers after a PLOAD that gets its data (C2302 rerun with the file of the PSAVE of XR164 on the line)
 E  BAUD with a signal on EF4: the file of a serial PSAVE as input, the timing bytes $BFF9 and $BFFA before and after
 F  EPROM switchboard: CALL (@C000) with the F&M and the serial EPROM presets
 G  keys of the Superboard monitors (USB MON, USB DMON), one key per case
Results go into data/sources/comx35/coverage_last.csv (case, entry, property, input, base, result, error). Observation: the screenshot, short output (CPOS(0,0):CLS first).
Each key line is typed with a carriage return after it (the backend writes CRLF after every line)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
CASES = []
COUNT = [0]
BX = {"base": "box", "shot_title": T}
SB = {"base": "superboard", "shot_title": T}
HS = {"base": "hsdc", "shot_title": T}
FM = {"base": "fm_eprom", "shot_title": T}
SE = {"base": "serial_eprom", "shot_title": T}
PEEKS = "PRINT PEEK(@BFF9),PEEK(@BFFA)"
PSAVE_CASE = "XR164 serial PSAVE of a program"   # the id of the case whose serial.bin holds a PSAVE of 10 PRINT 1
DSAVE_CASE = "XR165 serial DSAVE of a variable"


def add(entry, prop, title, keys, wait=30, **ex):
    COUNT[0] += 1
    c = {"id": "XW%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B36-last", "title": "%s: %s" % (entry, title),
         "description": "Last groups, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


# ---- A USB CARD V1.0: the ROM replaces the printer ROM of slot 1 ---------------------------------------------------------------------------------------
U10 = dict(BX, slot1_rom="usb_super.bin")
for t, k in (("start screen", ["PRINT 1"]), ("CALL (@C010)", ["CALL (@C010)"]), ("CALL (@C013)", ["CALL (@C013)"]), ("CALL (@C016)", ["CALL (@C016)"]),
             ("CARD P1", ["CARD P1"]), ("CARD P0", ["CARD P0"]), ("CARD P with no number", ["CARD P"]), ("CALL (@C040)", ["CALL (@C040)"]),
             ("CALL (@C040,0)", ["CALL (@C040,0)"]), ("CALL (@C040,1)", ["CALL (@C040,1)"]), ("CALL (@C040,10)", ["CALL (@C040,10)"]),
             ("CALL (@C040,11)", ["CALL (@C040,11)"]), ("CALL (@C040,21)", ["CALL (@C040,21)"]), ("CALL (@C040,22)", ["CALL (@C040,22)"]),
             ("PEEK of the banner at C00A", ["FOR I=0 TO 12:PRINT CHR$(PEEK(@C00A+I));:NEXT"])):
    add("USB card V1.0", "ENTRY", t, [CL] + k, wait=40, **U10)

# ---- B R8 at CALL (@C040) -------------------------------------------------------------------------------------------------------------------------------
for t, k in (("CALL (@C040,11) then CALL (@C040)", ["CALL (@C040,11)", "CALL (@C040)"]),
             ("CALL (@C040,1) then CALL (@C040)", ["CALL (@C040,1)", "CALL (@C040)"]),
             ("CALL (@C040,2) then CALL (@C040)", ["CALL (@C040,2)", "CALL (@C040)"]),
             ("CALL (@C040) alone, fresh start", ["CALL (@C040)"]),
             ("CALL (@C040,2,3) then CALL (@C040)", ["CALL (@C040,2,3)", "CALL (@C040)"]),
             ("CALL (@C040,11) then CALL (@C040) twice", ["CALL (@C040,11)", "CALL (@C040)", "CALL (@C040)"])):
    add("CALL (@C040)", "R8", t, [CL] + k, wait=40, **BX)

# ---- C RAM card: CARD Bm, WHO, BANK ---------------------------------------------------------------------------------------------------------------------
for t, k in (("CARD B15", ["CARD B15"]), ("CARD B16", ["CARD B16"]), ("CARD B with no number", ["CARD B"]), ("CARD B1+1", ["CARD B1+1"]),
             ("CALL (@EAF0)", ["CALL (@EAF0)"]), ("CALL (@EAD0)", ["CALL (@EAD0)"]), ("CALL (@EA5D)", ["CALL (@EA5D)"]), ("CALL (@EA6D)", ["CALL (@EA6D)"]),
             ("CARD B3 then CALL (@EAF0)", ["CARD B3", "CALL (@EAF0)"]), ("CARD B3 then CALL (@EAD0)", ["CARD B3", "CALL (@EAD0)"])):
    add("CARD B", "ENTRY", t, [CL] + k, wait=40, **BX)

# ---- D HSDC pointers after a PLOAD that receives its data (C2302 with a signal) -------------------------------------------------------------------------
add("PLOAD", "EFFECT", "pointers after PLOAD of the file of XR164", ["NEW", "PLOAD", CL, "PRINT PEEK(@4281),PEEK(@4282),PEEK(@4283),PEEK(@4284)",
    "PRINT PEEK(@4290),PEEK(@4291),PEEK(@4292),PEEK(@4293)", "PRINT PEEK(@4294),PEEK(@4295),PEEK(@4298),PEEK(@4299)",
    "PRINT PEEK(@429A),PEEK(@429B),PEEK(@429C),PEEK(@429D)", "LIST"], wait=70, serial_from=PSAVE_CASE, **HS)
add("PLOAD", "EFFECT", "pointers before any PLOAD (same PEEKs)", [CL, "PRINT PEEK(@4281),PEEK(@4282),PEEK(@4283),PEEK(@4284)",
    "PRINT PEEK(@4290),PEEK(@4291),PEEK(@4292),PEEK(@4293)", "PRINT PEEK(@4294),PEEK(@4295),PEEK(@4298),PEEK(@4299)",
    "PRINT PEEK(@429A),PEEK(@429B),PEEK(@429C),PEEK(@429D)"], wait=40, **HS)

# ---- E BAUD with a signal on EF4 ------------------------------------------------------------------------------------------------------------------------
add("BAUD", "EFFECT", "timing bytes before and after, the stream of a PSAVE as signal", [CL, PEEKS, "BAUD", PEEKS, "PRINT 1"], wait=70, serial_from=PSAVE_CASE, **HS)
add("BAUD", "EFFECT", "timing bytes before and after, the stream of a DSAVE as signal", [CL, PEEKS, "BAUD", PEEKS, "PRINT 1"], wait=70, serial_from=DSAVE_CASE, **HS)
add("BAUD", "EFFECT", "BAUD twice, the stream of a PSAVE as signal", [CL, PEEKS, "BAUD", PEEKS, "BAUD", PEEKS], wait=80, serial_from=PSAVE_CASE, **HS)
add("BAUD", "EFFECT", "BAUD then PLOAD of the same stream", ["NEW", CL, "BAUD", PEEKS, "PLOAD", "LIST"], wait=90, serial_from=PSAVE_CASE, **HS)
add("BAUD", "EFFECT", "timing bytes before and after, NTSC machine", [CL, PEEKS, "BAUD", PEEKS, "PRINT 1"], wait=70, serial_from=PSAVE_CASE,
    base="hsdc_ntsc", shot_title=T)
add("BAUD", "EFFECT", "timing bytes with nothing on the line (reference)", [CL, PEEKS, "BAUD"], wait=40, **HS)

# ---- F EPROM switchboard --------------------------------------------------------------------------------------------------------------------------------
for t, k in (("CALL (@C000), F&M EPROM preset", ["CALL (@C000)"]), ("CALL (@C003), F&M EPROM preset", ["CALL (@C003)"]),
             ("PEEK of the first bytes at C000, F&M EPROM preset", ["FOR I=0 TO 7:PRINT PEEK(@C000+I);:NEXT"])):
    add("EPROM switchboard", "ENTRY", t, [CL] + k, wait=40, **FM)
for t, k in (("CALL (@C000), serial EPROM preset", ["CALL (@C000)"]), ("PEEK of the first bytes at C000, serial EPROM preset", ["FOR I=0 TO 7:PRINT PEEK(@C000+I);:NEXT"])):
    add("EPROM switchboard", "ENTRY", t, [CL] + k, wait=40, **SE)

# ---- G keys of the Superboard monitors (one key line after the statement; the backend adds a carriage return) -------------------------------------------
for k in ("S", "K", "N", "V", "C", "P", "+", "-", ".", "?"):
    add("USB MON", "KEYS", "key %s after USB MON" % k, [CL, "USB MON", k], wait=40, **SB)
for k in ("+", "-", "S", "?"):
    add("USB DMON", "KEYS", "key %s after USB DMON" % k, [CL, "USB DMON", k], wait=40, **SB)

# ---- H reruns of the cases of B34 and B35 that did not finish or lost the ROM dialog (read 2026-12-29), with longer waits ----------------------------------
_OLD = json.load(open(PATH, encoding="utf-8"))


def rerun(prefix, wait):
    for c in _OLD:
        if c["id"].startswith(prefix + " "):
            COUNT[0] += 1
            n = dict(c)
            n["id"] = "XW%d RERUN %s" % (COUNT[0], c["id"].split(" ", 1)[1])
            n["title"] = "RERUN %s" % c["title"]
            n["block"] = "B36-last"
            n["wait_s"] = wait
            CASES.append(n)
            return
    raise SystemExit("no case " + prefix)


for pre in ("XY10", "XY16", "XY17", "XY28"):   # DOS WRITE A$(5), the program with WRITE, READ numbers, READ a string: the screen stopped before the answer
    rerun(pre, 150)
for pre in ("XX6", "XX8"):   # plotter BS and VT: the file dialog of the ROM was still open in the photo
    rerun(pre, 60)

# ---- I follow-ups of what the night results showed -------------------------------------------------------------------------------------------------------
CAT1 = ["DOS CREATE,*1," + chr(34) + "T1" + chr(34), "DOS CLOSE,*1", "DOS CAT", ""]
add("DOS CAT", "PAGING", "catalogue after one more file, then a key", [CL] + CAT1, wait=60, **BX)
add("DOS CAT", "PAGING", "catalogue then two keys", [CL, "DOS CAT", "", ""], wait=60, **BX)
add("DOS LABEL", "DATE", "a date string 01-01-85, then catalogue", [CL, "DOS LABEL," + chr(34) + "01-01-85" + chr(34), "DOS CAT"], wait=60, **BX)
add("DOS LABEL", "DATE", "a name and a date 01-01-85, then catalogue", [CL, "DOS LABEL," + chr(34) + "NEWNAME" + chr(34) + "," + chr(34) + "01-01-85" + chr(34), "DOS CAT"], wait=60, **BX)
add("PRINT", "PRECISION", "ten additions of 0.1 inside a program", ["NEW", "10 A=0", "20 FOR I=1 TO 10", "30 A=A+0.1", "40 NEXT I", "50 PRINT A", "60 IF A=1 THEN PRINT " + chr(34) + "EQUAL" + chr(34), CL, "RUN"], wait=60, **BX)
add("PRINT", "PRECISION", "hundred additions of 0.01 inside a program", ["NEW", "10 A=0", "20 FOR I=1 TO 100", "30 A=A+0.01", "40 NEXT I", "50 PRINT A", "60 IF A=1 THEN PRINT " + chr(34) + "EQUAL" + chr(34), CL, "RUN"], wait=60, **BX)
add("PRINT", "COMPARE", "a relational test in IF: 0.1+0.2=0.3", ["NEW", "10 IF 0.1+0.2=0.3 THEN PRINT " + chr(34) + "EQUAL" + chr(34), "20 PRINT " + chr(34) + "END" + chr(34), CL, "RUN"], wait=40, **BX)


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != "B36-last"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
