"""Mini 6502 assembler (ca65 subset) -> {address: byte}, {symbol: value}.
Supports: labels, NAME = expr, .org, .byte, .export (ignored), expressions with
+ - * / << >> < > ( ) $hex %bin 'c', zero-page auto-selection, a: to force absolute.
NOT supported: macros, .proc, .segment, .word, .res, local labels.
Usage: python3 asm6502.py source.s out.bin   (writes the occupied range as a flat binary)
"""
import re,sys
OPS={}
def op(m,**k): OPS[m]=k
# mode codes
for m,d in {
'ADC':dict(imm=0x69,zp=0x65,zpx=0x75,abs=0x6D,absx=0x7D,absy=0x79,indx=0x61,indy=0x71),
'AND':dict(imm=0x29,zp=0x25,zpx=0x35,abs=0x2D,absx=0x3D,absy=0x39,indx=0x21,indy=0x31),
'ASL':dict(acc=0x0A,zp=0x06,zpx=0x16,abs=0x0E,absx=0x1E),
'BIT':dict(zp=0x24,abs=0x2C),
'CMP':dict(imm=0xC9,zp=0xC5,zpx=0xD5,abs=0xCD,absx=0xDD,absy=0xD9,indx=0xC1,indy=0xD1),
'CPX':dict(imm=0xE0,zp=0xE4,abs=0xEC),'CPY':dict(imm=0xC0,zp=0xC4,abs=0xCC),
'DEC':dict(zp=0xC6,zpx=0xD6,abs=0xCE,absx=0xDE),
'EOR':dict(imm=0x49,zp=0x45,zpx=0x55,abs=0x4D,absx=0x5D,absy=0x59,indx=0x41,indy=0x51),
'INC':dict(zp=0xE6,zpx=0xF6,abs=0xEE,absx=0xFE),
'JMP':dict(abs=0x4C,ind=0x6C),'JSR':dict(abs=0x20),
'LDA':dict(imm=0xA9,zp=0xA5,zpx=0xB5,abs=0xAD,absx=0xBD,absy=0xB9,indx=0xA1,indy=0xB1),
'LDX':dict(imm=0xA2,zp=0xA6,zpy=0xB6,abs=0xAE,absy=0xBE),
'LDY':dict(imm=0xA0,zp=0xA4,zpx=0xB4,abs=0xAC,absx=0xBC),
'LSR':dict(acc=0x4A,zp=0x46,zpx=0x56,abs=0x4E,absx=0x5E),
'ORA':dict(imm=0x09,zp=0x05,zpx=0x15,abs=0x0D,absx=0x1D,absy=0x19,indx=0x01,indy=0x11),
'ROL':dict(acc=0x2A,zp=0x26,zpx=0x36,abs=0x2E,absx=0x3E),
'ROR':dict(acc=0x6A,zp=0x66,zpx=0x76,abs=0x6E,absx=0x7E),
'SBC':dict(imm=0xE9,zp=0xE5,zpx=0xF5,abs=0xED,absx=0xFD,absy=0xF9,indx=0xE1,indy=0xF1),
'STA':dict(zp=0x85,zpx=0x95,abs=0x8D,absx=0x9D,absy=0x99,indx=0x81,indy=0x91),
'STX':dict(zp=0x86,zpy=0x96,abs=0x8E),'STY':dict(zp=0x84,zpx=0x94,abs=0x8C),
}.items(): OPS[m]=d
for m,c in dict(BPL=0x10,BMI=0x30,BVC=0x50,BVS=0x70,BCC=0x90,BCS=0xB0,BNE=0xD0,BEQ=0xF0).items(): OPS[m]=dict(rel=c)
for m,c in dict(BRK=0,CLC=0x18,CLD=0xD8,CLI=0x58,CLV=0xB8,DEX=0xCA,DEY=0x88,INX=0xE8,INY=0xC8,NOP=0xEA,PHA=0x48,PHP=0x08,PLA=0x68,PLP=0x28,RTI=0x40,RTS=0x60,SEC=0x38,SED=0xF8,SEI=0x78,TAX=0xAA,TAY=0xA8,TSX=0xBA,TXA=0x8A,TXS=0x9A,TYA=0x98).items(): OPS[m]=dict(imp=c)

class Undef(Exception): pass
def evaluate(s,sym,strict):
    toks=re.findall(r"\$[0-9A-Fa-f]+|%[01]+|\d+|'.'|[A-Za-z_][A-Za-z0-9_]*|>>|<<|[-+*/<>()~]",s)
    pos=[0]
    def peek(): return toks[pos[0]] if pos[0]<len(toks) else None
    def nxt(): t=toks[pos[0]]; pos[0]+=1; return t
    def prim():
        t=nxt()
        if t=='(':
            v=shift(); assert nxt()==')'; return v
        if t=='<': return prim()&0xFF
        if t=='>': return (prim()>>8)&0xFF
        if t=='-': return -prim()
        if t.startswith('$'): return int(t[1:],16)
        if t.startswith("'"): return ord(t[1])
        if t[0].isdigit(): return int(t)
        if t in sym: return sym[t]
        if strict: raise KeyError(t)
        raise Undef(t)
    def mul():
        v=prim()
        while peek() in ('*','/'):
            o=nxt(); w=prim(); v=v*w if o=='*' else v//w
        return v
    def add():
        v=mul()
        while peek() in ('+','-'):
            o=nxt(); w=mul(); v=v+w if o=='+' else v-w
        return v
    def shift():
        v=add()
        while peek() in ('>>','<<'):
            o=nxt(); w=add(); v=v>>w if o=='>>' else v<<w
        return v
    v=shift(); assert pos[0]==len(toks),(s,toks)
    return v

def assemble(src):
    lines=open(src).read().splitlines()
    sym={}
    for p in (1,2):
        pc=0; mem={}; strict=(p==2)
        for ln in lines:
            code=re.sub(r';.*','',ln).rstrip()
            if not code.strip(): continue
            m=re.match(r'^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$',code.strip())
            if m:
                sym[m.group(1)]=evaluate(m.group(2),sym,True); continue
            m=re.match(r'^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$',code.strip())
            if m:
                if p==1: sym[m.group(1)]=pc
                else: assert sym[m.group(1)]==pc,(m.group(1),hex(pc),hex(sym[m.group(1)]))
                code=m.group(2)
            code=code.strip()
            if not code: continue
            parts=code.split(None,1); mn=parts[0]; opnd=parts[1].strip() if len(parts)>1 else ''
            if mn=='.org': pc=evaluate(opnd,sym,True); continue
            if mn=='.export': continue
            if mn=='.byte':
                for e in opnd.split(','):
                    try: v=evaluate(e.strip(),sym,strict)
                    except Undef: v=0
                    mem[pc]=v&0xFF; pc+=1
                continue
            mn=mn.upper(); d=OPS[mn]
            def val(e):
                try: return evaluate(e,sym,strict),True
                except Undef: return 0,False
            if not opnd:
                mode='imp' if 'imp' in d else 'acc'; out=[d[mode]]
            elif opnd.startswith('#'):
                v,_=val(opnd[1:]); out=[d['imm'],v&0xFF]
            elif 'rel' in d:
                v,k=val(opnd); off=(v-(pc+2)) if k else 0
                if strict: assert -128<=off<=127,(ln,off)
                out=[d['rel'],off&0xFF]
            else:
                force= opnd.startswith('a:')
                if force: opnd=opnd[2:]
                mi=re.match(r'^\((.*)\),\s*[Yy]$',opnd); mx=re.match(r'^\((.*),\s*[Xx]\)$',opnd)
                if mi: v,_=val(mi.group(1)); out=[d['indy'],v&0xFF]
                elif mx: v,_=val(mx.group(1)); out=[d['indx'],v&0xFF]
                elif mn=='JMP' and opnd.startswith('(') and opnd.endswith(')'):
                    v,_=val(opnd[1:-1]); out=[d['ind'],v&0xFF,v>>8]
                else:
                    idx=''
                    mm=re.match(r'^(.*),\s*([XYxy])$',opnd)
                    if mm: opnd,idx=mm.group(1),mm.group(2).lower()
                    v,k=val(opnd)
                    zpm={'':'zp','x':'zpx','y':'zpy'}[idx]; abm={'':'abs','x':'absx','y':'absy'}[idx]
                    if k and v<256 and not force and zpm in d: out=[d[zpm],v]
                    else: out=[d[abm],v&0xFF,(v>>8)&0xFF]
            for b in out: mem[pc]=b; pc+=1
    return mem,sym
if __name__=='__main__':
    mem,sym=assemble(sys.argv[1])
    lo,hi=min(mem),max(mem)
    print(f'{len(mem)} bytes, ${lo:04X}-${hi:04X}')
    if len(sys.argv)>2:
        open(sys.argv[2],'wb').write(bytes(mem.get(a,0) for a in range(lo,hi+1)))
