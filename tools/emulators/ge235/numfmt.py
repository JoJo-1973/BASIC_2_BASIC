#!/usr/bin/env python3
"""Run the DTSS BASIC number-output routine (yunf) of the GE-235 object on test values."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'gecos'))   # dis235, ge235_table stay with the disassembler
import emu235 as E
from dis235 import CHARS

HERE = os.path.dirname(os.path.abspath(__file__))
TRU = os.path.join(HERE, '../../../data/sources/dartmouth/BASICCOMPILER.TRU')


def symbols(path=None):
    sym = {}
    for l in open(path or os.path.join(HERE, '..', '..', 'gecos', 'BASICCOMPILER.sym')):
        p = l.split()
        if len(p) >= 2:
            try: sym[p[0]] = int(p[1], 8)
            except ValueError: pass
    return sym


def new(tru=None, sym=None):
    m = E.load(tru or TRU)
    return m, symbols(sym)


RET = 0o17000          # sentinel return address (not in the object)


def call(m, addr, ax=None, a=None, q=None, x1=RET - 1, x2=0, x3=0, group=0, maxsteps=500000):
    m.group = group
    if ax is not None:
        hi, lo = ax
        m.AX = (hi << 20) | lo
    if a is not None: m.A = a & E.M20
    if q is not None: m.Q = q & E.M20
    m.wr(1, x1); m.wr(2, x2); m.wr(3, x3)
    m.steps = 0
    try:
        m.run(addr, stops=(RET,), maxsteps=maxsteps)
    except E.Stop:
        pass
    return m


def text(w):
    return ''.join(CHARS.get((w >> s) & 63, '?') for s in (12, 6, 0))


def fmt(x, m=None, sym=None):
    """-> string printed by the object for the python float x (as written in a BASIC program)"""
    if m is None:
        m, sym = new()
    m.wr(sym['exon'], 0); m.wr(sym['yind'], 0); m.wr(sym['yodd'], 0)
    call(m, sym['yunf'], ax=E.f2ax(x))
    n = m.rd(sym['exon'])
    s = ''.join(text(m.rd(sym['exo'] + i)) for i in range(n))
    return s, n, m.rd(sym['yind'])


if __name__ == '__main__':
    m, sym = new()
    for v in [1, -1, 0, 10, 123456, 1234567, 0.5, 0.1, 0.01, 0.001, 3.14159265, 100000, 999999.5, 1e10, 1e-5]:
        try:
            print(repr(v), fmt(v, m, sym), dict(m.warn) or '')
        except Exception as e:
            print(repr(v), 'ERR', e)
