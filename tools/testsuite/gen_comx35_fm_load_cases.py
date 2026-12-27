"""Blocks B31-fm-load (ids XP...): F&M BASIC V2.00 loaded from `Comx/F&M Basic/F&M Basic.comx` at start with the Emma option -s (load) or -r (load and run), box configuration.
Part 1: the measurements asked by comx35 and Emulatori (banner, MEM, pointers, bytes at $4400 and $5000); part 2: the 37 examples of COMX35_FM_V200_layer.
Keys: CALL (@5000) starts F&M BASIC after -s; a few empty lines wait for the banner."""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "tests", "comx35", "tests.json")
CSV = os.path.join(ROOT, "data", "sources", "comx35", "coverage_examples.csv")
T = "MC6845|1870|COMX|VIS"
Q = '"'
CL = "CPOS(0,0):CLS"
F = "F&M Basic\\F&M Basic.comx"
S, R = "-s|" + F, "-r|" + F
CALL = ["CALL (@5000)", "", "", ""]
CASES = []


def add(block, title, keys, why, load, wait=45, eid=None):
    CASES.append({"id": "XP%d %s" % (len(CASES) + 1, title), "machines": ["box"], "block": block, "title": title, "description": why + " [observation: screenshot; no printer]",
                  "raw_keys": keys, "no_printer": True, "wait_s": wait, "screen_only": True, "covers": [], "base": "box", "shot_title": T, "comx_load": load})


def pk(*addrs):
    return ["PRINT " + ",".join("PEEK(@%X)" % a for a in addrs[i:i + 4]) for i in range(0, len(addrs), 4)]


B = "B31-fm-load"
add(B, "-s then CALL (@5000): banner", CALL, "Banner after loading with -s and starting with CALL (@5000).", S)
add(B, "-r: loads and runs", [], "Start screen with -r (load and run).", R)
add(B, "-s then CALL (@5000): MEM and pointers $4281-$4293", CALL + [CL, "PRINT MEM"] + pk(0x4281, 0x4282, 0x4283, 0x4284) + pk(0x4290, 0x4291, 0x4292, 0x4293), "comx35 request: PRINT MEM and the pointers after the F&M start.", S)
add(B, "-s then CALL (@5000): pointers $4294-$429D", CALL + [CL] + pk(0x4294, 0x4295, 0x4296, 0x4297) + pk(0x4298, 0x4299, 0x429A, 0x429B) + pk(0x429C, 0x429D), "Emulatori request: the rest of $4290-$4299 and $429A-$429D.", S)
add(B, "-s then CALL (@5000): $42D0-$42DF", CALL + [CL] + pk(*range(0x42D0, 0x42E0)), "Emulatori request: 16 bytes at $42D0.", S)
add(B, "-s then CALL (@5000): first 16 bytes at $4400", CALL + [CL] + pk(*range(0x4400, 0x4410)), "Emulatori request: the loaded data at $4400.", S)
add(B, "-s then CALL (@5000): first 16 bytes at $5000", CALL + [CL] + pk(*range(0x5000, 0x5010)), "Emulatori request: the start routine at $5000.", S)
add(B, "-s without CALL: first 16 bytes at $4400", [CL] + pk(*range(0x4400, 0x4410)), "Where does the load put the data (before the start)?", S, wait=30)
add(B, "-s without CALL: pointers $4281-$4293", [CL] + pk(0x4281, 0x4282, 0x4283, 0x4284) + pk(0x4290, 0x4291, 0x4292, 0x4293), "Pointers after the load only.", S, wait=30)
add(B, "-r: MEM and pointers $4281-$4293", [CL, "PRINT MEM"] + pk(0x4281, 0x4282, 0x4283, 0x4284) + pk(0x4290, 0x4291, 0x4292, 0x4293), "The same after -r (loaded and run at start).", R)
add(B, "-s then CALL (@5000): PRINT 1 and FOO", CALL + [CL, "PRINT 1", "FOO", "PRINT 2"], "F&M start: does PRINT run and what is the message of an unknown word?", S)


def keys(code):
    lines = [l for l in code.replace("\r", "").split("\n") if l.strip()]
    numbered = any(re.match(r"\s*\d", l) for l in lines)
    out = CALL + [CL] + (["NEW"] if numbered else []) + lines
    if numbered and not any(l.strip().upper() == "RUN" for l in lines):
        out.append("RUN")
    return out


def examples():
    for r in csv.DictReader(open(CSV, encoding="utf-8", newline="")):
        if r["layer"] != "COMX35_FM_V200_layer":
            continue
        k = keys(r["code"])
        if any(x != x.upper() for x in k):
            continue
        CASES.append({"id": "XP%d Example %s %s: %s" % (len(CASES) + 1, r["example_id"], r["entry"], r["title"]), "machines": ["box"], "block": "B31-fm-load",
                      "title": "F&M V2.00 example %s: %s" % (r["example_id"], r["entry"]), "description": "Example %s of %s on F&M BASIC V2.00 loaded with -s. Expected: %s [observation: screenshot; no printer]" % (r["example_id"], r["entry"], (r["expected_result"] or "none written")[:160]),
                      "raw_keys": k, "no_printer": True, "wait_s": 50, "screen_only": True, "covers": [], "base": "box", "shot_title": T, "comx_load": S})


def main():
    examples()
    old = json.load(open(PATH, encoding="utf-8"))
    keep = [c for c in old if not c["id"].startswith("XP")]
    print("%d cases" % len(CASES))
    if "--dry" in sys.argv:
        return 0
    open(PATH + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(keep + CASES, indent=1, ensure_ascii=False))
    os.replace(PATH + ".new", PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
