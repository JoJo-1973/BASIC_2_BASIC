"""Disassembly of Altair 8K BASIC 2.0 from its MITS paper tape image.

usage: python3 mklst20.py "8K BASIC Ver 2-0.tap" BASIC_8K_Ver_2-0.lst

Tape: leader of 7DH bytes, the checksum loader, then records 3CH, count (0 = 256), address (low, high),
data, checksum (sum of the address bytes and the data, modulo 256); the last record starts with 78H.
Every record checksum is verified. Working names (labels, RAM) are inferred, not from a MITS listing.
"""
import os
import re
import sys
from dis8080 import op

HERE = os.path.dirname(os.path.abspath(__file__))
HDR = os.path.join(HERE, "header20.txt")


def load_tape(path):
    d = open(path, "rb").read()
    i = d.index(b"\x3c", 0x100)          # first data record after the leader and the loader
    mem, nrec = {}, 0
    while True:
        t = d[i]
        if t == 0x3C:
            n = d[i + 1] or 256
            a = d[i + 2] | d[i + 3] << 8
            data = d[i + 4:i + 4 + n]
            assert (d[i + 2] + d[i + 3] + sum(data)) & 0xFF == d[i + 4 + n], "checksum at %X" % i
            for k, b in enumerate(data):
                mem[a + k] = b
            nrec += 1
            i += 5 + n
        elif t == 0x00:
            i += 1
        elif t == 0x78:
            break
        else:
            raise ValueError("unexpected byte %02X at %X" % (t, i))
    top = max(mem)
    assert len(mem) == top + 1, "gaps in the image"
    return bytes(mem[a] for a in range(top + 1)), nrec


m, NREC = load_tape(sys.argv[1])
OUT = sys.argv[2]
N = len(m)
w = lambda a: m[a] | m[a + 1] << 8

# ---------------------------------------------------------------- tables
KWT = 0x008E
KW = []
a = KWT
while m[a]:
    s = ""
    while True:
        c = m[a]; a += 1; s += chr(c & 0x7F)
        if c & 0x80:
            break
    KW.append(s)
KWEND = a                                      # the 00 that ends the table
NSTM, FUN0 = 27, 44                            # END..NEW are statements, SGN.. functions
FUNT, OPT, STMT = 0x0049, 0x0079, KWEND + 1
FUN = [w(FUNT + 2 * i) for i in range(len(KW) - FUN0)]
OPN = ["+", "-", "*", "/", "^", "AND", "OR"]
OPS = [w(OPT + 1 + 3 * i) for i in range(len(OPN))]
STM = [w(STMT + 2 * i) for i in range(NSTM)]


def nm(k):
    return k.replace("$", "S").rstrip("(")


names = {0x0000: "START", 0x0008: "RST1_SYNCHK", 0x0010: "RST2_CHRGET", 0x0018: "RST3_OUTCHR",
         0x0020: "RST4_CPHLDE", 0x0028: "RST5_PUSHM", 0x0030: "RST6_FPOP", 0x0038: "RST7",
         0x0040: "RST5_RETJMP", 0x178E: "COLDST", 0x1788: "COPYRT", 0x02CC: "SNERR", 0x02D7: "ERROR",
         0x02FF: "READY", 0x030B: "MAIN", 0x0596: "NEWSTT", 0x05B8: "DISPATCH", 0x027B: "FNDFOR",
         0x02A7: "GETSTK", 0x02B7: "MEMCHK", 0x0384: "FNDLIN", 0x0387: "FNDLN1", 0x03E3: "CRUNCH",
         0x048B: "INLIN", 0x04C1: "OUTCHR", 0x04E4: "INCHR", 0x05CF: "ISCTLC", 0x063C: "CHRGT1",
         0x065D: "ISLETC", 0x067E: "LINGET", 0x0986: "FRMEVL", 0x0A07: "EVAL", 0x0B24: "PTRGET",
         0x0DDA: "GETSPA", 0x0E03: "GARBAG", 0x0DC1: "STROUT", 0x07DD: "CRDO", 0x1095: "PUSHF",
         0x1086: "POPF", 0x12E0: "MOVMF", 0x12E9: "MOVE4", 0x1268: "SIGN", 0x02C1: "OMERR",
         0x141B: "INPRT", 0x1423: "LINPRT"}
for i, t in enumerate(FUN):
    names.setdefault(t, "FN_" + nm(KW[FUN0 + i]))
for i, t in enumerate(STM):
    names.setdefault(t, "ST_" + nm(KW[i]))
for i, t in enumerate(OPS):
    names.setdefault(t, ["FADD", "FSUB", "FMUL", "FDIV", "FPOWER", "AND", "OR"][i])
names[0x02CF] = "FCERR"                         # USR, removed functions, integer out of range
RAM = {0x01C7: "BUF", 0x020F: "CTLOFG", 0x0210: "TTYPOS", 0x0211: "DIMFLG", 0x0212: "VALTYP", 0x0213: "DORES",
       0x0214: "MEMSIZ", 0x0216: "TEMPPT", 0x0218: "TEMPST", 0x0224: "DSCTMP", 0x0228: "STRBOT", 0x022A: "FRETOP",
       0x022C: "TEMP2", 0x022E: "DATLIN", 0x0230: "SUBFLG", 0x0231: "FLGINP", 0x0232: "SAVTXT", 0x0234: "TEMP3",
       0x0236: "CURLIN", 0x0238: "OLDLIN", 0x023A: "OLDTXT", 0x023C: "STKTOP", 0x023E: "TXTTAB", 0x0240: "VARTAB",
       0x0242: "ARYTAB", 0x0244: "STREND", 0x0246: "DATPTR", 0x0248: "FAC", 0x024C: "FACEXT"}
names.update(RAM)
RAMW = {0x0214: "top of memory (MEMORY SIZE answer, or found by the memory test)",
        0x0216: "pointer to the next free temporary string descriptor",
        0x0228: "bottom of the string space (MEMSIZ - STRING SPACE answer)",
        0x022A: "top of the free string space: strings are allocated downward from MEMSIZ",
        0x022C: "text pointer saved by the expression evaluator",
        0x022E: "line number of the DATA statement being read (for SN in DATA)",
        0x0232: "text pointer of the current statement; LET leaves the variable address here (read by FOR)",
        0x0234: "text pointer saved by the expression evaluator",
        0x0236: "current line number, FFFFH in direct mode",
        0x0238: "line number where STOP/END/BREAK happened (for CONT)",
        0x023A: "text pointer for CONT (0 = cannot continue)",
        0x023C: "initial stack pointer (reloaded by CLEAR, RUN and errors)",
        0x023E: "start of program text", 0x0240: "start of simple variables (end of program)",
        0x0242: "start of arrays", 0x0244: "end of arrays (start of free memory)",
        0x0246: "DATA pointer"}
RAMB = {0x020F: (1, "output suppressed when not 0 (toggled by CTRL-O on input)"),
        0x0210: (1, "terminal column (POS); new line at 72"),
        0x0211: (1, "DIM flag"), 0x0212: (1, "type of the last expression: 0 numeric, 1 string"),
        0x0213: (1, "crunch flag (DATA)"), 0x0224: (4, "temporary descriptor: length, unused, address"),
        0x0230: (1, "64H while FOR or DEF FN parse a name (no arrays allowed)"),
        0x0231: (1, "INPUT / READ flag"),
        0x0248: (4, "floating-point accumulator: exponent (excess 80H), mantissa (3 bytes, two's complement)"),
        0x024C: (1, "FAC extension")}
for k in range(3):
    RAMB[0x0218 + 4 * k] = (4, "temporary string descriptor %d" % (k + 1))

# ---------------------------------------------------------------- trace
kind = [None] * N
refs = set(names)


def trace(seeds):
    work = list(seeds)
    while work:
        a = work.pop()
        while 0 <= a < N and kind[a] is None:
            o = m[a]
            f, l, k = op(o)
            kind[a] = "op"
            for j in range(1, l):
                kind[a + j] = "arg"
            nxt = a + l
            if k in ("jmp", "jcc", "call", "ccc"):
                t = w(a + 1)
                refs.add(t)
                work.append(t)
                if k == "call" and t == 0x02A7:              # GETSTK: inline byte count
                    kind[nxt] = "inlg"; nxt += 1
            if k == "rst":
                n = (o >> 3) & 7
                if n == 1:
                    kind[nxt] = "inl1"; nxt += 1
                elif n == 6:
                    kind[nxt] = "inl6"; kind[nxt + 1] = "arg"
                    t = w(nxt); refs.add(t); work.append(t); nxt += 2
            if k in ("jmp", "ret", "pchl"):
                break
            a = nxt


trace([0x0000, 0x0008, 0x0010, 0x0018, 0x0020, 0x0028, 0x0030, 0x0038] + FUN + OPS + STM)
EXTRA = {0x0AD2: "relational operators: reached through the word at 0AD0H (LXI H,0AD0H at 0ABEH)",
         0x0EB4: "code not reached by the static trace (kept as code)",
         0x0C4A: "code not reached by the static trace (kept as code)"}
trace(list(EXTRA))

SMC = {0x0040: "operand rewritten by RST 5 (return address)",
       0x1092: "operand rewritten by POPF (return address)", 0x10A3: "operand rewritten by PUSHF (return address)",
       0x0FF9: "port rewritten by OUT/WAIT/INP (STA 0FFAH)",
       0x1883: "makes the vector at 0309H point to STROUT", 0x188C: "RST 0 now jumps to READY (warm start)"}
ERRS = {0x02D5: "NF", 0x02CC: "SN", 0x06E5: "RG", 0x090E: "OD", 0x02CF: "FC", 0x113D: "OV", 0x02C1: "OM",
        0x06D7: "US", 0x0C90: "BS", 0x0C50: "DD", 0x119F: "/0", 0x0C2A: "ID", 0x02D2: "TM", 0x0DF8: "OS",
        0x0EF5: "LS", 0x0DAF: "ST", 0x0615: "CN", 0x0C04: "UF"}


def fpv(b):
    if b[0] == 0:
        return 0.0
    M = (b[1] << 16) | (b[2] << 8) | b[3]
    if M & 0x800000:
        M -= 1 << 24
    return M / 2 ** 23 * 2.0 ** (b[0] - 128)


FPREG = {0x1196: (1, ["10"]), 0x14F4: (3, ["0.5", "", "print range limit"]),
         0x159F: (8, ["LN(2)", "-0.5", "", "SQR(2)", "SQR(0.5)", "LOG series coeff.", "LOG series coeff.", "2/LN(2)"]),
         0x1602: (10, ["work value: exponent rewritten by EXP (STA 1602H)", "1/LN(2)"] + ["EXP polynomial coeff."] * 8),
         0x1693: (3, ["RND seed, rewritten at run time", "RND addend", "RND multiplier"]),
         0x16E9: (8, ["PI/2", "2*PI", "0.25"] + ["SIN polynomial coeff."] * 5),
         0x175A: (9, ["ATN polynomial coeff."] * 8 + ["1"])}
DATANOTE = {0x0004: "unused", 0x01A2: "error codes (two letters, the second with bit 7 set)",
            0x01C6: "comma placed before the input buffer", 0x025E: "messages",
            0x0838: "message", 0x08F3: "message", 0x177E: "end of the interpreter when SIN-COS-TAN-ATN are kept",
            0x1890: "cold-start messages (overwritten by the program)"}

lab = lambda t: names.get(t) or ("L%04X" % t)
out = []
P = out.append
P(open(HDR).read().replace("@NREC@", str(NREC)).replace("@TOP@", "%04X" % (N - 1)).replace("@LEN@", str(N)))


def line(a, b, txt, cmt=""):
    lb = (lab(a) + ":") if (a in refs or a in names) else ""
    s = "%04X %06o  %-24s %-14s%s" % (a, a, b.hex(" ").upper(), lb, txt)
    if cmt:
        s = "%-75s ; %s" % (s, cmt)
    P(s)


def dbrun(a, e):
    while a < e:
        n = min(8, e - a)
        for t in range(a + 1, a + n):
            if t in refs or t in RAMW or t in RAMB:
                n = t - a
                break
        b = m[a:a + n]
        asc = "".join(chr(x & 0x7F) if 32 <= (x & 0x7F) < 127 else "." for x in b)
        line(a, b, "DB    " + ",".join("%02XH" % x for x in b), "'" + asc + "'")
        a += n


STOPS = set(DATANOTE) | set(FPREG) | set(RAMW) | set(RAMB) | {0x0079, KWT, 0x0049, 0x0AD0}
a = 0
while a < N:
    if a in DATANOTE:
        P(";"); P("; ---- " + DATANOTE[a])
    if a in EXTRA:
        P("; ---- " + EXTRA[a])
    if a in FPREG:
        n, cm = FPREG[a]
        for i in range(n):
            b = m[a:a + 4]
            v = "%.8g" % fpv(b)
            line(a, b, "DB    " + ",".join("%02XH" % x for x in b), v + ("  " + cm[i] if cm[i] and cm[i] != v else ""))
            a += 4
        if a == 0x1500:
            for k in range(6):
                b = m[a:a + 3]
                line(a, b, "DB    " + ",".join("%02XH" % x for x in b), "%d" % int.from_bytes(b, "big"))
                a += 3
        continue
    if a == FUNT:
        P(";"); P("; ---- function dispatch table (SGN..MID$)")
        for i in range(len(FUN)):
            line(a, m[a:a + 2], "DW    %s" % lab(w(a)), KW[FUN0 + i]); a += 2
        P(";"); P("; ---- operator table: precedence byte, routine")
        for i in range(len(OPN)):
            line(a, m[a:a + 1], "DB    %02XH" % m[a], "'%s' precedence %02XH" % (OPN[i], m[a]))
            line(a + 1, m[a + 1:a + 3], "DW    %s" % lab(w(a + 1))); a += 3
        P(";"); P("; ---- reserved word table (last character with bit 7 set); token = 80H + index")
        for i, k in enumerate(KW):
            l = len(k)
            txt = "DB    '%s','%s'+80H" % (k[:-1], k[-1]) if l > 1 else "DB    '%s'+80H" % k
            line(a, m[a:a + l], txt, "token %02XH" % (0x80 + i)); a += l
        line(a, m[a:a + 1], "DB    00H", "end of table"); a += 1
        P(";"); P("; ---- statement dispatch table (END..NEW)")
        for i in range(NSTM):
            line(a, m[a:a + 2], "DW    %s" % lab(w(a)), KW[i]); a += 2
        continue
    if a == 0x0AD0:
        line(a, m[a:a + 2], "DW    %s" % lab(w(a)), "routine of the relational operators (read through HL at 0ABEH)"); a += 2
        continue
    if a in RAMW and kind[a] is None:
        line(a, m[a:a + 2], "DW    %04XH" % w(a), RAMW[a]); a += 2; continue
    if a in RAMB and kind[a] is None:
        n, c = RAMB[a]; line(a, m[a:a + n], "DB    " + ",".join("%02XH" % x for x in m[a:a + n]), c); a += n; continue
    k = kind[a]
    if k == "op":
        f, l, kk = op(m[a])
        b = m[a:a + l]
        t = f.format(w=lab(w(a + 1)) if l == 3 else "", b="%02XH" % b[1] if l == 2 else "", o="%02XH" % m[a])
        mn, _, arg = t.partition(" ")
        if l == 3 and kk is None and w(a + 1) not in names:
            arg = arg.replace(lab(w(a + 1)), "%04XH" % w(a + 1))
        cmt = SMC.get(a, "")
        if mn == "MVI" and arg.startswith("E,") and a in ERRS:
            cmt = "error " + ERRS[a]
        if mn == "RST" and not cmt:
            cmt = {"1": "syntax check", "2": "get next char", "3": "output char", "4": "compare HL,DE",
                   "5": "push (HL)", "6": "FP op, inline routine"}.get(arg, "")
        line(a, b, "%-6s%s" % (mn, arg), cmt); a += l
    elif k == "inl1":
        c = m[a]
        d = ("token '%s'" % KW[c - 0x80]) if 0x80 <= c < 0x80 + len(KW) else "'%s'" % chr(c)
        line(a, m[a:a + 1], "DB    %02XH" % c, "inline: expected " + d); a += 1
    elif k == "inlg":
        line(a, m[a:a + 1], "DB    %02XH" % m[a], "inline: bytes of stack needed (GETSTK)"); a += 1
    elif k == "inl6":
        line(a, m[a:a + 2], "DW    %s" % lab(w(a)), "inline: routine for RST 6"); a += 2
    else:
        e = a + 1
        while e < N and kind[e] is None and e not in STOPS:
            e += 1
        dbrun(a, e)
        a = e
P(";"); P("           END   START")
L = out
for i, s in enumerate(L):                       # hex constants starting with a letter get a leading 0
    if re.match(r"^[0-9A-F]{4} ", s):
        code, sep, c = s.partition(" ; ")
        head, body = code[:38], code[38:]
        body = re.sub(r"(?<![0-9A-Za-z_])([A-F][0-9A-F]{1,3}H)\b", r"0\1", body)
        L[i] = head + body + sep + c
open(OUT, "w").write("\n".join(L) + "\n")
print(len(L), "lines;", sum(1 for x in kind if x), "bytes as code")
