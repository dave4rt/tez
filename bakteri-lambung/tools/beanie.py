# python tools/beanie.py <photo> x0 y0 x1 y1  px0 py0 px1 py1   -> public/knit.png + pom.png from the real hat (boxes in photo pixels: knit area, pompom area)
import sys, numpy as np
from PIL import Image, ImageFilter
im=Image.open(sys.argv[1]).convert("RGB"); b=list(map(int,sys.argv[2:10]))
def patch(box,w,h,gain):
    q=im.crop(box); a=np.asarray(q,float); low=np.asarray(q.filter(ImageFilter.GaussianBlur(14)),float); m=a.mean((0,1)); d=np.clip((a-low)*gain+m,0,255) # drop the photo's own light, keep the yarn
    return np.asarray(Image.fromarray(d.astype("uint8")).resize((w,h),Image.LANCZOS),float),m
k,m=patch(b[:4],64,48,1.5); k=np.hstack([k,k[:,::-1]]); k=np.vstack([k,k[::-1]]); x=np.arange(128); rib=.80+.30*abs(np.sin(np.pi*x/8))**.7
k=np.clip(k*rib[None,:,None]*1.06,0,255); Image.fromarray(k.astype("uint8")).save("public/knit.png")
p,_=patch(b[4:],64,32,1.7); p=np.vstack([p,p[::-1]]); p=(p-p.mean())*.55+118; Image.fromarray(np.clip(p,0,255).astype("uint8")).save("public/pom.png"); print("knit colour",m.round())
