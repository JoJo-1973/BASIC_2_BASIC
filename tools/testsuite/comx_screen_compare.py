"""Compares the 40-column screen dump of Emma (results/Cnnn.png, 240x216: 40 x 24 cells of 6 x 9 pixels) with the screen of the INTERNAL emulator
(tools/emulators/harness/comx_api.py, owner Emulatori) for the key-file cases of tests/comx35/paste/box/<block>. Only reads; writes under tests/comx35/emulator_test/.
INFERRED (internal emulator); Emma is the reference. The glyph table is learnt from the emulator itself (a cell bitmap gets the character that the emulator has at the
same place, by vote), so a glyph that never appears in a learnt case is shown as `?`.

  python tools/testsuite/comx_screen_compare.py run <block> [--max 30] [--only C1,C2]   emulator screens (page memory, 960 bytes; `visible` = cells of the background colour as spaces) -> SCREEN_<block>.jsonl (resumes; --only runs those cases again)
  python tools/testsuite/comx_screen_compare.py learn <block> [<block>...]  builds the glyph table GLYPHS_40COL.json from the cases that have both
  python tools/testsuite/comx_screen_compare.py report <block> [--all]      Emma screen decoded and compared with the emulator; prints the cases that differ
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "emulators"))
PASTE = os.path.join(ROOT, "tests", "comx35", "paste", "box")
OUT = os.path.join(ROOT, "tests", "comx35", "emulator_test")
GL = os.path.join(OUT, "GLYPHS_40COL.json")


def names_of(block):
    t = open(os.path.join(PASTE, block, "RUN_ALL.ps1"), encoding="ascii", errors="ignore").read()
    return re.findall(r"C\d+", re.search(r"\$names = @\(([^)]*)\)", t).group(1))


def config_of(block, n):
    x = open(os.path.join(PASTE, block, "b2b_%s.xml" % n), encoding="utf-8", errors="ignore").read()
    comix = "comix*.bin" in x
    fdc = len(re.findall(r"disk|fdc", x, re.I)) > 0
    hexm = "hexmodem" in x
    if comix and hexm and not fdc:
        return "hsdc_pal"
    if comix and fdc:
        return "box_v104"
    if not comix and fdc:
        return "box"
    return "bare_pal"


def png_cells(path):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    w, h = im.size
    if (w, h) == (244, 220):   # bare machines: the same 240 x 216 picture with a border of 2 pixels
        im = im.crop((2, 2, 242, 218))
        w, h = im.size
    if (w, h) != (240, 216):
        return None
    px = im.load()
    rows = []
    for r in range(24):
        row = []
        for c in range(40):
            bits = []
            for y in range(9):
                v = 0
                for x in range(6):
                    p = px[c * 6 + x, r * 9 + y]
                    v = (v << 1) | (1 if (p[0] + p[1] + p[2]) > 60 else 0)
                bits.append(v)
            row.append(bytes(bits).hex())
        rows.append(row)
    return rows


def run(block, mx, only=None):
    from harness import comx_api as A
    out = os.path.join(OUT, "SCREEN_%s.jsonl" % block)
    done = set()
    if os.path.exists(out):
        recs = [json.loads(l) for l in open(out) if l.strip()]
        if only:   # run these cases again: drop their old records
            recs = [r for r in recs if r["case"] not in only]
            open(out, "w").write("".join(json.dumps(r) + "\n" for r in recs))
        done = {r["case"] for r in recs}
    n_run = 0
    for n in names_of(block):
        if only and n not in only:
            continue
        if n in done or not os.path.exists(os.path.join(PASTE, block, "results", n + ".png")):
            continue
        if n_run >= mx:
            break
        cfg = config_of(block, n)
        from PIL import Image
        wide = Image.open(os.path.join(PASTE, block, "results", n + ".png")).width > 300   # 40-column Emma image: about 240 pixels wide (80 columns: about twice); board=True is the 80-column card (emulatori 2026-12-27-1600)
        m = A.boot(board=(cfg == "box" and wide), config=cfg)
        r = A.run_keyfile(m, os.path.join(PASTE, block, n + ".key.txt"), max_frames=600)
        vis = A.screen40_visible(m)[0]   # a cell that has the colour of the background is a space (Emma does not show it)
        vis = ["".join(" " if (m.pmem[i * 40 + k] & 0x7F) == 0 else ch for k, ch in enumerate(row)) for i, row in enumerate(vis)]
        rec = {"case": n, "block": block, "config": cfg, "stop": r.get("stop"), "pmem": bytes(m.pmem[:960]).hex(), "visible": vis}
        open(out, "a").write(json.dumps(rec) + "\n")
        n_run += 1
        print(n, cfg, rec["stop"], flush=True)


def emu_rows(rec):
    raw = bytes.fromhex(rec["pmem"])
    return [raw[i * 40:(i + 1) * 40] for i in range(24)]


def best_rotation(cells, rows):
    best = (-1, 0)
    for rot in range(24):
        s = 0
        for r in range(24):
            e = rows[(r + rot) % 24]
            for c in range(40):
                lit = any(int(cells[r][c][i:i + 2], 16) for i in range(0, 18, 2))
                s += (lit == ((e[c] & 0x7F) not in (0, 32)))
        if s > best[0]:
            best = (s, rot)
    return best


def learn(blocks):
    votes = defaultdict(Counter)
    for b in blocks:
        p = os.path.join(OUT, "SCREEN_%s.jsonl" % b)
        for l in open(p):
            rec = json.loads(l)
            cells = png_cells(os.path.join(PASTE, b, "results", rec["case"] + ".png"))
            if cells is None:
                continue
            rows = emu_rows(rec)
            sc, rot = best_rotation(cells, rows)
            if sc < 24 * 40 - 12:
                continue
            for r in range(24):
                for c in range(40):
                    code = rows[(r + rot) % 24][c] & 0x7F
                    votes[cells[r][c]][code] += 1
    table = {}
    for k, cnt in votes.items():
        code, n = cnt.most_common(1)[0]
        table[k] = {"code": code, "n": n, "all": dict(cnt)}
    json.dump(table, open(GL, "w"), indent=0)
    print("glyphs", len(table), "ambiguous", sum(1 for v in table.values() if len(v["all"]) > 1))


def decode(cells, table):
    rows = []
    for r in range(24):
        s = ""
        for c in range(40):
            g = cells[r][c]
            if not any(int(g[i:i + 2], 16) for i in range(0, 18, 2)):
                s += " "
            elif g in table:
                code = table[g]["code"]
                s += chr(code) if 32 <= code < 127 else "."
            else:
                s += "?"
        rows.append(s.rstrip())
    return rows


def emu_text(rec):
    if rec.get("visible"):
        return [r.rstrip() for r in rec["visible"]]
    rows = []
    for e in emu_rows(rec):
        rows.append("".join(chr(c & 0x7F) if 32 <= (c & 0x7F) < 127 else ("." if (c & 0x7F) else " ") for c in e).rstrip())   # code 0 is a blank cell
    return rows


def same_row(a, b):
    """Equal rows; an unknown glyph of Emma (`?`) matches any character; the trailing cursor cell is ignored."""
    a = a.rstrip()
    b = b.rstrip()
    if a == b:
        return True
    if len(a) != len(b) and not (len(a) == len(b) + 1 or len(b) == len(a) + 1):
        return False
    n = min(len(a), len(b))
    return all(x == y or x == "?" for x, y in zip(a[:n], b[:n])) and abs(len(a) - len(b)) <= 1 and (a[-1:] in ".?" or b[-1:] in ".?" or len(a) == len(b))


def suffix_match(ea, em):
    """Number of rows that agree counting from the last non-blank row backwards (blank rows left out on both sides)."""
    a = [x for x in ea if x.strip()]
    b = [x for x in em if x.strip()]
    n = 0
    while n < min(len(a), len(b)) and same_row(a[-1 - n], b[-1 - n]):
        n += 1
    return n, a, b


def report(block, show_all):
    table = json.load(open(GL))
    p = os.path.join(OUT, "SCREEN_%s.jsonl" % block)
    same = diff = 0
    for l in open(p):
        rec = json.loads(l)
        cells = png_cells(os.path.join(PASTE, block, "results", rec["case"] + ".png"))
        if cells is None:
            continue
        ea = decode(cells, table)
        em = emu_text(rec)
        best = None
        for rot in range(24):
            n, a, b = suffix_match(ea, [em[(r + rot) % 24] for r in range(24)])
            if best is None or n > best[0]:
                best = (n, a, b)
        n, a, b = best
        # The emulator starts a case with one more `:` prompt row than Emma (the first CR of the key file; Emma takes it for "press a key at the banner"):
        # a mismatch inside the first three rows of Emma is only that, not a difference of the BASIC output.
        ok = n >= len(a) - 3
        if ok:
            same += 1
        else:
            diff += 1
        if (not ok) or show_all:
            print("==", rec["case"], rec["config"], rec["stop"], "SAME" if ok else "DIFF (rows agreeing from the end: %d of %d)" % (n, len(a)))
            if not ok:
                k = n
                print("  Emma: %s" % (a[-1 - k] if k < len(a) else ""))
                print("  emu : %s" % (b[-1 - k] if k < len(b) else ""))
    print(block, "same", same, "diff", diff)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "run":
        mx = int(a[a.index("--max") + 1]) if "--max" in a else 30
        only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
        run(a[1], mx, only)
    elif a[0] == "learn":
        learn(a[1:])
    elif a[0] == "report":
        report(a[1], "--all" in a)
