import sys
R=['B','C','D','E','H','L','M','A']; RP=['B','D','H','SP']; RPP=['B','D','H','PSW']
CC=['NZ','Z','NC','C','PO','PE','P','M']
ALU=['ADD','ADC','SUB','SBB','ANA','XRA','ORA','CMP']; ALUI=['ADI','ACI','SUI','SBI','ANI','XRI','ORI','CPI']
def op(o):
    # returns (fmt,len,kind) kind: None, 'jmp','call','ret','jcc','ccc','rcc','rst','pchl'
    if o==0x76: return ('HLT',1,'ret')
    if 0x40<=o<0x80: return ('MOV %s,%s'%(R[(o>>3)&7],R[o&7]),1,None)
    if 0x80<=o<0xC0: return ('%s %s'%(ALU[(o>>3)&7],R[o&7]),1,None)
    t={0x00:('NOP',1),0x07:('RLC',1),0x0F:('RRC',1),0x17:('RAL',1),0x1F:('RAR',1),0x27:('DAA',1),0x2F:('CMA',1),
       0x37:('STC',1),0x3F:('CMC',1),0x22:('SHLD {w}',3),0x2A:('LHLD {w}',3),0x32:('STA {w}',3),0x3A:('LDA {w}',3),
       0x02:('STAX B',1),0x12:('STAX D',1),0x0A:('LDAX B',1),0x1A:('LDAX D',1),0xC3:('JMP {w}',3),0xCD:('CALL {w}',3),
       0xC9:('RET',1),0xE3:('XTHL',1),0xE9:('PCHL',1),0xEB:('XCHG',1),0xF9:('SPHL',1),0xF3:('DI',1),0xFB:('EI',1),
       0xD3:('OUT {b}',2),0xDB:('IN {b}',2)}
    if o in t:
        f,l=t[o]; k={0xC3:'jmp',0xCD:'call',0xC9:'ret',0xE9:'pchl'}.get(o); return (f,l,k)
    hi=o>>6; mid=(o>>3)&7; lo=o&7
    if hi==0:
        if lo==1: return ('LXI %s,{w}'%RP[mid>>1],3,None) if mid%2==0 else ('DAD %s'%RP[mid>>1],1,None)
        if lo==3: return ('INX %s'%RP[mid>>1],1,None) if mid%2==0 else ('DCX %s'%RP[mid>>1],1,None)
        if lo==4: return ('INR %s'%R[mid],1,None)
        if lo==5: return ('DCR %s'%R[mid],1,None)
        if lo==6: return ('MVI %s,{b}'%R[mid],2,None)
    if hi==3:
        if lo==0: return ('R%s'%CC[mid],1,'rcc')
        if lo==2: return ('J%s {w}'%CC[mid],3,'jcc')
        if lo==4: return ('C%s {w}'%CC[mid],3,'ccc')
        if lo==6: return ('%s {b}'%ALUI[mid],2,None)
        if lo==7: return ('RST %d'%mid,1,'rst')
        if lo==1 and mid%2==0: return ('POP %s'%RPP[mid>>1],1,None)
        if lo==5 and mid%2==0: return ('PUSH %s'%RPP[mid>>1],1,None)
    return ('DB {o}',1,None)   # undocumented
