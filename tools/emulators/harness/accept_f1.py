"""F1 acceptance: reproduce a reference trace of the Emma debugger instruction by instruction.

Usage: python harness/accept_f1.py REFERENCE.log [--anchor N] [--lines N]

The COMX-35 (machines/comx35_fdc_80col.json) boots from reset and gets the keys of the reference
session as Emma feeds them (a key at a time, when the CPU waits at a key-input address). The boot
sequence before the first traced key is a reconstruction (INFERRED): `A` at the reset screen, a
CR, then the key 00 read first by the reference. The first interrupt of the reference follows a
frame that the debugger distorted, so the comparison is anchored at the first interrupt entry
(`0496:`) inside the reference: the first `--anchor` + 45 lines must be found in the emulator trace; the
result is the number of consecutive lines that agree and the first difference.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from machines.comx35 import COMX35           # noqa: E402
from harness.emma_trace import Tracer, load_reference   # noqa: E402

KEYS = {
    'trace3': [0x41, 0x80, 0x00, 0x63, 0x61, 0x72, 0x64, 0x5F, 0x73, 0x34, 0x80, 0x00, 0x30, 0x31, 0x32, 0x33],
}


def run(keys, lines, start_frame=80):
    m = COMX35()
    m.feed(keys)
    t = Tracer(m, limit=lines)
    m.on_frame = lambda mm: setattr(t, 'enabled', True) if mm.frames >= start_frame else None
    m.run_until(lambda mm: len(t.lines) >= lines or mm.cpu.insns > 40_000_000, 60_000_000)
    return m, t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('reference')
    ap.add_argument('--keys', default='trace3')
    ap.add_argument('--anchor', type=int, default=None)
    ap.add_argument('--lines', type=int, default=64000)
    a = ap.parse_args()
    ref = load_reference(a.reference)
    anchor = a.anchor
    if anchor is None:
        anchor = [i for i, l in enumerate(ref) if l.startswith('0496:')][0]
    m, t = run(KEYS[a.keys], a.lines)
    L = t.lines
    key = ref[anchor:anchor + 45]
    st = next((i for i in range(len(L) - 45) if L[i:i + 45] == key), None)
    print('reference lines %d, anchor at %d, emulator lines %d' % (len(ref), anchor, len(L)))
    if st is None:
        print('anchor not found in the emulator trace')
        return 1
    k = 0
    while anchor + k < len(ref) and st + k < len(L) and ref[anchor + k] == L[st + k]:
        k += 1
    print('consecutive lines in agreement after the anchor: %d of %d' % (k, len(ref) - anchor))
    if anchor + k < len(ref):
        print('first difference at reference line %d:' % (anchor + k))
        for j in range(max(0, k - 3), k + 5):
            if anchor + j < len(ref) and st + j < len(L):
                r, e = ref[anchor + j], L[st + j]
                print('  %-44s %-44s %s' % (r, e, '' if r == e else '<<<'))
    # resynchronising comparison: after a difference, take the next reference position whose 45 lines occur in the
    # emulator trace after the current emulator position
    W = 45
    idx = {}
    for x in range(len(L) - W):
        idx.setdefault(tuple(L[x:x + 6]), []).append(x)
    i, j, agree, segs = anchor, st, 0, []
    while i < len(ref) - W:
        k = 0
        while i + k < len(ref) and j + k < len(L) and ref[i + k] == L[j + k]:
            k += 1
        agree += k
        segs.append((i, k))
        i += max(k, 1) + 1
        nj = None
        while i < len(ref) - W and nj is None:
            for x in idx.get(tuple(ref[i:i + 6]), ()):
                if x >= j and L[x:x + W] == ref[i:i + W]:
                    nj = x
                    break
            if nj is None:
                i += 1
        if nj is None:
            break
        j = nj
    print('with resynchronisation: %d of %d lines agree in %d segments' % (agree, len(ref) - anchor, len(segs)))
    for a_, k_ in segs[:12]:
        print('  segment at reference line %d, %d lines' % (a_, k_))
    return 0


if __name__ == '__main__':
    sys.exit(main())
