import csv,os,sys,hashlib,time
resf,idxf=sys.argv[1],sys.argv[2]
res={}
for l in open(resf,encoding="utf-8"):
    l=l.rstrip("\n")
    if "|" in l:
        k,v=l.split("|",1);res[k]=v
idx={}
for l in open(idxf,encoding="utf-8"):
    c,e,*_=l.split("|");idx[c]=e[2:]
p="data/sources/comx35/coverage_examples.csv"
h0=hashlib.md5(open(p,"rb").read()).hexdigest()
rows=list(csv.DictReader(open(p,encoding="utf-8",newline="")))
f=list(rows[0].keys());n=0
byid={r["example_id"]:r for r in rows}
for c,e in idx.items():
    if c in res and e in byid:
        r=byid[e]
        if r["emma_result"]: continue
        r["emma_result"]=res[c]+(" Case %s."%c)
        r["evidence_to_set"]=sys.argv[3] if len(sys.argv)>3 else "TESTED"
        n+=1
h1=hashlib.md5(open(p,"rb").read()).hexdigest()
assert h0==h1,"file changed while editing"
with open(p+".new","w",encoding="utf-8",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=f,lineterminator="\n");w.writeheader();w.writerows(rows)
os.replace(p+".new",p)
print(n,hashlib.md5(open(p,"rb").read()).hexdigest())
