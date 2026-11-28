"""Example machine wrapper: Apple I + Apple I BASIC (used for the Apple I analysis).
Shows how to plug a keyboard and a display into emu6502.CPU. Adapt for other machines.
Usage:  python3 apple1.py image.bin      (image = 4096-byte BASIC at $E000, flat binary)
"""
import sys
from emu6502 import CPU

KBD, KBDCR, DSP = 0xD010, 0xD011, 0xD012          # PIA; some copies use $D0F2 for DSP

class Apple1(CPU):
    def __init__(s, rom, dsp=DSP):
        io_r = {KBDCR: lambda c: 0x80 if c.keys else 0x00,
                KBD:   lambda c: c.keys.pop(0) | 0x80,
                dsp:   lambda c: 0x00}               # display ready
        io_w = {dsp: lambda c, v: c.out.append(v & 0x7F)}
        super().__init__(pc=0xE000, rom_ranges=[(0xE000, 0xEFFF)], io_read=io_r, io_write=io_w)
        s.load(rom, 0xE000) if not isinstance(rom, dict) else s.load(rom)
        s.keys, s.out = [], []
        s.stop_at = {0xE003}                          # BASIC's keyboard-wait loop: stop if no key pending
    def type(s, text):
        """Type text line by line (CR after each line), run until BASIC waits for a key."""
        for line in text.rstrip('\n').split('\n'):
            s.keys += [ord(c) for c in line] + [13]
            while s.keys or s.pc != 0xE003:
                if s.run() != 'stop:E003' or not s.keys: break
                s.step()                              # key pending: pass the wait loop
    def screen(s):
        o = ''.join('\n' if c == 13 else chr(c) for c in s.out); s.out = []; return o

if __name__ == '__main__':
    cpu = Apple1(open(sys.argv[1], 'rb').read())
    cpu.run(); cpu.screen()
    cpu.type('10 PRINT 2+3\nRUN\n'); print(cpu.screen())
