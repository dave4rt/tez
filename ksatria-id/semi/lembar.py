import sys,glob
from PIL import Image,ImageDraw
pre,out,cols,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); F=sys.argv[5].split(",") if len(sys.argv)>5 else None
fs=[f"{pre}{int(x):04d}.png" for x in F] if F else sorted(glob.glob(pre+"*.png")); h=w*16//9; S=Image.new("RGB",(cols*w,-(-len(fs)//cols)*h))
for i,f in enumerate(fs):
    a=Image.open(f).convert("RGB").resize((w,h),Image.LANCZOS); ImageDraw.Draw(a).text((4,2),f[-8:-4],fill="white"); S.paste(a,(i%cols*w,i//cols*h))
S.save(out,quality=90)
