"""WD1770 floppy controller for the COMX-35 expansion box (owner: Emulatori). INFERRED: built from the card ROM `fdc.bin` and from the
Emma trace D05 (`DOS`, TESTED); not a full WD1770.
Port 2 as in the Emma XML of the box: OUT 2 with Q=1 selects the register (low 2 bits; the other bits are drive/side latches, NOT decoded:
drive 0, side 0), OUT 2 with Q=0 writes the selected register, INP 2 with Q=0 reads it, INP 2 with Q=1 reads INTRQ (bit 0). EF4 = DRQ, active low.
Disk images (Emma `.img`, 35 tracks, 2 sides, 16 sectors of 128 bytes, sectors numbered from 0): byte offset = ((track * 2 + side) * 16 + sector) * 128
(checked against D05: sector 15 of track 0 and sectors 0..7 of track 1 give the bytes the Emma trace reads). Without an image every Read Sector ends
with RECORD NOT FOUND. Write Sector changes only the copy in memory. Restore and Seek stay busy for 1149 and 2320 status reads (the counts of D05)."""

SIDES, SECTORS, SECLEN, TRACKS = 2, 16, 128, 35
BUSY_RESTORE = 1149
BUSY_SEEK = 2320


class WD1770:
    def __init__(self, cpu, images=None):
        self.cpu = cpu
        self.disks = []                   # one image (bytearray) or None per drive
        self.names = []
        for pth in (images or []):
            try:
                with open(pth, 'rb') as f:
                    self.disks.append(bytearray(f.read()))
            except OSError:
                self.disks.append(None)
            self.names.append(pth)
        self.selects = set()
        self.drive = 0                    # select byte (OUT 2 with Q=1) bits 3-2 = drive (comx35 reading of fdc.bin, INFERRED; D05 uses drive 0)
        self.sel = 0
        self.track = 0
        self.sector = 0
        self.data = 0
        self.status = 0x00
        self.intrq = 0
        self.busy = 0                     # status reads still to answer 'busy'
        self.after = 0x00                 # status when the busy phase ends
        self.left = 0                     # data bytes still to transfer
        self.buf = b''
        self.pos = 0
        self.writing = False
        self.commands = []                # command bytes received

    @property
    def disk(self):
        return self.disks[self.drive] if self.drive < len(self.disks) else None

    @property
    def disk_name(self):
        return self.names[self.drive] if self.drive < len(self.names) else None

    def _offset(self, side=0):
        return ((self.track * SIDES + side) * SECTORS + self.sector) * SECLEN

    def ef4(self):
        return 0 if self.left else 1      # DRQ asserted = EF4 low

    def out(self, v):
        if self.cpu.Q:
            self.sel = v & 3
            if v & 4:                         # INFERRED: one-hot drive select in the select byte: bit 2 = drive 0, bit 3 = drive 1 (D05 selects with bit 2 set and Emma reads the image of drive 0;
                self.drive = 0                # a byte with neither bit keeps the last drive; drive 1 is not observed)
            elif v & 8:
                self.drive = 1
            return
        if self.sel == 0:
            self.commands.append(v)
            self._command(v)
        elif self.sel == 1:
            self.track = v
        elif self.sel == 2:
            self.sector = v
        else:
            self.data = v
            if self.writing and self.left:
                self.buf.append(v)
                self.left -= 1
                if self.left == 0:
                    o = self._offset()
                    if self.disk is not None and o + SECLEN <= len(self.disk):
                        self.disk[o:o + SECLEN] = self.buf
                    self.writing = False
                    self.status = 0x00
                    self.intrq = 1

    def _command(self, v):
        self.intrq = 0
        self.writing = False
        if v & 0x80 == 0:                 # Type I
            if v & 0xF0 == 0x00:          # restore
                self.track = 0
            elif v & 0xF0 in (0x10, 0x00):   # seek: the target track is in the data register
                self.track = self.data
            elif v & 0x60 == 0x40:        # step in
                self.track = min(self.track + 1, TRACKS - 1)
            elif v & 0x60 == 0x60:        # step out
                self.track = max(self.track - 1, 0)
            self.busy = BUSY_RESTORE if v & 0xF0 == 0x00 else BUSY_SEEK
            self.after = 0x04 if self.track == 0 else 0x00
        elif v & 0xE0 == 0x80:            # Read Sector (single)
            o = self._offset()
            if self.disk is None or self.sector >= SECTORS or o + SECLEN > len(self.disk):
                self.status = 0x10        # record not found
                self.intrq = 1
            else:
                self.buf = bytes(self.disk[o:o + SECLEN])
                self.pos = 0
                self.left = SECLEN
                self.status = 0x03        # busy + DRQ
        elif v & 0xE0 == 0xA0:            # Write Sector (single)
            if self.disk is None:
                self.status = 0x10
                self.intrq = 1
            else:
                self.buf = bytearray()
                self.left = SECLEN
                self.writing = True
                self.status = 0x03
        else:                             # force interrupt and the rest: finish at once
            self.left = 0
            self.status = 0x00
            self.intrq = 1

    def inp(self):
        if self.cpu.Q:
            return 0x01 if self.intrq else 0x00
        if self.sel == 0:
            self.intrq = 0
            if self.busy:
                self.busy -= 1
                if self.busy == 0:
                    self.status = self.after
                    self.intrq = 1
                return 0x01
            return self.status
        if self.sel == 1:
            return self.track
        if self.sel == 2:
            return self.sector
        if self.left and not self.writing:    # data register: next byte of the sector
            b = self.buf[self.pos]
            self.pos += 1
            self.left -= 1
            if self.left == 0:
                self.status = 0x00
                self.intrq = 1
            return b
        return self.data
