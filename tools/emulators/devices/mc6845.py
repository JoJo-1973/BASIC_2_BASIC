"""Motorola MC6845 CRTC registers and the display-enable flag (EF4) of the COMX-35 80-column card.

Only the register file is modelled; the display-enable waveform of EF4 is a first approximation
(see machines/comx35.py) that has to be fitted against the reference traces.
"""


class MC6845:
    def __init__(self):
        self.addr = 0
        self.regs = [0] * 32
        self.writes = []                    # (cycle-independent log) register writes

    def write_addr(self, v):
        self.addr = v & 0x1F

    def write_data(self, v):
        self.regs[self.addr] = v & 0xFF
        self.writes.append((self.addr, v & 0xFF))

    def read_data(self):
        return self.regs[self.addr] if self.addr in (14, 15, 16, 17) else 0
