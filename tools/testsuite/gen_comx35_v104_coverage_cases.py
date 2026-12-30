"""Appends the blocks B19-v104-1..4 and B19-v104-serial to tests/comx35/tests.json: the coverage of COMX35_BASIC_V104 (BASIC V1.04, ROM comix.1.04_hsdc.1.00_pal.bin).
Ids start with XR and are replaced at every run; nothing else in tests.json is touched.

  python tools/testsuite/gen_comx35_v104_coverage_cases.py          (writes tests.json)
  python tools/testsuite/gen_comx35_v104_coverage_cases.py --dry

1. Every case of tests.json that covers an item of V1.04 (tests/coverage/COMX35_BASIC_V104.json: the keys `error:0:` of V1.00 are `error:4:` in V1.04) is
   cloned with the ROM of V1.04 in the box (field `rom`), the same keys typed, the covers mapped; the clone carries `"dialect": "COMX35_BASIC_V104"`, which is
   what gen_from_db.py looks at (V1.04 counts only these cases, the V1.00 dialects only the others). Cases that read a tape of another case (`cassette_dir`) and
   the PSAVE/DSAVE cases (they go on the serial line) are not cloned: block B19-v104-serial does them on the machine of Emma (field `base` = "hsdc").
2. B19-v104-serial: the 5 differences of V1.04 (BAUD, PSAVE, PLOAD, DSAVE, DLOAD): the bytes of PSAVE/DSAVE go to the file serial.bin of the case; PLOAD and
   DLOAD read the file of the case named in `serial_from`. RENUMBER E63 is not tried (as in V1.00).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
REPORT = os.path.join(ROOT, "tests", "coverage", "COMX35_BASIC_V104.json")
ROM = "comix.1.04_hsdc.1.00_pal.bin"
CODE = "COMX35_BASIC_V104"
PER_BLOCK = 32
SKIP = ("XD", "XR", "XL", "XE")          # the blocks about V1.04 itself and the word probes (they cover nothing)
SERIAL_WORDS = (":PSAVE", ":DSAVE", ":PLOAD", ":DLOAD", ":BAUD")


_pe = os.path.join(ROOT, "tests", "comx35", "covers_extra.json")
EXTRA = json.load(open(_pe, encoding="utf-8")) if os.path.exists(_pe) else {}


def mapk(k):
    return k.replace("error:0:", "error:4:", 1) if k.startswith("error:0:") else k


def serial_cases(n):
    """The 8 cases of the machine of Emma; n = number of the clones, the ids go on from n + 1."""
    hs = {"base": "hsdc", "dialect": CODE, "machines": ["box"], "no_printer": True, "screen_only": True, "shot_title": "MC6845|1870|COMX|VIS"}
    out = []
    names = {}

    def add(key, title, keys, wait, covers, why, src=None):
        cid = "XR%d %s" % (n + len(out) + 1, title)
        names[key] = cid
        c = dict(hs, id=cid, title=title, raw_keys=keys, wait_s=wait, covers=covers,
                 description=why + " [observation: screenshot; the serial bytes are in serial.bin of the case]")
        if src:
            c["serial_from"] = names[src]
        out.append(c)
    add("ps", "serial PSAVE of a program", ["10 PRINT 1", "PSAVE"], 40, ["difference:PSAVE", "no_errors:PSAVE:candidate"], "PSAVE on the serial line: READY or an error; the bytes are in serial.bin (42 bytes in B15).")
    add("ds", "serial DSAVE of a variable", ["A=5", "DSAVE"], 40, ["difference:DSAVE", "no_errors:DSAVE:candidate"], "DSAVE on the serial line (8 bytes in B15).")
    add("pl", "serial PLOAD of the file of PSAVE", ["NEW", "PLOAD", "LIST", "RUN"], 60, ["difference:PLOAD", "no_errors:PLOAD:candidate"], "PLOAD reads the bytes written by the PSAVE case: is the program there?", "ps")
    add("dl", "serial DLOAD of the file of DSAVE", ["PRINT A", "DLOAD", "PRINT A"], 60, ["difference:DLOAD", "no_errors:DLOAD:candidate"], "DLOAD reads the bytes written by the DSAVE case: is A 5?", "ds")
    add("ba", "serial BAUD with nothing on the line", ["BAUD", "PRINT 1"], 30, ["difference:BAUD", "no_errors:BAUD:candidate"], "BAUD waits for a signal on the serial input: does it return to READY? (the key line after it shows)")
    add("pl2", "serial PLOAD of a data file", ["NEW", "PLOAD", "LIST"], 60, [], "PLOAD of the file that DSAVE wrote: which error?", "ds")
    add("dl2", "serial DLOAD of a program file", ["DLOAD", "PRINT A"], 60, [], "DLOAD of the file that PSAVE wrote: which error?", "ps")
    add("to", "TOUT on V1.04", ["TOUT", "PRINT 1"], 20, ["no_errors:TOUT:candidate"], "TOUT is not a word of V1.04 (BAUD replaces it): what happens?")
    return out


def main():
    items = {i["key"] for i in json.load(open(REPORT, encoding="utf-8"))["items"]}
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not str(c.get("block", "")).startswith("B19-v104")]
    clones = []
    for c in keep:
        if c["id"].startswith(SKIP) or c.get("cassette_dir") or c.get("cassette") or c.get("serial_from") or c.get("rom") or c.get("base"):
            continue
        cov = sorted({mapk(k) for k in c.get("covers", []) + EXTRA.get(c["id"], [])} & items)
        if not cov or any(w in k for k in cov for w in SERIAL_WORDS):
            continue
        d = {k: v for k, v in c.items() if k not in ("block", "verified")}
        d.update({"id": "XR%d V1.04 %s" % (len(clones) + 1, c["title"][:60]), "title": "V1.04: " + c["title"], "rom": ROM, "dialect": CODE, "covers": cov})
        clones.append(d)
    n = len(clones)
    blocks = max(1, (n + PER_BLOCK - 1) // PER_BLOCK)
    for i, d in enumerate(clones):
        d["block"] = "B19-v104-%d" % (i * blocks // n + 1)
    ser = serial_cases(n)
    for s_ in ser:
        s_["block"] = "B19-v104-serial"
    covered = {k for c in clones + ser for k in c["covers"]}
    print("%d clones in %d blocks, %d serial cases; items %d, covered %d; not covered: %s" % (n, blocks, len(ser), len(items), len(covered & items), sorted(items - covered)))
    if "--dry" in sys.argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + clones + ser, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    print("-> %s (%d cases)" % (PATH, len(keep) + n + len(ser)))


if __name__ == "__main__":
    sys.exit(main())
