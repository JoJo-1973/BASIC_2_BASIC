"""F2: which character the ROM (and the 80-column board) shows for each raw key code of the CDP1871.
Types one code at a time on a fresh prompt and reads the changed video cell. INFERRED (internal emulator)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from machines.comx35 import COMX35
from harness.f2_keyloss import keys


def board():
    m = COMX35()
    m.feed([0x41, 0x80, 0x00] + keys('card s4\n') + [0x00])
    m.run_until(lambda mm: mm.frames > 800 and not mm.key_queue, 40_000_000)
    m.run_until(lambda mm: mm.frames > 803, 4_000_000)
    return m


def vram(m):
    m.select_slot(0x10)
    return bytes(m.bus.mem[0xD000:0xD800])


def conv(codes):
    m = board()
    out = {}
    for c in codes:
        b = vram(m)
        m.feed_timed([c], 1, m.frames + 1)
        f = m.frames
        m.run_until(lambda mm: mm.frames > f + 8, 3_000_000)
        a = vram(m)
        ch = [a[i] for i in range(0x800) if a[i] != b[i]]
        out[c] = ch
        if c == 0x80 or not ch:
            pass
    return out


if __name__ == '__main__':
    lo, hi = int(sys.argv[1], 0), int(sys.argv[2], 0)
    r = conv(range(lo, hi))
    for c, ch in r.items():
        print('%02X -> %s' % (c, ' '.join('%02X(%s)' % (x, chr(x) if 32 <= x < 127 else '.') for x in ch)))
