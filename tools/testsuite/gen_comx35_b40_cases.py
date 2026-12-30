"""Block B40-date (ids XA...): USB DATE and USB TIME with the separators read by comx35 in sb.c000-0.bin (message 2026-12-29-1900): date = three digit groups
separated by "/" (NVRAM default 2F FC FD FE), time separator ":". Order of the fields and validation are not known: the cases decide them.
Superboard preset, usb_super.bin in slot 1, CARD S1 first (as C3157). Results go into data/sources/comx35/coverage_fix.csv. Observation: the screenshot."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
Q = '"'
SB = dict(base="superboard", shot_title=T, slot1_rom="usb_super.bin")
CASES = []
COUNT = [0]


def S(x):
    return Q + x + Q


def add(entry, prop, title, keys, wait=60, **ex):
    COUNT[0] += 1
    c = {"id": "XA%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B40-date", "title": "%s: %s" % (entry, title),
         "description": "Date block, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


for d, p, t in (("01/01/85", "EFFECT", "01/01/85, then read it back"), ("31/12/85", "FORMAT", "31/12/85: day first?"), ("12/31/85", "FORMAT", "12/31/85: month first?"),
                ("85/12/31", "FORMAT", "85/12/31: year first?"), ("01-01-85", "FORMAT", "01-01-85 with minus signs (C3157 again, for comparison)"),
                ("1/1/85", "LIMITS", "1/1/85: groups of one digit"), ("32/01/85", "LIMITS", "32/01/85: day 32"), ("00/00/00", "LIMITS", "00/00/00: lowest values"),
                ("01/01/1985", "LIMITS", "01/01/1985: 10 characters")):
    add("USB DATE", p, t, [CL, "CARD S1", "USB DATE," + S(d), "USB DATE"], **SB)
for d, p, t in (("12:30:45", "EFFECT", "12:30:45, then read it back"), ("25:61:61", "LIMITS", "25:61:61: values out of range"), ("12:30", "LIMITS", "12:30: two groups"),
                ("12/30/45", "FORMAT", "12/30/45 with slashes")):
    add("USB TIME", p, t, [CL, "CARD S1", "USB TIME," + S(d), "USB TIME"], **SB)


def main():
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XA")]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
