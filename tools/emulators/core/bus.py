"""Memory bus: flat 64 KB with ROM/RAM flags and optional memory-mapped device handlers."""


class Bus:
    def __init__(self, unmapped=0x00):
        self.mem = bytearray([unmapped]) * 65536
        self.w = bytearray(65536)          # 1 = writable (RAM)
        self.io_read = {}                  # address -> fn(addr) -> value
        self.io_write = {}                 # address -> fn(addr, value)
        self.watch_w = {}                  # address -> fn(addr, value) called after a write (debugger traps)

    def set_rom(self, start, data):
        self.mem[start:start + len(data)] = data
        for a in range(start, start + len(data)):
            self.w[a] = 0

    def set_ram(self, start, end, fill=0x00):
        for a in range(start, end + 1):
            self.w[a] = 1
            self.mem[a] = fill

    def rd(self, a):
        a &= 0xFFFF
        f = self.io_read.get(a)
        return f(a) & 0xFF if f else self.mem[a]

    def wr(self, a, v):
        a &= 0xFFFF
        f = self.io_write.get(a)
        if f:
            f(a, v & 0xFF)
        elif self.w[a]:
            self.mem[a] = v & 0xFF
        if self.watch_w:
            g = self.watch_w.get(a)
            if g:
                g(a, v & 0xFF)
