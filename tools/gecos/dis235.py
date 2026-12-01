#!/usr/bin/env python3
"""GE-235 (GE-225 family) disassembler for the BASIC 2 BASIC project.

Input : a DTSS-Win object file (*.TRU): one word per line, "octal address|octal word||"
        (e.g. data/sources/dartmouth/BASICCOMPILER.TRU).  Text after the second '|' is kept as a comment.
Output: listing  ADDR  WORD  |ccc|  MNEMONIC OPERAND  ; comment

Word format (manual 235 CPU Reference, chapter V, pp. V-8..V-10; bit S = msb = 0):
  op = bits S-4 (5 bits), X = bits 5-6 (index tag), Y = bits 7-19 (13 bits).
  op 25 (octal) is the "general" group; bits 7-8 select its variant:
     00 input/output, 01 data transfer, 10 shift, 11 test-and-branch.
Instruction table: ge235_table.py (hand-corrected from appendix G of the manual).

Limits (stated, not guessed):
  * the word cannot say whether it is code or data: use --data A-B for known data blocks
    (the listing shows both readings of every word; "|ccc|" is the 3 x 6-bit text reading,
    low 18 bits, characters of table s2 / card_code);
  * peripheral instructions share codes with core ones (MAG, DOC, DSU, PRINT, DN15 ...):
    the core processor meaning is printed, the other mnemonics go in the comment;
  * Y has 13 bits (0..0o17777) but the file has addresses up to 0o30104: the target of
    BRU/SPB is shown as Y plus, when the word lies above 0o17777, the same-bank reading;
    this "bank" reading is an assumption (manual excerpt read so far does not describe it).
"""
import argparse, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ge235_table import ROWS, BCS, BAR, ITAB_NEG

# 6-bit character codes of the GE-235 compiler (table s2 = database table card_code,
# evidence MANUAL, appendix E-1); 48 = blank is read from the message texts of the compiler.
CHARS = {0:'0',1:'1',2:'2',3:'3',4:'4',5:'5',6:'6',7:'7',8:'8',9:'9',10:'~',11:':',12:'(',13:';',
         14:'=',15:'\\',16:'+',17:'A',18:'B',19:'C',20:'D',21:'E',22:'F',23:'G',24:'H',25:'I',
         27:'.',28:"'",29:'?',30:'<',32:'-',33:'J',34:'K',35:'L',36:'M',37:'N',38:'O',39:'P',
         40:'Q',41:'R',43:'$',44:'*',46:'>',47:'^',48:'_',49:'/',50:'S',51:'T',52:'U',53:'V',
         54:'W',55:'X',56:'Y',57:'Z',59:',',60:')',61:'[',62:']'}
UNKNOWN = '·'

def text3(w):
    return ''.join(CHARS.get((w >> s) & 63, UNKNOWN) for s in (12, 6, 0))

def text_like(w):
    if w >> 18: return False
    cs = [(w >> s) & 63 for s in (12, 6, 0)]
    if any(c not in CHARS for c in cs): return False
    return sum(1 for c in cs if 17 <= c <= 41 or 50 <= c <= 57 or c == 48) >= 2

# ---------------------------------------------------------------- tables derived from ROWS
def _is_num(code): return re.fullmatch(r'[0-7]{7}', code) is not None

def _pick(rows):
    """core meaning: first non-optional row, else first row; others are aliases"""
    primary = [r for r in rows if not r[5]] or rows
    return primary[0], [r[1] for r in rows if r is not primary[0]]

MEMOPS = {}      # op (5 bits) -> (mnem, operand kind, description, aliases)
EXACT = {}       # full 20-bit word (X cleared) -> (mnem, operand, description, aliases)
SHIFTS = {}      # word with K and X cleared -> (mnem, description)
_by = {}
for r in ROWS:
    if _is_num(r[0]): _by.setdefault(int(r[0], 8), []).append(r)
CORE_OPS = {0o00, 0o01, 0o02, 0o03, 0o04, 0o05, 0o06, 0o07, 0o10, 0o11, 0o12, 0o13, 0o14, 0o15, 0o16, 0o17,
            0o20, 0o21, 0o22, 0o23, 0o24, 0o26, 0o27, 0o30, 0o31, 0o32, 0o33, 0o35, 0o36}
for code, rows in _by.items():
    op = code >> 15
    if code & 0o77777 == 0 and op in CORE_OPS and op not in (0o31, 0o32, 0o35, 0o36) or \
       (code & 0o77777 == 0 and op in (0o31, 0o32, 0o35, 0o36)):
        core = [r for r in rows if r[4] in ('TRANS', 'ARITH', 'ADMOD', 'ITAB', 'OPTNL', 'AAU')]
        if core:
            r, al = _pick(core)
            others = [x[1] for x in rows if x[1] != r[1]]
            MEMOPS[op] = (r[1], r[2], r[8], others)
            continue
    if op == 0o25 or op in (0o31, 0o32, 0o35, 0o36):
        if op == 0o25 and 0o2510000 <= code < 0o2514000:
            SHIFTS[code] = (rows[0][1], rows[0][8]); continue
        core = [r for r in rows if r[4] not in ('MAG', 'DOC', 'DSU', 'PRINT', 'DN15')] or rows
        r, _ = _pick(core)
        EXACT[code] = (r[1], r[2], r[8], sorted({x[1] for x in rows if x[1] != r[1]}))

# 2514000..7 and 2516000..7
ITAB = {c & 7: v for c, v in EXACT.items() if 0o2514000 <= c <= 0o2514007}
CARD = {0o00: 'RCD', 0o01: 'RCB', 0o02: 'WCD', 0o03: 'WCB', 0o10: 'RCF', 0o12: 'RCM', 0o17: 'WCF'}

def fmt_y(y, x):
    return '%o' % y + (',%d' % x if x else '')

def decode(w):
    """-> (mnemonic, operand, comment, kind, y) ; kind in 'branch','mem','other','bad'"""
    op = w >> 15
    x = (w >> 13) & 3
    y = w & 0o17777
    if op == 0o25:
        wx = w & ~(3 << 13)
        sub = (w >> 11) & 3
        if wx in EXACT and sub in (0, 1):
            m, o, d, al = EXACT[wx]
            return m, '', d + (' (also ' + '/'.join(al) + ')' if al else '') + (' [X=%d]' % x if x else ''), 'other', None
        if sub == 1:
            if (w & 0o7777007) == 0o2506003:                      # 2506YY3
                # group number = bits LSB8..4 ; LSB3 is 1 in every word of the compiler (sxg 0 = 2506013, sxg 2 = 2506053,
                # checked on BA-3 "sxg 2"/"sxg 0" against BASICCOMPILER.TRU)
                return 'SXG', '%o' % ((w >> 4) & 0o37), 'Select Index Register Group' + ('' if (w >> 3) & 1 else ' [bit LSB3 = 0]'), 'other', None
            return 'DT?', '%07o' % w, 'data-transfer variant not in the table', 'bad', None
        if sub == 0:
            spec, ctl = w & 0o77, (w >> 6) & 0o37
            if spec == 0o20 and (w >> 9) & 7 == 0:
                return 'SEL', '%o' % ctl, 'Select Priority Control Address', 'other', None
            if spec in CARD and (w >> 11) & 1 == 0 and (w >> 12) & 7 == 0:
                return CARD[spec], '%o' % ctl, 'card reader/punch', 'other', None
            return 'IO', 'ctl=%o,spec=%02o' % (ctl, spec), 'input/output variant (peripheral)', 'other', None
        if sub == 2:
            base = (w & ~(3 << 13)) & ~0o37
            k = w & 0o37
            if base in SHIFTS:
                m, d = SHIFTS[base]
                return m, '%d' % k + (',%d' % x if x else ''), d, 'other', None
            return 'SH?', '%07o' % w, 'shift variant not in the table', 'bad', None
        # sub == 3 : test and branch
        neg = (w >> 10) & 1
        if (w & 0o1770) == 0:
            i = w & 7
            if neg: return ITAB_NEG[i], '', 'branch (skip) on condition false', 'other', None
            return ITAB[i][0], '', ITAB[i][2], 'other', None
        if (w >> 9) & 1 == 0:
            p, nn = (w >> 6) & 7, w & 0o77
            if p == 7 and nn in BAR:
                return BAR[nn][1 if neg else 0], '', 'Branch on AAU ' + ('false' if neg else 'true'), 'other', None
            if nn in BCS:
                devs = BCS[nn]
                al = '/'.join('%s(%s)' % (v[1 if neg else 0], d) for d, v in devs.items())
                return 'BCS' + ('N' if neg else ''), 'P=%o,%02o' % (p, nn), 'controller condition: ' + al, 'other', None
        return 'TB?', '%07o' % w, 'test-and-branch variant not in the table', 'bad', None
    if op in MEMOPS:
        m, kind, d, others = MEMOPS[op]
        if op in (0o31, 0o32, 0o35, 0o36):
            wx = w & ~(3 << 13)
            if wx in EXACT:                                       # AAU control words (3100001 ...)
                mm, oo, dd, al = EXACT[wx]
                return mm, oo, dd + ' (or %s %o)' % (m, y), 'other', None
        branch = m == 'SPB' or (m == 'BRU' and x == 0)
        com = d + (' (also ' + '/'.join(others) + ')' if others else '')
        if m == 'BRU' and x:
            com += ' [indexed: Y + index word X%d, e.g. return from a subroutine entered by SPB]' % x
        return m, fmt_y(y, x), com, 'branch' if branch else 'mem', y
    if op == 0o34: return '???', '%07o' % w, 'op 34 is not in the table', 'bad', None
    if op == 0o37:
        return 'WRF/WRD', '%07o' % w, 'Write Disc Storage File (DSU); in this program usually a constant (3777777 = all ones)', 'other', None
    return '???', '%07o' % w, 'unknown', 'bad', None

# ---------------------------------------------------------------- input
def load_tru(path):
    mem, notes = {}, {}
    with open(path, 'rb') as f:
        for ln in f.read().decode('latin-1').splitlines():
            m = re.match(r'^\s*([0-7]+)\|([0-7]+)\|(.*)$', ln)
            if not m: continue
            a = int(m.group(1), 8)
            mem[a] = int(m.group(2), 8)
            rest = m.group(3).strip('| ').strip()
            if rest: notes[a] = rest
    return mem, notes

def target(mem, loc, y):
    """resolve a 13-bit Y for a branch located at loc: prefer the same 8K bank if the word exists"""
    same = (loc & ~0o17777) | y
    if same in mem: return same
    if y in mem: return y
    return None

def parse_ranges(specs):
    out = []
    for s in specs or []:
        a, _, b = s.partition('-')
        out.append((int(a, 8), int(b or a, 8)))
    return out

def in_ranges(a, rs): return any(lo <= a <= hi for lo, hi in rs)

def main():
    ap = argparse.ArgumentParser(description='GE-235 disassembler (reads DTSS-Win .TRU files)')
    ap.add_argument('file')
    ap.add_argument('--from', dest='lo', help='first address (octal)')
    ap.add_argument('--to', dest='hi', help='last address (octal)')
    ap.add_argument('--data', action='append', metavar='A-B', help='octal range printed as data (repeatable)')
    ap.add_argument('--stats', action='store_true', help='print statistics instead of the listing')
    ap.add_argument('--csv', action='store_true', help='write the instruction table as CSV (;) and exit')
    a = ap.parse_args()
    if a.csv:
        print('octal_code;mnemonic;operand;address_modif;type;optional;word_time;manual_ref;description')
        for r in ROWS: print(';'.join(r))
        return
    mem, notes = load_tru(a.file)
    data = parse_ranges(a.data)
    lo = int(a.lo, 8) if a.lo else min(mem)
    hi = int(a.hi, 8) if a.hi else max(mem)
    addrs = [x for x in sorted(mem) if lo <= x <= hi]
    labels = {}
    dec = {}
    for ad in addrs:
        if in_ranges(ad, data): continue
        d = decode(mem[ad]); dec[ad] = d
        if d[3] == 'branch':
            t = target(mem, ad, d[4])
            if t is not None: labels[t] = True
    if a.stats:
        from collections import Counter
        c = Counter(d[0] for d in dec.values())
        bad = [ad for ad, d in dec.items() if d[3] == 'bad']
        miss = [ad for ad, d in dec.items() if d[3] == 'branch' and target(mem, ad, d[4]) is None]
        print('words %d (%o..%o), decoded as instructions %d, data %d' % (len(addrs), lo, hi, len(dec), len(addrs) - len(dec)))
        print('undecodable (op not in table): %d' % len(bad))
        print('BRU/SPB with target not in the file: %d' % len(miss))
        for m, n in c.most_common(): print('%6d  %s' % (n, m))
        return
    prev = None
    for ad in addrs:
        if prev is not None and ad != prev + 1: print()
        prev = ad
        w = mem[ad]
        if ad in labels: print('L%o:' % ad)
        t3 = text3(w) if (in_ranges(ad, data) or text_like(w)) else '   '
        if in_ranges(ad, data):
            print('%06o  %07o  |%s|  DATA   %07o' % (ad, w, t3, w) + ('   ; ' + notes[ad] if ad in notes else ''))
            continue
        m, o, c, k, y = dec[ad]
        if k == 'branch':
            t = target(mem, ad, y)
            c += '  -> %s' % ('L%o' % t if t is not None else 'Y=%o (not in file)' % y)
        print('%06o  %07o  |%s|  %-5s %-12s ; %s' % (ad, w, t3, m, o, c) + ('   ; ' + notes[ad] if ad in notes else ''))

if __name__ == '__main__':
    main()
