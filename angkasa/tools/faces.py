# photos -> one shared cylindrical face atlas (angle x height) so expressions swap by changing a texture
# python3 tools/faces.py <photo folder>  -> foto/wajah/*.png; then tools/muka_foto.py (grin, gape, finer shock) and tools/muka.py (public/face_*.jpg, what the film loads)
#   (edit P: file prefix + landmarks per photo)
import numpy as np, glob, os, sys
from PIL import Image
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A0=os.environ.get("ASSETS",HERE+"/assets"); U=sys.argv[1].rstrip("/")+"/"; OUT=HERE+"/foto/wajah/"; W,H=256,192; AMAX=110; Z0,Z1=1.38,1.64
# landmark coordinates were read at 1125 px width: eyes (screen left, right), nose tip, chin, face half widths in half-eye-distances
P={"neutral":("042f2279",(437,912),(725,918),(575,1085),(575,1447),2.02,1.95),"shock":("298d61bd",(445,873),(733,868),(590,1035),(600,1462),2.0,1.86),
"angry":("4be28e63",(438,1062),(711,1052),(572,1225),(573,1570),1.95,1.98),"bored":("0892dfc9",(462,995),(738,982),(598,1155),(610,1502),2.04,2.04),
"sulk":("548fbfaa",(445,1013),(755,988),(605,1165),(622,1565),1.93,2.12),"side":("2ef65d24",(497,1040),(768,1035),(612,1175),(625,1537),1.62,2.40)}
ze,zn,zc=1.521,1.485,1.414
z=Z1-(np.arange(H)+.5)/H*(Z1-Z0); a=((np.arange(W)+.5)/W*2-1)*AMAX; A,Z=np.meshgrid(a,z); Zr=Z.copy()
# x on the head, seen from the front, in half eye distances, MEASURED on the mesh (user: eyes were pulled to the side): true size up to the outer corner of the eye (24 deg), only temples and cheeks are stretched to the wider head
EYE=1.07 # > 1 makes the eyes smaller (sampled as if seen through a soft lens around each eye)
def lens(e):
    r2=np.minimum(((abs(A)-15)/15)**2+((Zr-ze)/.017)**2,1); g=1+(e-1)*(1-r2)**1.5; A1=np.sign(A)*(15+(abs(A)-15)*g); return np.interp(abs(A1),[0,5,10,15,20,24,30,40,60,72,110],[0,.33,.68,1,1.34,1.56,1.70,1.83,1.94,1.99,2.05]),ze+(Zr-ze)*g
narrow=np.interp(Zr,[1.40,1.414,1.43,1.46,1.485,1.55,1.60],[.45,.52,.72,.89,.98,.98,.86]) # jaw and temples are narrower than the cheekbones
res={}; tone=None
for n,(f,l,r,no,c,eL,eR) in P.items():
    xs,Z=lens(EYE)
    im=Image.open(glob.glob(U+f+"*")[0]).convert("RGB"); K=im.width/1125; l,r,no,c=[np.array(q,float)*K for q in (l,r,no,c)]
    m=(l+r)/2; E=np.linalg.norm(r-l)/2; ux=(r-l)/(2*E); s=E/72; im=im.resize((round(im.width/s),round(im.height/s)),Image.BOX); I=np.asarray(im,float) # ~72 px half-eye distance -> area-averaged source
    uy=np.array([-ux[1],ux[0]]); dn,dc=(no-m)@uy,(c-m)@uy
    y=np.interp(-Z,[-Z1,-ze,-zn,-zc,-Z0],[-(Z1-ze)/.0295*E,0,dn,dc,dc+(zc-Z0)/.0295*E])
    cx=np.interp(y,[0,dn,dc],[0,(no-m)@ux,(c-m)@ux])*(1-np.clip((xs-1)/1,0,1))  # follow a tilted / turned face
    e=np.where(A<0,eL,eR)/2; out=np.where(xs>1,1+(xs-1)*np.maximum(e*narrow*2-1,-.4),xs*np.minimum(1,.4+.6*narrow/.7)); x=np.sign(A)*out*E+cx
    px=(m[0]+x*ux[0]+y*uy[0])/s; py=(m[1]+x*ux[1]+y*uy[1])/s
    q=I[np.clip(py.astype(int),0,I.shape[0]-1),np.clip(px.astype(int),0,I.shape[1]-1)]
    ck=((abs(abs(A)-24)<9)&(abs(Z-1.478)<.012))|((abs(A)<18)&(abs(Z-1.565)<.01)); t=np.median(q[ck],0)
    if tone is None: tone=t
    q=q*(tone/t)
    res[n]=q
# ONE SKIN FOR ALL (user's rule: the face must not change colour when the expression changes). Every photo has its own light, so:
# 1. take the soft light and skin tone of each photo out (blur over bare skin only) and put the same one in; 2. let an expression change only eyes + brows and mouth, everything else is the skin of BASE.
# BASE: the resting face. All photos must come from ONE camera and ONE light (user's rule: the old photo with the real beanie had another camera and light and was thrown out).
BASE="neutral"; res["flat"]=res[BASE]
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def blur(x,s):
    r=int(3*s); g=np.exp(-.5*(np.arange(-r,r+1)/s)**2); g/=g.sum(); x=np.pad(x,((r,r),(r,r))+((0,0),)*(x.ndim-2),mode="edge")
    x=np.apply_along_axis(lambda v:np.convolve(v,g,"valid"),0,x); return np.apply_along_axis(lambda v:np.convolve(v,g,"valid"),1,x)
top=np.interp(abs(A),[0,15,30,45,60,80],[1.583,1.578,1.565,1.548,1.53,1.49])                        # below the hairline
lim=np.interp(Zr,[1.41,1.425,1.45,1.475,1.50],[26,38,56,70,80]); face=np.clip((lim-abs(A))/16,0,1)*ss(Zr,1.402,1.418)
skin=(abs(A)<lim-12)&(Zr<top)&(Zr>1.418)&~((abs(A)<42)&(Zr>1.505)&(Zr<1.55))&~((abs(A)<27)&(Zr>1.418)&(Zr<1.483))&~((abs(A)<13)&(Zr>1.478)&(Zr<1.494)); sk=skin.astype(float)
def light(q):
    out=np.zeros_like(q); got=np.zeros(q.shape[:2])
    for s in (7,14,30,60):                                                                            # fine where there is bare skin, wider across eyes, mouth and hair
        d=blur(sk,s); v=blur(q*sk[...,None],s)/np.maximum(d,1e-6)[...,None]; a=np.clip(d/.35,0,1)*(1-got); out+=v*a[...,None]; got+=a
    return out/np.maximum(got,1e-6)[...,None]
L={n:light(q) for n,q in res.items()}; L0=np.mean([v for n,v in L.items() if n!="side"],0); L0=(L0+L0[:,::-1])/2; T=tone*np.clip(L0/tone,.75,1.2)**.6                       # the common light: his own, made even on both sides
for n in res: res[n]=np.clip(res[n]*np.clip(T/L[n],.45,2.2),0,255)
hu=np.maximum(ss(abs(A),4,9)*ss(Zr,1.524,1.529)*ss(Zr,1.546,1.538),ss(abs(A),23,28)*ss(Zr,1.502,1.51)*ss(Zr,1.546,1.538))*ss(abs(A),60,48)*.85
for n in res: Y=res[n].mean(2,keepdims=True); res[n]=res[n]*(1-hu[...,None])+T/T.mean(2,keepdims=True)*Y*hu[...,None]   # lids and outer corners: same hue in every photo (one was orange, one grey)
base=res["flat"]
eyes=ss(abs(A),46,35)*ss(Zr,1.498,1.507)*ss(Zr,1.558,1.549); mouth=ss(abs(A),31,22)*ss(Zr,1.424,1.433)*ss(Zr,1.484,1.477); whole=ss(abs(A),60,46)*ss(Zr,1.405,1.42)*ss(Zr,1.56,1.55)
for n in list(res):
    m=(ss(abs(A),36,27)*eyes if n=="shock" else np.maximum(eyes,mouth))[...,None];   # shock: only his wide eyes, the mouth stays shut (user's rule: no open mouth)
    res[n]=base if n=="flat" else base*(1-m)+res[n]*m
for n in res: res[n]=res[n]*face[...,None]+tone*(1-face[...,None])
hz=ss(Zr,1.6,1.606)[...,None]
for n in res: res[n]=res[n]*(1-hz)+np.array([30,24,22])*hz
from numpy import clip
def at(q,A2,Z2): return q[clip(((Z1-Z2)/(Z1-Z0)*H).astype(int),0,H-1),clip(((A2/AMAX+1)/2*W).astype(int),0,W-1)]
# blink of the flat face as a file; the film closes the lids of ANY expression itself (`lids()` in src/kit.ts)
u=Zr-(ze-.0015); h0,h1,w=.0065,.0011,.0165; t=abs(u); sq=np.where(t<h1,t*h0/h1,np.where(t<w,h0+(t-h1)*(w-h0)/(w-h1),t))*np.sign(u); mk=np.clip(1.25-((abs(A)-15)/14)**2,0,1); mk=mk*mk*(3-2*mk)
res["blink"]=at(res["flat"],A,ze-.0015*(t<w)+np.where(t<w,sq*mk+u*(1-mk),u-.0015))
# side-eye: the flat eyes with the iris pushed to the side (the photo with a turned head gave a smeared eye and other skin)
def look(q,d): e=np.exp(-((abs(A)-15)/7.5)**4-((Zr-ze)/.0062)**4); return at(q,A+d*e,Zr)
photo_side=res["side"]; res["side"]=look(res["flat"],4)
res["side2"]=look(res["flat"],-4)
for n,q in res.items(): Image.fromarray(q.astype("uint8")).save(OUT+n+".png")
if not glob.glob(A0+"/mhpack/skins/young_asian_male/*diffuse*"): sys.exit("faces done (no asset pack: body.png left as it is)")
b=np.asarray(Image.open(glob.glob(A0+"/mhpack/skins/young_asian_male/*diffuse*")[0]).convert("RGB").resize((512,512),Image.BOX),float); h=b[int(.12*512):int(.2*512),int(.25*512):int(.5*512)].mean((0,1))
b=b*tone/h*.97; m=b.mean(-1,keepdims=True); b=m+(b-m)*.86   # as much colour as his face has after tools/muka.py
Image.fromarray(np.clip(b,0,255).astype("uint8")).save(HERE+"/public/body.png"); print("tone",tone.round())
s=Image.new("RGB",(W*4,H*4)); [s.paste(Image.open(OUT+n+".png"),(i%4*W,i//4*H)) for i,n in enumerate(res)]; os.makedirs(HERE+"/out",exist_ok=True); s.save(HERE+"/out/faces_sheet.png")
