"""Runs the COMX BASIC V1.00 tokeniser (ROM $1E37) in emu1802 on lines typed without a line number.

Usage: python comx35_tokenise.py <project folder> <comx35.bin>
Boots to the key-wait loop at $039A (EF3=1, port 3 returns CR, INT every 8000 steps), takes a snapshot, then for each
test line writes it at $4200 (the input buffer), enters the tokeniser at $1E37 and stops at its end ($1E7A) or at the
idle loop. The output line is at $42D0. A wait loop at $047A (screen queue) is released by clearing its byte.
Status (2026-12-04): keywords, variable names ($D1/$D7), strings ($CF..$CE), @ ($D0 + 4 chars), \ ($E6 .. $B8) are
correct; the first decimal digit ends the run (the number conversion at $3500 needs more of the BASIC environment).
"""
import sys
sys.path.insert(0,sys.argv[1]+'/tools/1802')
from emu1802 import CPU
rom=open(sys.argv[2],'rb').read()
def boot():
    c=CPU(rom,0); c.add_ram(0x4000,0xFFFF)
    c.ef_fn[0]=lambda c:c.steps//3&1
    c.ef[2]=1
    c.in_hook[3]=lambda:0x0D
    r=c.run(5000000,breaks=[0x39A],irq_every=8000)
    return c,r
import pickle,os,copy
c,r=boot(); print('boot',r,hex(c.pc),c.steps)
snap=copy.deepcopy(c)
def tok(text,r8hi):
    c=copy.deepcopy(snap)
    c.mem[0x4200:0x4200+len(text)]=text
    c.R[8]=(r8hi<<8)|(c.R[8]&0xFF)
    c.R[3]=0x1E37; c.P=3; c.X=2
    r=c.run(300000,breaks=[0x1E7D])
    return r,hex(c.pc),bytes(c.mem[0x42D0:0x42D0+40]).hex(' ')

def tok(text,r8hi=0):
    c=copy.deepcopy(snap)
    c.mem[0x4200:0x4200+len(text)]=text
    c.R[8]=(r8hi<<8)|(c.R[8]&0xFF)
    c.R[3]=0x1E37; c.P=3; c.X=2
    def hk(c):
        if c.pc==0x47A: c.mem[c.R[14]]=0
        return False
    r=c.run(400000,breaks=[0x1E7A,0x39A],pc_hook=hk)
    return r,hex(c.pc),bytes(c.mem[0x42D0:0x42D0+len(text)+12])
for t in (b'FOR I=1 TO 3\r', b'LET A=12.5\r', b'PRINT "HI";A+B$:GOTO 10\r', b'LET A=1: B=#F8\r', b'IF I>=3 THEN 20\r', b'DEFINT B\r', b'X=@1F3+\\1001\\\r'):
    r,pc,out=tok(t)
    print(t,r,pc); print('  ',out.hex(' '))
