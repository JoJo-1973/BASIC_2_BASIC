"""Raw key codes of the COMX-35 keyboard on the INTERNAL COMX-35 emulator (tools/emulators, owner Emulatori): what the BASIC input stores in the line buffer ($4200)
and shows in the screen page ($4000) for each raw code typed after `PRINT "`. INFERRED (internal emulator); the Emma cases of the test suite decide. Only reads; writes nothing.

  python tools/testsuite/comx_emu_keys.py [--board] [--from 0x00] [--to 0x90] [--every 4]

Prints one line per raw code: the bytes of the line buffer at $42D0 after the code, the frame count and whether the machine halted.
"""
import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EMU = os.path.join(ROOT, "tools", "emulators")
sys.path.insert(0, EMU)
from machines.comx35 import COMX35            # noqa: E402
from harness.f2_keyloss import keys            # noqa: E402


def boot(board):
    m = COMX35()
    m.feed([0x41, 0x80, 0x00] + (keys('card s4\n') + [0x00] if board else []))
    m.run_until(lambda mm: mm.frames > (800 if board else 120) and not mm.key_queue, 40_000_000)
    m.run_until(lambda mm: mm.frames > (803 if board else 130), 4_000_000)
    return m


def one(m0, code, every):
    m = copy.deepcopy(m0)
    f0 = m.frames + 2
    pre = keys('print "')
    m.feed_timed(pre + [code], every, f0)
    m.run_until(lambda mm: mm.frames > f0 + every * (len(pre) + 1) + 20, 12_000_000)
    buf = bytes(m.bus.mem[0x4200:0x4210])
    scr = bytes(m.bus.mem[0x4000:0x4010])
    return buf, scr


if __name__ == '__main__':
    a = sys.argv[1:]
    board = '--board' in a
    def opt(n, d):
        return int(a[a.index(n) + 1], 0) if n in a else d
    lo, hi, every = opt('--from', 0), opt('--to', 0x90), opt('--every', 4)
    m0 = boot(board)
    for c in range(lo, hi):
        buf, scr = one(m0, c, every)
        tail = buf[7:]
        n = tail.find(b'\x00')
        tail = tail if n < 0 else tail[:n]
        t2 = scr[7:]
        n = t2.find(b'\x00')
        t2 = t2 if n < 0 else t2[:n]
        print('%02X -> line buffer %s | screen page %s' % (c, ' '.join('%02X' % x for x in tail) or '-', ' '.join('%02X' % x for x in t2) or '-'))
