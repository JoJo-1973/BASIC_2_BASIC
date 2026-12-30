"""Byte-level comparison of an emulator log (DTSS-Win log format) with the raw DTSS-Win logs of tests/dartmouth/logs/.
Per test, after CRLF -> LF and masking of the clock in the heading line `Tnnn  hh:mm  MON d, yyyy`:
  SAME        every byte equal
  TIME        equal except the `TIME n SECS.` line
  SPACE       equal when trailing blanks of each line are ignored
  DIFF        anything else (first differing line shown)
Usage: python harness/dtss_bytecompare.py EMU_LOG [--dir tests/dartmouth/logs] [--show SAME|TIME|SPACE|DIFF] [--only Tnnn ...]
INFERRED: the emulator log is a prediction; the raw logs are DTSS-Win observations (the later file wins for a repeated name)."""
import os, re, sys, glob, collections

HEAD = re.compile(r'^(T\d+) +\d\d:\d\d +[A-Z]{3} +\d+, +\d{4}\s*$')


def blocks(path):
    txt = open(path, 'rb').read().decode('latin-1').replace('\r\n', '\n').replace('\r', '\n')
    out = collections.OrderedDict()
    cur, name = None, None
    for line in txt.split('\n'):
        m = re.match(r'^OLD (T\d+)\s*$', line, re.I)          # the 2026-12-29 logs are typed in lower case: `old t131`
        if m:
            name = m.group(1).upper()
            cur = out.setdefault(name, [])
            cur.clear()
        if cur is not None:
            cur.append(line)
    return {k: norm(v) for k, v in out.items()}


def norm(lines):
    out = []
    for l in lines:
        m = HEAD.match(l)
        out.append(m.group(1) + ' <HEADING>' if m else l)
    while out and out[-1] == '':
        out.pop()
    return out


def classify(a, b):
    if a == b:
        return 'SAME', None
    na = [l for l in a if not l.startswith('TIME ')]
    nb = [l for l in b if not l.startswith('TIME ')]
    if na == nb:
        return 'TIME', None
    if [l.rstrip() for l in na] == [l.rstrip() for l in nb]:
        return 'SPACE', None
    for i in range(max(len(na), len(nb))):
        x = na[i] if i < len(na) else '<missing>'
        y = nb[i] if i < len(nb) else '<missing>'
        if x != y:
            return 'DIFF', (i, x, y)


def main():
    a = sys.argv[1:]
    emu = blocks(a[0])
    d = a[a.index('--dir') + 1] if '--dir' in a else 'tests/dartmouth/logs'
    show = a[a.index('--show') + 1] if '--show' in a else 'DIFF'
    only = set(a[a.index('--only') + 1:]) if '--only' in a else None
    raw = {}
    files = [f for f in glob.glob(os.path.join(d, '*.TXT'))]
    for f in sorted(files, key=os.path.getmtime):
        raw.update(blocks(f))
    res = collections.OrderedDict()
    for n in sorted(raw, key=lambda s: int(s[1:])):
        if only and n not in only:
            continue
        if n not in emu:
            res[n] = ('NOEMU', None)
            continue
        res[n] = classify(raw[n], emu[n])
    cnt = collections.Counter(v[0] for v in res.values())
    print('raw blocks %d, emulator blocks %d; compared: %s' % (len(raw), len(emu), dict(cnt)))
    for n, (k, info) in res.items():
        if k == show:
            print(n, k, repr(info)[:240] if info else '')


if __name__ == '__main__':
    main()
