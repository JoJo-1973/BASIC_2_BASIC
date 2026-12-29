from zrcp import *
ROWS=['FEFE','FDFE','FBFE','F7FE','EFFE','DFFE','BFFE','7FFE']
def mask(keys):
    r=[0x1f]*8
    for (y,x) in keys: r[y]&=~(1<<x)
    return ''.join('%02x'%v for v in r)+'00'
def press(z,keys,hold=40000,rel=40000):
    z.cmd('set-ui-io-ports '+mask(keys)); z.cmd('run %d'%hold)
    z.cmd('set-ui-io-ports '+mask([])); z.cmd('run %d'%rel)
def dfile(z):
    v=lambda a,n:bytes.fromhex(z.cmd('read-memory %d %d'%(a,n)).strip())
    df=int.from_bytes(v(0x400C,2),'little'); end=int.from_bytes(v(0x4010,2),'little')
    return v(df,max(0,min(end-df,800)))
def txt(b):
    out=''
    for c in b:
        i=c&0x7f
        out+= '\n' if c==0x76 else ('0123456789'[i-28] if 28<=i<=37 else (chr(65+i-38) if 38<=i<=63 else ('~' if i==0 else '?')))
    return out
P=(5,0);K=(6,2);N=(6,0);S=(0,0);D=lambda n:{2:(3,1),3:(3,2)}[n]
