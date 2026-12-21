"""RCA CDP1871 keyboard encoder as wired in the COMX-35.

INP 3 returns the code of the key and clears the data flag. EF3 is asserted while a code is waiting.
EF2 (key repeat) is not modelled: it is never asserted.
"""


class CDP1871:
    def __init__(self, port=3):
        self.port = port
        self.code = None

    def press(self, code):
        self.code = code & 0xFF

    @property
    def pending(self):
        return self.code is not None

    def ef_data(self):
        return 1 if self.code is not None else 0

    def ef_rpt(self):
        return 0

    def read(self):
        c = self.code
        self.code = None
        return 0x00 if c is None else c
