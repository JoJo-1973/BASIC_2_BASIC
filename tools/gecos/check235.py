#!/usr/bin/env python3
"""Assemble the Dartmouth compiler listing (BA-1..BA-3, "telebasic rev. 1, 8 Feb 65") with a small
GE-235 assembler and compare the words with the object file BASICCOMPILER.TRU.

Output: symbol table (--sym FILE), list of differences, summary.
Number conventions found in the listing: loc/org/eqo operands and `oct` are octal, everything else decimal
(bss 400, dec 17, org n+42 ...).  `ddc`/`fdc` (decimal-to-binary constants) are NOT assembled: counted as unchecked.
"""
import re, sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dis235 import load_tru, CHARS, MEMOPS, EXACT, SHIFTS, ITAB
from ge235_table import BAR, ITAB_NEG

INV = {v: k for k, v in CHARS.items()}
KDDC = 2       # words of a `ddc` constant (double-length decimal), checked by the alignment
ALIGN = True   # ddc/fdc (and scaled dec) start at an even address
KFDC = 2      # words of a `fdc` constant (floating decimal)
FLOATW = 2    # words taken by a `dec` constant with a binary scale (assumption, checked by the alignment)
MNEM = {}                      # mnemonic -> ('mem', op) | ('exact', code) | ('shift', base)
for op, (m, kind, d, others) in MEMOPS.items(): MNEM.setdefault(m, ('mem', op))
for code, (m, o, d, al) in EXACT.items():
    if o in ('', 'A') or m == 'SET':
        key = m if m != 'SET' else 'SET ' + o
        MNEM.setdefault(key, ('exact', code))
for base, (m, d) in SHIFTS.items(): MNEM.setdefault(m, ('shift', base))
for i, name in ITAB_NEG.items(): MNEM.setdefault(name, ('exact', 0o2516000 | i))
for c, (m, *_r) in ITAB.items(): MNEM.setdefault(m, ('exact', 0o2514000 | c))
for c, (t, f) in BAR.items():
    MNEM['BAR ' + t] = ('exact', 0o2514700 | c)
    MNEM['BAR ' + f] = ('exact', 0o2516700 | c)
MNEM['SXG'] = ('sxg', 0)

class Asm:
    def __init__(s):
        s.sym = {}; s.words = {}; s.loc = 0; s.errors = []; s.unchecked = set(); s.lines = {}
    # ---- expressions
    def num(s, t, octal=False):
        if re.fullmatch(r'-?\d+', t): return int(t, 8 if octal else 10)
        return None
    def expr(s, e, octal=False, final=False):
        e = e.strip()
        if not e: return 0
        tot, sign = 0, 1
        for tok in re.findall(r'[+-]|[^+-]+', e):
            if tok == '+': sign = 1; continue
            if tok == '-': sign = -1; continue
            t = tok.strip()
            if t == '*': v = s.loc
            elif s.num(t, octal) is not None: v = s.num(t, octal)
            elif t.lower() in s.sym: v = s.sym[t.lower()]
            elif final: raise KeyError(t)
            else: v = 0
            tot += sign * v; sign = 1
        return tot
    # ---- passes
    def run(s, lines):
        for final in (False, True):
            s.loc = 0; s.words = {}; s.errors = []; s.unchecked = set(); s.lines = {}
            for n, raw in lines:
                try: s.one(n, raw, final)
                except Exception as ex: s.errors.append((n, raw, repr(ex)))
    def one(s, n, raw, final):
        ln = raw.rstrip('\r\n')
        ln = re.sub(r'\s*!.*$', '', ln) if not ln.lstrip().startswith('!') else ''
        if not ln.strip(): return
        m = re.match(r'^([^\s:]+):\s*(.*)$', ln)
        label = None
        if m: label, ln = m.group(1).lower(), m.group(2)
        parts = ln.strip().split(None, 1)
        op = parts[0].lower() if parts else ''
        arg = parts[1].strip() if len(parts) > 1 else ''
        raw_arg = ln.strip()[len(parts[0]):] if parts else ''
        if op in ('rem', 'ejt', 'nam', 'end', 'spc', 'pag'):
            if label: s.sym[label] = s.loc
            return
        if op == 'eqo' or op == 'equ':
            if label: s.sym[label] = s.expr(arg, octal=(op == 'eqo'), final=final); return
        if label: s.sym[label] = s.loc
        if op in ('loc', 'org'):
            s.loc = s.expr(arg, octal=True if re.fullmatch(r'-?\d+', arg) else False, final=final); return
        if op == 'bss': s.loc += s.expr(arg, final=final); return
        mz = re.fullmatch(r'z([0-7][0-7])', op)
        if mz:                                    # Zxx Y : word with octal operation code xx
            ix = 0; a = arg
            mi = re.match(r'^(.*),\s*(\d)\s*$', a)
            if mi: a, ix = mi.group(1), int(mi.group(2))
            s.put(n, (int(mz.group(1), 8) << 15) | (ix << 13) | (s.expr(a, final=final) & 0o17777)); return
        if op == 'dec' and re.search(r'[.]|\de|\db', arg) and not re.fullmatch(r'-?\d+', arg):
            if ALIGN and FLOATW == 2 and s.loc & 1: s.loc += 1
            for i in range(FLOATW): s.unchecked.add(s.loc + i)       # decimal constant with binary scale: not assembled
            s.loc += FLOATW; return
        if op == 'dec' or op == 'oct':
            v =s.expr(arg, octal=(op == 'oct'), final=final) & 0xFFFFF
            s.put(n, v); return
        if op == 'alf':
            t = raw_arg[1:4] if raw_arg.startswith(' ') else raw_arg[:3]
            t = (t + '   ')[:3].upper()
            v = 0
            for ch in t: v = (v << 6) | INV.get(ch if ch != ' ' else '_', 48)
            s.put(n, v); return
        if op in ('ddc', 'fdc'):
            if ALIGN and s.loc & 1: s.loc += 1       # double-length operands sit at even addresses
            k = KDDC if op == 'ddc' else KFDC
            for i in range(k): s.unchecked.add(s.loc + i)
            s.loc += k; return
        # instruction
        ix = 0
        a = arg
        mi = re.match(r'^(.*),\s*(\d)\s*$', a)
        if mi: a, ix = mi.group(1), int(mi.group(2))
        M = op.upper()
        if M in ('SET', 'BAR'):
            key = M + ' ' + a.strip().upper()
            if key not in MNEM: raise KeyError('mnemonic ' + key)
            s.put(n, MNEM[key][1]); return
        if M not in MNEM: raise KeyError('mnemonic ' + M)
        kind, val = MNEM[M]
        if kind == 'mem':
            y = s.expr(a, final=final)
            s.put(n, (val << 15) | (ix << 13) | (y & 0o17777), y); return
        if kind == 'exact':
            s.put(n, val | (ix << 13) if ix and a == '' else val)
            if a.strip() and (0o2514000 <= (val & ~0o2000) <= 0o2514007):      # bze X = BZE + BRU X (two words)
                s.put(n, (0o26 << 15) | (ix << 13) | (s.expr(a, final=final) & 0o17777))
            return
        if kind == 'shift':
            k = s.expr(a, final=final) & 0o37
            s.put(n, val | k | (ix << 13)); return
        if kind == 'sxg':
            g = s.expr(a, final=final)
            s.put(n, 0o2506013 | ((g & 0o37) << 4)); return
    def put(s, n, v, y=None):
        s.words[s.loc] = v; s.lines[s.loc] = n; s.loc += 1

def key(w):
    """alignment key: op + index for memory-reference words, the whole word (index cleared) for the general group"""
    op = w >> 15
    if op == 0o25: return ('G', w & ~(3 << 13))
    return (op, (w >> 13) & 3)

def align(A, mem):
    """map listing address -> object address using the longest matching runs of instruction keys"""
    import difflib
    la = [a for a in sorted(A.words) if a not in A.unchecked]
    oa = [a for a in sorted(mem)]
    sm = difflib.SequenceMatcher(None, [key(A.words[a]) for a in la], [key(mem[a]) for a in oa], autojunk=False)
    mp = {}
    for i, j, n in sm.get_matching_blocks():
        for k in range(n): mp[la[i + k]] = oa[j + k]
    return mp

def show(A, mem, mp, text, label, n):
    from dis235 import decode
    lab = label.lower()
    a0 = A.sym[lab]
    print('%s: listing %o -> object %s' % (lab, a0, ('%o' % mp[a0]) if a0 in mp else '(not aligned)'))
    cnt = 0
    for ad in sorted(x for x in A.words if x >= a0 and x not in A.unchecked):
        if cnt >= n: break
        cnt += 1
        w = A.words[ad]; src = text.get(A.lines.get(ad), '').strip()
        if ad in mp:
            o = mp[ad]; m = decode(mem[o])
            flag = '=' if mem[o] == w else ('~' if key(mem[o]) == key(w) else '!')
            print('%s %06o>%06o  %-32s | %07o %-5s %s' % (flag, ad, o, src[:32], mem[o], m[0], m[1]))
        else:
            print('? %06o>------  %-32s | not aligned' % (ad, src[:32]))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show', metavar='LABEL', help='print the routine at this listing label next to the object')
    ap.add_argument('--n', type=int, default=40)
    ap.add_argument('--objsym', help='write label -> object address (aligned) here')
    ap.add_argument('dir', help='folder with BA-1.txt BA-2.txt BA-3.txt and BASICCOMPILER.TRU')
    ap.add_argument('--sym', help='write the symbol table here')
    ap.add_argument('--diff', type=int, default=40, help='differences to list')
    a = ap.parse_args()
    lines = []
    for f in ('BA-1.txt', 'BA-2.txt', 'BA-3.txt'):
        for i, l in enumerate(open(os.path.join(a.dir, f), encoding='latin-1'), 1):
            lines.append(('%s:%d' % (f[:4], i), l))
    A = Asm(); A.run(lines)
    mem, _ = load_tru(os.path.join(a.dir, 'BASICCOMPILER.TRU'))
    same = diff = 0; dl = []
    for ad, w in sorted(A.words.items()):
        if ad in A.unchecked: continue
        if ad in mem:
            if mem[ad] == w: same += 1
            else: diff += 1; dl.append((ad, w, mem[ad]))
    only_obj = [x for x in mem if x not in A.words and x not in A.unchecked]
    only_lst = [x for x in A.words if x not in mem]
    print('assembled words %d, in object %d, equal %d, different %d, unchecked (ddc/fdc) %d' %
          (len(A.words), len(mem), same, diff, len(A.unchecked)))
    print('object words not produced by the listing: %d; listing words not in the object: %d' % (len(only_obj), len(only_lst)))
    print('assembler errors: %d' % len(A.errors))
    for e in A.errors[:15]: print('  ', e)
    for ad, w, o in dl[:a.diff]:
        print('  %06o  listing %07o  object %07o   (%s)' % (ad, w, o, A.lines.get(ad)))
    if a.show or a.objsym:
        mp = align(A, mem)
        text = {k: l for k, l in lines}
        if a.objsym:
            with open(a.objsym, 'w') as f:
                for k, v in sorted(A.sym.items(), key=lambda kv: (kv[1], kv[0])):
                    f.write('%-14s listing %o object %s\n' % (k, v, ('%o' % mp[v]) if v in mp else '-'))
        if a.show: show(A, mem, mp, text, a.show, a.n)
    if a.sym:
        with open(a.sym, 'w') as f:
            for k, v in sorted(A.sym.items(), key=lambda kv: (kv[1], kv[0])): f.write('%-14s %o\n' % (k, v))

if __name__ == '__main__': main()
