import sys,os
from PIL import Image, ImageDraw
blk,ids,out=sys.argv[1],sys.argv[2].split(","),sys.argv[3]
S=1.6;cols=3
ims=[]
for i in ids:
    p="paste/box/%s/results/%s.png"%(blk,i)
    im=Image.open(p).convert("RGB") if os.path.exists(p) else Image.new("RGB",(244,220),(80,0,0))
    im=im.resize((int(im.width*S),int(im.height*S)),Image.NEAREST)
    ims.append((i,im))
w=max(i.width for _,i in ims)+4;h=max(i.height for _,i in ims)+18
rows=(len(ims)+cols-1)//cols
sh=Image.new("RGB",(w*cols,h*rows),(40,40,40));d=ImageDraw.Draw(sh)
for k,(i,im) in enumerate(ims):
    x=(k%cols)*w;y=(k//cols)*h
    d.text((x+2,y+2),i,fill=(255,255,0));sh.paste(im,(x+2,y+16))
sh.save(out)
