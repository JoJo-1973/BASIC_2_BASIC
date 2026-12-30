"""Block B39-keys (ids XT...): the keys of the Superboard monitors, with the wait loops added to <key_input> (field key_input_extra), prepared on 2026-12-29.
Addresses and keys from the messages of comx35 of 2026-12-29 (1620, 1700, 1730, 1800; INFERRED from sb.c000-4.bin and sb.c000-6.bin): the CPU addresses are those of the bank in $C000-$DFFF.
 MON  (bank 4): main menu loop $C7B3, keys 1 CHANGE, 2 HEXDUMP, 3 MOVE, 4 AUTO-STORE, 5 READ REGISTERS, 0 STOP; CHANGE screen loop $C91D, keys S slot, K bank, N NVRAM, V mode
 DMON (bank 6): main menu loop $C5A5, keys 1 CHANGE, 2 HEXDUMP, 3 BACK TO BASIC; CHANGE screen loops $C6C0 and $C8BA, keys t (track), k (side), s (save track), l (load track)
Each key is one line ending in "~" (no Enter); the file letters are capitals (Emma swaps the case: S gives the plain letter $73).
Results go into data/sources/comx35/coverage_hold.csv. Observation: the screenshot."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
T = "MC6845|1870|COMX|VIS"
CL = "CPOS(0,0):CLS"
SB = {"base": "superboard", "shot_title": T}
CASES = []
COUNT = [0]


def add(entry, prop, title, keys, wait=40, **ex):
    COUNT[0] += 1
    c = {"id": "XT%d %s: %s" % (COUNT[0], entry, title), "machines": ["box"], "block": "B39-keys", "title": "%s: %s" % (entry, title),
         "description": "Keys block, entry %s, property %s: %s [observation: screenshot; no printer]" % (entry, prop, title), "raw_keys": keys, "no_printer": True,
         "wait_s": wait, "screen_only": True, "covers": [], "rulet_entry": entry, "rulet_property": prop}
    c.update(ex)
    CASES.append(c)


MON = dict(SB, key_input_extra="0xc7b3, 0xc91d")
for k, w in (("1", "CHANGE"), ("2", "HEXDUMP"), ("3", "MOVE"), ("4", "AUTO-STORE"), ("5", "READ REGISTERS"), ("0", "STOP")):
    add("USB MON", "KEYS", "main menu key %s (%s)" % (k, w), [CL, "USB MON", k + "~"], **MON)
for k, w in (("S", "slot"), ("K", "bank"), ("N", "NVRAM"), ("V", "mode")):
    add("USB MON", "KEYS", "CHANGE screen, key %s (%s)" % (k, w), [CL, "USB MON", "1~", k + "~"], **MON)
DMON = dict(SB, key_input_extra="0xc5a5, 0xc6c0, 0xc8ba")
for k, w in (("1", "CHANGE"), ("2", "HEXDUMP"), ("3", "BACK TO BASIC")):
    add("USB DMON", "KEYS", "main menu key %s (%s)" % (k, w), [CL, "USB DMON", k + "~"], **DMON)
for k, w in (("T", "track"), ("K", "side"), ("S", "save track"), ("L", "load track")):
    add("USB DMON", "KEYS", "CHANGE screen, key %s (%s)" % (k, w), [CL, "USB DMON", "1~", k + "~"], **DMON)


def main():
    for c in CASES:
        k = c["raw_keys"][-1].rstrip("~")
        if c["rulet_entry"] == "USB MON":
            c["hold_note"] = ("Press the key %s%s. Say whether the screen changes and what it shows. Then press 0 (menu STOP) or DEL to go back, then press Enter here."
                              % (k, " on the MONITOR! menu" if c["title"].startswith("USB MON: main") else " on the CHANGE screen (press 1 on the menu first)"))
        else:
            c["hold_note"] = ("Press the key %s%s. Say whether the screen changes and what it shows. Then press DEL to go back, then press Enter here."
                              % (k.lower() if k in "TKSL" else k, " on the monitor menu" if c["title"].startswith("USB DMON: main") else " on the CHANGE screen (press 1 on the menu first)"))
    for c in CASES:
        assert all(k == k.upper() for k in c["raw_keys"]), (c["id"], c["raw_keys"])
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if c.get("block") != "B39-keys"]
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
