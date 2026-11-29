import sys
from dis8080 import op
import os
# usage: python3 mklst.py "BASIC Ver 1-0.tap" BASIC_Ver_1-0.lst
_t=open(sys.argv[1],'rb').read(); _i=_t.index(0x6A)  # leader NULs, sync 6AH, raw image from 0000H
m=_t[_i+1:]; N=len(m)
OUT=sys.argv[2]; HDR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'header.txt')
w=lambda a:m[a]|m[a+1]<<8
KW=[]; a=0x60
while m[a]:
    s=''
    while True:
        c=m[a]; a+=1; s+=chr(c&0x7f)
        if c&0x80: break
    KW.append(s)
FUN=KW[33:43]; STM=KW[0:21]
names={0x0000:'START',0x0216:'READY',0x0222:'MAIN',0x04AC:'NEWSTT',0x0503:'SKIPST',0x01E5:'ERROR',0x0008:'RST1_SYNCHK',0x0010:'RST2_CHRGET',0x0018:'RST3_OUTCHR',0x0020:'RST4_CPHLDE',
 0x0030:'RST6_FPOP',0x0038:'RST7_PUSHM',0x0042:'RST7_RETJMP',0x004B:'USRVEC',0x107E:'COLDST',0x0561:'SNERR',
 0x01A8:'ECHO',0x03D4:'OUTCHR',0x03F1:'INCHR',0x0386:'INLIN',0x03CA:'STROUT',
 0x0990:'MEMCHK',0x0C32:'FNEG',0x0BAD:'NORMAL',0x0C09:'MOVFM',0x0BFB:'MOVMF',0x0D85:'POLY',0x0B88:'FSIGN'}
RAM={0x0159:'BUF',0x01BD:'TTYCOL',0x01BE:'DIMFLG',0x01BF:'RDFLG',0x01C0:'LINPTR',0x01C4:'CURLIN',0x01C6:'MEMTOP',0x01C8:'TXTTAB',
 0x01CA:'VARTAB',0x01CC:'ARYTAB',0x01CE:'STREND',0x01D0:'DATPTR',0x01D2:'FAC',0x01D6:'FACEXT'}
names.update(RAM)
RAMW={0x01C0:'pointer to current/located program line',0x01C2:'saved text pointer during expression evaluation',
 0x01C4:'current line number (0 = direct mode)',0x01C6:'top of memory = initial stack pointer (MEMSIZ answer)',
 0x01C8:'start of program text (here 117FH: SIN-COS-ATN kept)',0x01CA:'end of program = start of simple variables',
 0x01CC:'start of arrays',0x01CE:'end of arrays = start of free memory',0x01D0:'DATA pointer (RESTORE sets it to TXTTAB)'}
RAMB={0x01BD:(1,'terminal column (line break at 70)'),0x01BE:(1,'DIM flag (FFH while executing DIM)'),0x01BF:(1,'00H = INPUT, FFH = READ'),
 0x01D2:(4,'floating-point accumulator: exponent, mantissa (3 bytes)'),0x01D6:(1,'FAC extension / rounding byte')}
ops=['+','-','*','/','^']; opn=['FADD','FSUB','FMUL','FDIV','FPOWER']
for i in range(5): names.setdefault(w(0x52+3*i),opn[i])
tab=[w(0xEB+2*i) for i in range(31)]
for i,t in enumerate(tab[:10]):
    if t!=0x004B: names.setdefault(t,'FN_'+FUN[i])
for i,t in enumerate(tab[10:]): names.setdefault(t,'ST_'+STM[i].rstrip('('))
kind=[None]*N; refs=set(names)
def trace(seeds):
    work=list(seeds)
    while work:
        a=work.pop()
        while 0<=a<N and kind[a] is None:
            o=m[a]; f,l,k=op(o); kind[a]='op'
            for j in range(1,l): kind[a+j]='arg'
            nxt=a+l
            if k in('jmp','jcc','call','ccc'):
                t=w(a+1); refs.add(t); work.append(t)
            if k=='rst':
                n=(o>>3)&7
                if n==1: kind[nxt]='inl1'; nxt+=1
                elif n==6: kind[nxt]='inl6'; kind[nxt+1]='arg'; t=w(nxt); refs.add(t); work.append(t); nxt+=2
            if k in('jmp','ret','pchl'): break
            a=nxt
trace([0,8,0x10,0x18,0x20,0x30,0x38]+tab+[w(0x52+3*i) for i in range(5)])
unref=[0x0507,0x080D]
trace(unref)
SMC={0x0042:'operand rewritten by RST 7 (return address); tape value is a leftover',
 0x09A9:'operand rewritten at 099EH (return address); tape value is a leftover',
 0x09B8:'operand rewritten at 09ADH (return address); tape value is a leftover',
 0x09C5:'operand rewritten at 09BCH (return address); tape value is a leftover',
 0x0ACE:'opcode rewritten at 0AC9H: 8EH=ADC M or 9EH=SBB M',
 0x0E32:'inline word rewritten at 0E2BH (FMUL or FDIV)'}
ERRS={0x0561:'1 SN',0x05D4:'2 RG',0x0734:'3 OD',0x0870:'4 FC',0x01E3:'5 OV',0x04C8:'6 OC (stack hit sentinel)',
 0x0998:'6 OC',0x05B8:'7 US',0x0936:'8 BS',0x075E:'9 FN',0x092D:'10 DD',0x0A79:'11 /0',0x074C:'12 NF',0x0584:'13 NP'}
lab=lambda t: names.get(t) or ('L%04X'%t)
def tok(i): return 0x80+2*i
out=[]
P=out.append
P(open(HDR).read())
FPREG={0x09C8:(3,['10','1/LN(10) = 0.4342945','LN(2) = 0.6931472']),
 0x0B84:(1,['work value (FPOWER), runtime']),
 0x0CEE:(7,['-0.5','1','SQR(2)','SQR(0.5)','LOG series coeff.','LOG series coeff.','2/LN(2)']),
 0x0D61:(9,['2^n, exponent byte rewritten by EXP (STA 0D61H)']+['EXP polynomial coeff.']*8),
 0x0DDA:(3,['RND multiplier','RND addend','RND seed, rewritten at run time']),
 0x0F81:(3,['0.5','100000','print range limit']),
 0x0FF5:(8,['PI/2','2*PI','0.25']+['SIN polynomial coeff.']*5),
 0x105A:(9,['ATN polynomial coeff.']*9)}
def fpv(b):
    e=b[0]-256 if b[0]>127 else b[0]
    M=(b[1]<<16)|(b[2]<<8)|b[3]
    if M&0x800000: M-=1<<24
    return M/2**23*2**e
DATANOTE={0x09C8:'floating-point constants (format: exponent byte, 24-bit two\'s complement mantissa, big-endian)',0x0B83:'FPOWER work bytes (rewritten at run time; tape values are leftovers)',
 0x0CEE:'LOG constants',0x0D61:'EXP constants',
 0x0DDA:'RND constants and seed',0x0F81:'number printing constants; then powers of ten as 24-bit integers',
 0x0FF5:'SIN/COS constants',0x105A:'ATN polynomial coefficients',
 0x01B4:'RAM work area - values as saved on tape (a snapshot, not initial values)',0x0003:'unused',0x10F8:'cold-start messages and work bytes'}
def line(a,b,txt,cmt=''):
    lb=(lab(a)+':') if (a in refs or a in names) else ''
    s='%04X %06o  %-24s %-14s%s'%(a,a,b.hex(' ').upper(),lb,txt)
    if cmt: s='%-75s ; %s'%(s,cmt)
    P(s)
def dbrun(a,e):
    while a<e:
        n=min(8,e-a)
        for t in range(a+1,a+n):
            if t in refs: n=t-a; break
        b=m[a:a+n]
        txt='DB    '+','.join('%02XH'%x for x in b)
        asc=''.join(chr(x&0x7f) if 32<=(x&0x7f)<127 else '.' for x in b)
        line(a,b,txt,"'"+asc+"'"); a+=n
a=0
while a<N:
    if a in DATANOTE: P(';'); P('; ---- %s'%DATANOTE[a])
    if a==0x0507: P('; ---- dead code: never reached (duplicate JMP after 0503H)')
    if a==0x080D: P('; ---- reached through the return address 080DH pushed at 07B9H')
    if a in FPREG:
        n,cm=FPREG[a]
        for i in range(n):
            b=m[a:a+4]
            line(a,b,'DB    '+','.join('%02XH'%x for x in b),('%.8g'%fpv(b))+('' if cm[i]==('%.8g'%fpv(b)) else '  '+cm[i])); a+=4
        if a==0x0F8D:
            for v in range(6):
                b=m[a:a+3]; line(a,b,'DB    '+','.join('%02XH'%x for x in b),'%d'%int.from_bytes(b,'big')); a+=3
        continue
    if a in RAMW:
        line(a,m[a:a+2],'DW    %04XH'%w(a),RAMW[a]); a+=2; continue
    if a in RAMB:
        n,c=RAMB[a]; b=m[a:a+n]; line(a,b,'DB    '+','.join('%02XH'%x for x in b),c); a+=n; continue
    if a==0x0B83:
        line(a,m[a:a+1],'DB    %02XH'%m[a],'exponent work byte, rewritten at 0B3FH'); a+=1; continue
    if a==0x004E:
        P(';'); P('; ---- relational operator codes and arithmetic operator table (precedence byte, routine)')
        line(a,m[a:a+3],'DB    01H,02H,04H','codes for < = > (bit mask)'); a+=3
        for i in range(5):
            line(a,m[a:a+3],'DB    %02XH'%m[a]+'\n%-28sDW    %s'%('',lab(w(a+1))),"'%s'  precedence %02XH"%(ops[i],m[a])); a+=3
        continue
    if a==0x0060:
        P(';'); P('; ---- reserved word table (last char has bit 7 set); token = 80H + 2*index')
        for i,k in enumerate(KW):
            l=len(k); b=m[a:a+l]
            line(a,b,"DB    '%s',%s"%(k[:-1],"'%s'+80H"%k[-1]) if l>1 else "DB    '%s'+80H"%k,'token %02XH'%tok(i)); a+=l
        line(a,m[a:a+1],'DB    00H','end of table'); a+=1
        P(';'); P('; ---- function dispatch table (SGN..ATN)')
        for i in range(10): line(a,m[a:a+2],'DW    %s'%lab(w(a)),FUN[i]); a+=2
        P(';'); P('; ---- statement dispatch table (END..SCRATCH)')
        for i in range(21): line(a,m[a:a+2],'DW    %s'%lab(w(a)),STM[i]); a+=2
        P(';'); P('; ---- messages and error codes')
        continue
    k=kind[a]
    if k=='op':
        f,l,kk=op(m[a]); b=m[a:a+l]
        t=f.format(w=lab(w(a+1)) if l==3 else '',b='%02XH'%b[1] if l==2 else '',o='%02XH'%m[a])
        mn,_,arg=t.partition(' ')
        cmt=''
        if l==3 and kk is None and mn in('LXI','LHLD','SHLD','LDA','STA'):
            v=w(a+1); arg=arg.replace(lab(v),'%04XH'%v) if v not in names else arg
        if l==3 and mn in('LXI','LHLD','SHLD','LDA','STA') and (w(a+1)-1) in RAM and w(a+1)-1 in(0x01D2,): arg=arg.replace('%04XH'%w(a+1),'FAC+1')
        cmt=SMC.get(a,'')
        if mn=='MVI' and arg.startswith('E,') and a in ERRS: cmt='error %s'%ERRS[a]
        if mn=='RST' and not cmt: cmt={'1':'syntax check','2':'get next char','3':'output char','4':'compare HL,DE','6':'FP op, inline routine','7':'push (HL)'}.get(arg,'')
        line(a,b,'%-6s%s'%(mn,arg),cmt); a+=l
    elif k=='inl1':
        c=m[a]
        if c>=0x80 and (c-0x80)%2==0 and (c-0x80)//2<len(KW): d="token '%s'"%KW[(c-0x80)//2]
        else: d="'%s'"%chr(c)
        line(a,m[a:a+1],'DB    %02XH'%c,'inline: expected '+d); a+=1
    elif k=='inl6':
        line(a,m[a:a+2],'DW    %s'%lab(w(a)),'inline: routine for RST 6'); a+=2
    else:
        e=a
        while e<N and kind[e] is None and (e==a or (e not in DATANOTE and e not in RAMW and e not in RAMB and e not in FPREG and e not in (0x004E,0x0060,0x0B83))): e+=1
        dbrun(a,e); a=e
P(';'); P('           END   START')
open(OUT,'w').write('\n'.join(out)+'\n')
print(len(out),'lines;', sum(1 for x in kind if x),'bytes as code')
import re
L=open(OUT).read().split('\n')
for i,s in enumerate(L):
    if re.match(r'^[0-9A-F]{4} ',s):
        code,sep,c=s.partition(' ; ')
        head,body=code[:38],code[38:]
        body=re.sub(r'(?<![0-9A-Za-z_])([A-F][0-9A-F]{1,3}H)\b',r'0\1',body)
        L[i]=head+body+sep+c
open(OUT,'w').write('\n'.join(L))
