"""Convert a MITS checksum-format paper tape image (e.g. deramp 'BASIC Ver 2-0' 8K tape) to a flat binary for SIMH `load`.

Record: 3CH, count (00 = 256), address low, address high, data, checksum (sum of the two address bytes and the data, mod 256).
The loader part of the tape is skipped by scanning for records whose checksum is valid. Prints the address range.
Usage: python mits_tap2bin.py in.tap out.bin     (the output starts at address 0 and ends at the highest address loaded)
Third-party images are read from data/sources/altair; nothing from SIMH is used here.
"""
import sys

d = open(sys.argv[1], 'rb').read()
mem = bytearray(65536)
hi = 0
n = 0
i = 0
while i < len(d):
    if d[i] == 0x3C and i + 4 < len(d):
        c = d[i + 1] or 256
        if i + 5 + c <= len(d) and (d[i + 2] + d[i + 3] + sum(d[i + 4:i + 4 + c])) & 255 == d[i + 4 + c]:
            a = d[i + 2] | d[i + 3] << 8
            mem[a:a + c] = d[i + 4:i + 4 + c]
            hi = max(hi, a + c)
            n += 1
            i += 5 + c
            continue
    i += 1
open(sys.argv[2], 'wb').write(mem[:hi])
print('%d records, 0000-%04X' % (n, hi - 1))
