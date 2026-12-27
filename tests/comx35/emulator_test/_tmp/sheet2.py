import sys,os
from PIL import Image, ImageDraw
blk,a,b,per,outp=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]
S=1.5;cols=3
ids=a.split(",") if "," in a else ["C%d"%n for n in range(int(a),int(b)+1)]
for g in range(0,len(ids),per):
    ims=[]
    for i in ids[g:g+per]:
        p="paste/box/%s/results/%s.png"%(blk,i)
        if not os.path.exists(p): im=Image.new("RGB",(244,40),(80,0,0))
        else:
            im=Image.open(p).convert("RGB")
            px=im.load();last=0
            for y in range(im.height):
                if any(sum(px[x,y])>120 for x in range(im.width)): last=y
            im=im.crop((0,0,im.width,min(im.height,last+6)))
        im=im.resize((int(im.width*S),int(im.height*S)),Image.NEAREST)
        ims.append((i,im))
    w=max(i.width for _,i in ims)+4
    rows=[ims[r:r+cols] for r in range(0,len(ims),cols)]
    hs=[max(i.height for _,i in r)+16 for r in rows]
    sh=Image.new("RGB",(w*cols,sum(hs)),(40,40,40));d=ImageDraw.Draw(sh);y=0
    for r,h in zip(rows,hs):
        for k,(i,im) in enumerate(r):
            d.text((k*w+2,y+2),i,fill=(255,255,0));sh.paste(im,(k*w+2,y+14))
        y+=h
    sh.save("%s_%d.png"%(outp,g//per))
    print(g//per,sh.size)
