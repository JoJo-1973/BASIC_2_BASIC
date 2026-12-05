#!/usr/bin/env python3
"""Minimal RCA CDP1802 disassembler (first pass, linear).

Usage: python dis1802.py ROM.bin [--base 0x0000] [--from 0x1000] [--to 0x1100]
       [--data START-END ...]   (ranges printed as bytes instead of code)

Documented 1802 instruction set only (no 1804/1805/1806 extensions).
"""
import sys, argparse

SHORT_BR = {0x30:'BR',0x31:'BQ',0x32:'BZ',0x33:'BDF',0x34:'B1',0x35:'B2',0x36:'B3',0x37:'B4',
            0x38:'SKP',0x39:'BNQ',0x3A:'BNZ',0x3B:'BNF',0x3C:'BN1',0x3D:'BN2',0x3E:'BN3',0x3F:'BN4'}
LONG = {0xC0:'LBR',0xC1:'LBQ',0xC2:'LBZ',0xC3:'LBDF',0xC9:'LBNQ',0xCA:'LBNZ',0xCB:'LBNF'}
LSKIP = {0xC4:'NOP',0xC5:'LSNQ',0xC6:'LSNZ',0xC7:'LSNF',0xC8:'LSKP',0xCC:'LSIE',0xCD:'LSQ',0xCE:'LSZ',0xCF:'LSDF'}
IMM = {0xF8:'LDI',0xF9:'ORI',0xFA:'ANI',0xFB:'XRI',0xFC:'ADI',0xFD:'SDI',0xFF:'SMI',0x7C:'ADCI',0x7D:'SDBI',0x7F:'SMBI'}
SIMPLE = {0x00:'IDL',0x60:'IRX',0x70:'RET',0x71:'DIS',0x72:'LDXA',0x73:'STXD',0x74:'ADC',0x75:'SDB',0x76:'SHRC',
          0x77:'SMB',0x78:'SAV',0x79:'MARK',0x7A:'REQ',0x7B:'SEQ',0x7E:'SHLC',
          0xF0:'LDX',0xF1:'OR',0xF2:'AND',0xF3:'XOR',0xF4:'ADD',0xF5:'SD',0xF6:'SHR',0xF7:'SM',0xFE:'SHL'}
REG = {0x00:'LDN',0x10:'INC',0x20:'DEC',0x40:'LDA',0x50:'STR',0x80:'GLO',0x90:'GHI',0xA0:'PLO',0xB0:'PHI',0xD0:'SEP',0xE0:'SEX'}

def decode(d, i, base):
    """Return (length, text) for the instruction at offset i."""
    b = d[i]; hi = b & 0xF0; lo = b & 0x0F
    a = base + i
    if b in SHORT_BR:
        t = (a & 0xFF00) | d[i+1] if i+1 < len(d) else 0
        return 2, '%-5s %04X' % (SHORT_BR[b], t)
    if b in LONG:
        t = (d[i+1] << 8 | d[i+2]) if i+2 < len(d) else 0
        return 3, '%-5s %04X' % (LONG[b], t)
    if b in LSKIP:
        return 1, LSKIP[b]
    if b in IMM:
        return 2, '%-5s %02X' % (IMM[b], d[i+1] if i+1 < len(d) else 0)
    if b in SIMPLE:
        return 1, SIMPLE[b]
    if 0x61 <= b <= 0x67:
        return 1, 'OUT   %d' % (b & 7)
    if 0x69 <= b <= 0x6F:
        return 1, 'INP   %d' % (b & 7)
    if hi in REG and not (hi == 0x00 and lo == 0):
        return 1, '%-5s R%X' % (REG[hi], lo)
    return 1, 'DB    %02X' % b

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom'); ap.add_argument('--base', default='0')
    ap.add_argument('--from', dest='frm', default=None); ap.add_argument('--to', default=None)
    ap.add_argument('--data', action='append', default=[])
    o = ap.parse_args()
    d = open(o.rom, 'rb').read()
    base = int(o.base, 0)
    start = int(o.frm, 0) - base if o.frm else 0
    end = int(o.to, 0) - base if o.to else len(d)
    dr = []
    for r in o.data:
        s, e = r.split('-'); dr.append((int(s, 0) - base, int(e, 0) - base))
    i = start
    while i < end:
        rng = next((r for r in dr if r[0] <= i < r[1]), None)
        if rng:
            j = min(i + 8, rng[1])
            print('%04X  %-12s DB    %s' % (base + i, ' '.join('%02X' % x for x in d[i:j]),
                  ','.join('%02X' % x for x in d[i:j])))
            i = j; continue
        n, t = decode(d, i, base)
        print('%04X  %-12s %s' % (base + i, ' '.join('%02X' % x for x in d[i:i+n]), t))
        i += n

if __name__ == '__main__':
    main()
