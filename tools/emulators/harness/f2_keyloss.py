"""F2: key loss. The interrupt handler (ROM 04D9-04EC) reads INP 3 once per frame and stores the key in the
one-byte buffer M(41A3) only if that byte is 0; otherwise the key is dropped. The ROM consumes the byte in its
input loops (039A, 01BC, C10C). This script types at a fixed rate (hardware-like, not paced by the CPU) and
reports which keys were stored and which were dropped. INFERRED: logic of the ROM, timing of the 80-column board
not verified."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from machines.comx35 import COMX35


from devices.comx35_keys import keys_for as _kf


def keys(s):
    """Key codes by position (devices/comx35_keys.py, matrix of the Technical Manual, INFERRED)."""
    return _kf(s)


def session(board, every, txt):
    m = COMX35()
    m.feed([0x41, 0x80, 0x00] + (keys('card s4\n') + [0x00] if board else []))
    m.run_until(lambda mm: mm.frames > (800 if board else 120) and not mm.key_queue, 40_000_000)
    m.run_until(lambda mm: mm.frames > (803 if board else 130), 4_000_000)
    f0 = m.frames + 2
    m.feed_timed(keys(txt), every, f0)
    stored, dropped = [], []

    def hook(rec):
        if rec.pc == 0x04E5:
            stored.append(m.cpu.D)           # STR RE: key goes to 41A3
        elif rec.pc == 0x04E1 and m.cpu.D:   # LBNZ with 41A3 busy: the key read is dropped
            dropped.append(m.bus.mem[0x41A4])
    m.cpu.trace_hook = hook
    m.run_until(lambda mm: mm.frames > f0 + every * len(txt) + 80, 12_000_000)
    return stored, dropped


def show(c):
    return '|' if c == 0x80 else ' ' if c == 0x5F else chr(c)


if __name__ == '__main__':
    txt = sys.argv[1].replace('\\n', '\n') if len(sys.argv) > 1 else 'print 1\nprint 2\nprint 3\n'
    for board in (False, True):
        for every in (1, 2, 3, 4):
            st, dr = session(board, every, txt)
            print('80col' if board else '40col', 'every %d frame(s): stored %r  dropped %r' % (
                every, ''.join(show(c) for c in st), ''.join(show(c) for c in dr)))
