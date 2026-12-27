"""Runs the COMX-35 key-file cases of tests/comx35/paste/box/<block> on the INTERNAL emulator (tools/emulators/harness/comx_api.py, owner Emulatori)
and compares the text that the BASIC prints with the printer output that Emma saved (`results/Cnnn.txt`). INFERRED (internal emulator); Emma is the reference.
Only reads; writes the result file given with --out (default tests/comx35/emulator_test/RUN_<block>.jsonl). Resumes: cases already in the file are skipped.
The printer card of the box is not emulated (CARD P* lines are skipped, the console stream is compared). Lines starting with `:` (prompt and echo) and READY are not compared.

  python tools/testsuite/comx_emu.py run B01-functions [--from 8 --to 60] [--max 12]     (--max: stop after n cases, to fit a call of 170 s)
  python tools/testsuite/comx_emu.py report B01-functions
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "emulators"))
PASTE = os.path.join(ROOT, "tests", "comx35", "paste", "box")
OUT = os.path.join(ROOT, "tests", "comx35", "emulator_test")


def norm_emma(t):
    out = []
    for l in re.split(r'[\r\n]+', t):
        l = l.strip()
        if not l or l.startswith(':') or l == 'READY':
            continue
        out.append(l)
    return out


def norm_emu(t):
    t = re.sub(r'<0[DA]>', '\n', t)
    t = re.sub(r'<([0-9A-F]{2})>', lambda m: '', t)
    out = []
    for l in t.split('\n'):
        l = l.strip()
        if not l or l.startswith(':') or l == 'READY':
            continue
        out.append(l)
    return out


def case_lines(path):
    t = open(path, 'rb').read().decode('latin-1')
    ls = t.split('\r\n')
    if ls and ls[-1] == '':
        ls = ls[:-1]
    keep = []
    for l in ls:
        if re.match(r'\s*CARD\s+P', l, re.I):
            continue
        keep.append(''.join('{$%02X}' % ord(c) if ord(c) < 32 else c for c in l))
    return keep


def run(block, a):
    from harness import comx_api as A
    def opt(n, d):
        return int(a[a.index(n) + 1]) if n in a else d
    lo, hi, mx = opt('--from', 0), opt('--to', 99999), opt('--max', 10 ** 6)
    d = os.path.join(PASTE, block)
    out = os.path.join(OUT, 'RUN_%s.jsonl' % block)
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)['case'] for l in open(out, encoding='utf-8') if l.strip()}
    names = sorted(f[:-8] for f in os.listdir(d) if re.fullmatch(r'C\d+\.key\.txt', f))
    n = 0
    for c in names:
        k = int(c[1:])
        if k < lo or k > hi or c in done:
            continue
        if n >= mx:
            break
        m = A.boot(board=False, config='box')
        s = len(m.printed)
        for l in case_lines(os.path.join(d, c + '.key.txt')):
            A.type_line(m, l + '\n')
        emu = norm_emu(A.printed_text(m, s))
        rp = os.path.join(d, 'results', c + '.txt')
        emma = norm_emma(open(rp, 'rb').read().decode('latin-1')) if os.path.exists(rp) else None
        st = 'noemma' if emma is None else ('screenonly' if (not emma and not any(re.match(r'\s*CARD\s+P', l, re.I) for l in open(os.path.join(d, c + '.key.txt'), 'rb').read().decode('latin-1').split('\r\n'))) else ('same' if emma == emu else 'diff'))
        with open(out, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'case': c, 'status': st, 'emu': emu, 'emma': emma}, ensure_ascii=False) + '\n')
        n += 1
        print(c, st, flush=True)


def report(block):
    out = os.path.join(OUT, 'RUN_%s.jsonl' % block)
    rows = [json.loads(l) for l in open(out, encoding='utf-8') if l.strip()]
    from collections import Counter
    print(block, dict(Counter(r['status'] for r in rows)), 'of', len(rows))
    for r in rows:
        if r['status'] == 'diff':
            print(r['case'], '\n  emma', r['emma'], '\n  emu ', r['emu'])


if __name__ == '__main__':
    cmd, block = sys.argv[1], sys.argv[2]
    (run if cmd == 'run' else (lambda b, a: report(b)))(block, sys.argv[3:])
