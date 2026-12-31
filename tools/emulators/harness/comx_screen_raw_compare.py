"""Raw-page comparison of the Emma screens (results/Cnnn.png) with the page memory of the internal emulator (no colour-hiding rule). Owner: Emulatori. INFERRED.
Usage, from the project folder: python tools/emulators/harness/comx_screen_raw_compare.py B08-coverage B10-retests ... (needs SCREEN_<block>.jsonl from tools/testsuite/comx_screen_compare.py run). Read only."""
import sys,json,os
sys.path.insert(0,'tools/testsuite'); sys.path.insert(0,'tools/emulators')
import comx_screen_compare as S
table=json.load(open(S.GL))
def raw_text(rec):
    rows=[]
    for e in S.emu_rows(rec):
        rows.append("".join(chr(c & 0x7F) if 32 <= (c & 0x7F) < 127 else ("." if (c & 0x7F) else " ") for c in e).rstrip())
    return rows
for blk in sys.argv[1:]:
    same=0; bad=[]
    for l in open(os.path.join(S.OUT,'SCREEN_%s.jsonl'%blk)):
        rec=json.loads(l)
        cells=S.png_cells(os.path.join(S.PASTE,blk,'results',rec['case']+'.png'))
        if cells is None: continue
        ea=S.decode(cells,table); em=raw_text(rec)
        best=None
        for rot in range(24):
            n,a,b=S.suffix_match(ea,[em[(r+rot)%24] for r in range(24)])
            if best is None or n>best[0]: best=(n,a,b)
        n,a,b=best
        if n>=len(a)-3: same+=1
        else: bad.append((rec['case'],n,len(a),a[-1-n] if n<len(a) else '',b[-1-n] if n<len(b) else ''))
    print(blk,'same',same,'diff',len(bad))
    for x in bad: print('  ',x)
