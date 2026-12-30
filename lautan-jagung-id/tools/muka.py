# His face as the film uses it: python3 tools/muka.py  -> public/face_*.jpg, from foto/wajah/*.png (made from photos by tools/faces.py and tools/muka_foto.py)
# 1. four times finer and sharper  2. the pulled streaks on the cheeks and below the jaw become clean skin  3. light from above painted in: eye sockets, sides and bottom of the nose, below the lip, hollow of the cheek, below the jaw
# One light map for ALL expressions, so nothing flickers when a face changes. Shape and place of eyes, brows, nose, mouth are not touched.
import numpy as np, cv2, sys, os
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P,PUB=os.environ.get("WAJAH",HERE+"/foto/wajah/"),os.environ.get("KELUAR",HERE+"/public/face_");   # tools/npc.py uses the same steps for the other people
K=4; W,H=256*K,192*K; KUAT=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
A,Z=np.meshgrid(((np.arange(W)+.5)/W*2-1)*110,1.64-(np.arange(H)+.5)/H*.26); A=A.astype("float32"); Z=Z.astype("float32"); B=abs(A)
ss=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1)); bl=lambda o,s:cv2.GaussianBlur(o,(0,0),s); g=lambda a,z,sa,sz:np.exp(-((B-a)/sa)**2-((Z-z)/sz)**2)
jaw=np.where(B<12,1.4165,1.4165+.00095*(B-12)-.0000052*np.clip(B-12,0,60)**2).astype("float32")
LIP={"grin":1.4385,"gape":1.4360}   # shadow below the lower lip, where the open mouth moves it (closed: 1.4428)
def shade(n="flat"):
    s=-.40*g(14.5,1.5325,9,.0062)-.30*g(7.5,1.527,3.6,.0085)-.20*g(15,1.5122,9,.0042)-.27*g(15,1.5215,9,.0052)          # eye sockets
    s+=-.20*g(6.8,1.504,2.4,.013)+.13*g(0,1.508,2.3,.019)+.08*g(0,1.4885,3.4,.0048)-.42*g(0,1.4748,7.2,.0034)              # nose
    zl=LIP.get(n,1.4428); s+=-.24*g(0,zl,8.5,.0036)+.07*g(0,zl-.0103,6.5,.0045)-.10*g(13.5,1.462,3.2,.008)*(n not in LIP)                                      # lip, chin, corner of the mouth
    s+=.09*g(23,1.4985,8.5,.0075)-.13*g(42,1.466,20,.020)-.27*ss((B-30)/52)                                                 # cheekbone, hollow, side of the head
    s+=-(.30*ss((B-8)/16)*ss((jaw+.001-Z)/.018)+.44*(1-ss((B-8)/16))*ss((jaw+.001-Z)/.0075))-.26*ss((Z-1.549)/.012)                                                                  # below the jaw, below the brim of the beanie
    return s
R=np.random.default_rng(5); grain=bl(R.normal(size=(H,W)).astype("float32"),.9); grain/=grain.std(); mott=bl(R.normal(size=(H,W)).astype("float32"),9); mott/=mott.std()
skin=(ss((B-33)/11)*ss((1.553-Z)/.006)).astype("float32"); under=ss((jaw+.0095-Z)/.005)*ss((B-14)/8); clean=np.maximum(skin,under)[...,None]
ref=None
for n in ("neutral","flat","bored","sulk","side","side2","blink","shock","angry","grin","gape"):
    if not os.path.exists(P+n+".png"): continue
    o=cv2.imread(P+n+".png")[...,::-1].astype("float32"); rough=o.shape[1]<W; o=np.clip(cv2.resize(o,(W,H),interpolation=cv2.INTER_LANCZOS4),0,255)
    if ref is None: q=o[(B>22)&(B<32)&(Z>1.462)&(Z<1.50)]; ref=np.median(q,0)
    bw=(np.clip(1.5*g(18,1.5435,15,.0085),0,1)*(.9 if rough else .25))[...,None].astype('float32'); o=o*(1-bw)+bl(o,2.3)*bw   # hairs of the brows are steps in the small pictures
    sh=np.clip(1+KUAT*shade(n),.25,1.25)[...,None]; fe=np.clip((n in LIP)*1.0*g(0,1.452,21,.017)+g(15,1.5215,11,.0085)+(.25 if rough else .8)*g(18,1.543,14,.0075)+.8*g(0,1.456,16,.006)+.8*g(0,1.480,10,.005),0,1)[...,None]; o=o*fe+bl(o,1.5)*(1-fe); d=o-bl(o,2.6); o=o+(.15+.55*fe)*np.clip(d,-20,20)+(.10+.16*fe)*np.clip(o-bl(o,9),-26,26)   # sharp where the face speaks (eyes, brows, nostrils, lips), soft skin elsewhere
    base=(ref*(1+.012*grain+.014*mott)[...,None]).astype("float32"); m=((B<31)&(Z>jaw+.012)&(Z<1.552)).astype("float32"); low=bl(o*m[...,None],34)/np.maximum(bl(m,34),1e-2)[...,None]; t=np.clip(bl(m,34)/.25,0,1)[...,None]; base=base*(1-t)+(low*.5+base*.5)*t
    o=o*(1-clean)+base*clean; o=o+(1.1*grain)[...,None]
    lo,lb=bl(o.mean(-1),5),bl(base.mean(-1),5); tp=(ss((B-20)/4)*ss((Z-1.528)/.006)*ss((lo/lb-.97)/.07)); tp=bl(tp.astype("float32"),6)[...,None]; tp=np.clip(tp*1.5,0,1); o=o*(1-tp)+base*.985*tp   # a bright orange patch beside the brow (light on the photo): bored, sulk and shock had it, the resting face not
    cb=(ss((27-B)/6)*np.exp(-(np.where(Z>jaw+.002,Z-jaw-.002,(jaw+.002-Z)*.6)/.0072)**2)*.90)[...,None]; o=o*(1-cb)+bl(o,20)*cb*1.04                                     # the hard dark line at the tip of the chin
    st=(bl(o,14)-o).mean(-1); st=((st>5)&(Z>1.5575)&(Z<1.612)&(A>4)&(A<26)).astype("uint8"); st=cv2.dilate(st,np.ones((9,9))); o=np.where(bl(st.astype("float32"),1.5)[...,None]>.02,cv2.inpaint(np.clip(o,0,255).astype("uint8"),(bl(st.astype("float32"),1.5)>.02).astype("uint8"),7,cv2.INPAINT_TELEA).astype("float32"),o)   # one hair on the forehead of the photo: a scar on people without a beanie
    o=o*sh; l=o.mean(-1,keepdims=True); o=l+(o-l)*.86; y=o/255; o=255*(y+.13*KUAT*(y-.45)*np.clip(1-abs(y-.45)*1.5,0,1)*2)                                       # a little less orange, a little more contrast
    if n=="flat": rest=bl(o,24)
    elif n in ("bored","sulk","shock","angry","grin","gape"): o=o+(rest-bl(o,24))*np.clip(1.15*np.exp(-(B/7)**4-((Z-1.503)/.0125)**4)+1.0*ss((Z-1.5445)/.0035)*ss((34-B)/8),0,1)[...,None]   # bridge of the nose and forehead keep the colour of the resting face (tools/check_faces.py)
    cv2.imwrite(PUB+f"{n}.jpg",np.clip(o,0,255).astype("uint8")[...,::-1],[1,95])
print("MUKA",ref.round())
