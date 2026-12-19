"""Writes tests/comx35/covers_extra.json: the items of the database that the cases already run cover although the case does not list them in `covers`
(the database got the error rows of the words of B16-B18 and of B14 after these cases were written). Maps the key to the probe line (exact line of the case) or
to a case id prefix; gen_from_db.py and gen_comx35_v104_coverage_cases.py read the file (errors `error:0:` are `error:4:` for V1.04 by the clones).

  python tools/testsuite/make_covers_extra.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = json.load(open(os.path.join(ROOT, "tests", "comx35", "tests.json"), encoding="utf-8"))
OPS = ["<", "<=", "<>", "=", ">", ">="]
LINE = {}   # key -> exact probe line
for o in OPS:
    LINE["error:0:%s:E30" % o] = "PRINT 1%s2" % o
    LINE["error:0:%s:E09" % o] = 'IF "A"%s1 THEN PRINT "Y"' % o
LINE.update({
    "error:0:ABS:E05": "PRINT ABS", "error:0:ABS:E09": 'PRINT ABS("A")', "error:0:AND:E09": "PRINT AND 1", "error:0:AND:E30": 'PRINT "A" AND 1',
    "error:0:DEFUS:E09": 'DEFUS "A"', "error:0:FNUM:E05": "PRINT FNUM", "error:0:FNUM:E09": 'PRINT FNUM("A")', "error:0:FNUM:E15": "PRINT FNUM(1E38)",
    "error:0:INT:E05": "PRINT INT", "error:0:INT:E09": 'PRINT INT("A")', "error:0:KEY:E30": "PRINT KEY(1)", "error:0:MEM:E30": "PRINT MEM(1)",
    "error:0:NOT:E05": "PRINT NOT 0", "error:0:NOT:E09": 'PRINT NOT("A")', "error:0:NOT:E15": "PRINT NOT(1E38)", "error:0:PEEK:E05": "PRINT PEEK",
    "error:0:PEEK:E09": 'PRINT PEEK("A")', "error:0:PI:E30": "PRINT PI(1)", "error:0:RND:E08": "PRINT RND(0)", "error:0:RND:E09": 'PRINT RND("A")',
    "error:0:RND:E15": "PRINT RND(1E38)", "error:0:SGN:E05": "PRINT SGN", "error:0:SGN:E09": 'PRINT SGN("A")', "error:0:TRACE:E09": 'TRACE "A"',
    "no_errors:EDIT:marked": "EDIT 10", "no_errors:END:marked": "20 END 5", "no_errors:RETURN:marked": "RETURN",
    "error:0:DIM:E05": "DIM AB(2)", "error:0:LET:E09": 'LET A=""', "error:0:LET:E54": "A$=5"})
PREFIX = {"error:0:CALL:E05": "XC19 ", "error:0:USR:E05": "XC21 ", "error:0:USR:E09": "XC22 ", "error:0:TOUT:E42": "XC24 ", "error:0:PSAVE:E42": "XC37 ",
          "error:0:DSAVE:E42": "XC39 ", "error:0:POUT:E21": "XC8 ", "error:0:DLOAD:E58": "XC40 "}
out = {}
miss = []
for k in list(LINE) + list(PREFIX):
    hit = None
    for c in T:
        if k in PREFIX and c["id"].startswith(PREFIX[k]):
            hit = c; break
        if k in LINE and not c["id"].startswith(("XR", "XD")) and LINE[k] in (c.get("raw_keys") or c.get("lines") or []):
            hit = c; break
    if hit:
        out.setdefault(hit["id"], []).append(k)
    else:
        miss.append(k)
open(os.path.join(ROOT, "tests", "comx35", "covers_extra.json") + ".new", "w", encoding="utf-8", newline="\n").write(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
os.replace(os.path.join(ROOT, "tests", "comx35", "covers_extra.json") + ".new", os.path.join(ROOT, "tests", "comx35", "covers_extra.json"))
print("%d cases, %d keys; no case for: %s" % (len(out), sum(map(len, out.values())), miss))
