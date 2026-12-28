# real animal photo -> low-resolution face, blink, wide eyes and a tile of its own fur.  python3 tools/animal.py
# per animal: photo, half width / height of the head in m, eye height in the head, pixels: eyes, eye radius; fur crop; output width
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
A={"kucing":dict(eyes=[(421,367),(688,375)],r=(46,37),rx=.094,ry=.088,ey=.01,fur=(430,120,650,300),W=54,con=.9,warm=(1.08,1.0,.9),coat=(134,118,100)),
   "harimau":dict(eyes=[(569,743),(773,751)],r=(27,21),rx=.092,ry=.108,ey=.022,fur=(545,118,725,250),W=54,con=1.15,warm=(1.03,1.0,.96),coat=(206,146,84))}
def coarse(im,W,H):
    q=np.asarray(im.resize((W,H),Image.BOX),float); m=np.asarray(im.resize((W,H),Image.BOX).filter(ImageFilter.BoxBlur(1)),float); return Image.fromarray((np.round(np.clip(q+.8*(q-m),0,255)/8)*8).clip(0,255).astype("uint8"))
for n,a in A.items():
    im=Image.open(f"foto/{n}.jpg").convert("RGB"); im=Image.fromarray((np.asarray(im,float)*a["warm"]).clip(0,255).astype("uint8")); I=np.asarray(im,float); e=np.array(a["eyes"],float); k=np.hypot(*(e[1]-e[0]))/.072; c=e.mean(0); ang=np.arctan2(e[1][1]-e[0][1],e[1][0]-e[0][0]); H,W=I.shape[:2]
    Y,X=np.mgrid[0:H,0:W].astype(float)
    def samp(x,y): return I[np.clip(y.round().astype(int),0,H-1),np.clip(x.round().astype(int),0,W-1)]
    rx,ry=a["r"]; ver={"":I.copy()}
    sh=I.copy()
    for q in e:                                             # blink: the fur above the eye comes down, one dark curved line
        d=((X-q[0])/(rx*1.25))**2+((Y-q[1])/(ry*1.3))**2; m=np.clip((1.05-d)*3,0,1)[...,None]; up=samp(X,q[1]-ry*1.9+(Y-q[1])*.45); sh=sh*(1-m)+up*m
        ln=np.abs(Y-(q[1]+ry*.35-ry*.55*((X-q[0])/rx)**2)); m=(np.clip(1.4-ln/(ry*.13),0,1)*(np.abs(X-q[0])<rx*1.02))[...,None]*.85; sh=sh*(1-m)+np.array([32,24,20])*m
    ver["_blink"]=sh
    wd=I.copy()
    for q in e:                                             # wide: his own eyes, opened further, big round pupils as real cats have in panic
        dx,dy=X-q[0],Y-q[1]; d=np.sqrt((dx/(rx*1.9))**2+(dy/(ry*2.2))**2); g=np.where(d<1,1-(1-1/1.42)*np.clip(1-d**2,0,1)**1.2,1); gy=np.where(d<1,1-(1-1/1.8)*np.clip(1-d**2,0,1)**1.2,1); m=(d<1)[...,None]; wd=np.where(m,samp(q[0]+dx*g,q[1]+dy*gy),wd)
        p=np.clip((1-np.sqrt((dx/(rx*.62))**2+(dy/(ry*.95))**2))*9,0,1)[...,None]; wd=wd*(1-p)+np.array([10,9,10])*p; s=np.clip((1-np.hypot(dx+rx*.22,dy+ry*.4)/(rx*.17))*6,0,1)[...,None]; wd=wd*(1-s)+245*s
    ver["_wide"]=wd
    oW=a["W"]; oH=round(oW*a["ry"]/a["rx"]); big=oW*6; v,u=np.mgrid[0:round(big*a["ry"]/a["rx"]),0:big].astype(float); hx=(u/big*2-1)*a["rx"]; hy=(1-v/v.shape[0]*2)*a["ry"]; dx,dy=hx*k,-(hy-a["ey"])*k; px=c[0]+dx*np.cos(ang)-dy*np.sin(ang); py=c[1]+dx*np.sin(ang)+dy*np.cos(ang)
    for t,q in ver.items():
        I0=I; I=q; f=samp(px,py); I=I0
        coarse(Image.fromarray(f.clip(0,255).astype("uint8")),oW,oH).save(f"public/{n}{t}.png")
    # coat: a piece of the same animal, made seamless by blending its own shifted copy over the edges, brought to the colour of the face
    N=128; f=np.asarray(im.crop(a["fur"]).resize((N,N),Image.LANCZOS),float); lo=np.asarray(Image.fromarray(f.astype("uint8")).filter(ImageFilter.GaussianBlur(40)),float); f=f-lo+lo.mean((0,1)); s=np.roll(f,(N//2,N//2),(0,1)); d=np.minimum(np.arange(N),N-1-np.arange(N))/(N/2); m=np.clip((np.minimum.outer(d,d)-.1)*3.2,0,1)[...,None]; g=f*m+s*(1-m)
    ring=samp(px,py); q=(np.hypot(hx/a["rx"],hy/a["ry"])<.96)&(np.hypot(hx/a["rx"],hy/a["ry"])>.7)&(hy>-.01); tone=np.median(ring[q],0); g=(g-g.mean((0,1)))*a["con"]+np.array(a["coat"],float); coarse(Image.fromarray(g.clip(0,255).astype("uint8")),40,40).save(f"public/{n}_fur.png"); print(n,"coat",tone.round())
S=Image.new("RGB",(4*300,600))
for j,n in enumerate(A):
    for i,t in enumerate(("","_blink","_wide","_fur")): S.paste(Image.open(f"public/{n}{t}.png").convert("RGB").resize((290,290),Image.NEAREST),(i*300,j*300))
S.save("out/animals.png")
