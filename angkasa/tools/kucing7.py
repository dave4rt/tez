"""Cat 7: ONE low-poly skin (box-modelled in numbers: body loft, legs grown out of the body, head, ears, tail) wrapped with photographs (foto7/, CC0).
python3 tools/kucing7.py  ->  src/kucing7.json (mesh, weights) + public/k7_*.png"""
import os, numpy as np, cv2, json
from PIL import Image
P='public/'; F='foto7/'; os.makedirs('out',exist_ok=True); lerp=lambda a,b,k:a+(b-a)*k
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
# ---------------------------------------------------------------- mesh.  x side, y up, z forward (metres)
N=12; V=[];UV=[];W=[];FUV=[];BUV=[];TRI=[];MAT=[]
BONES=dict(hips=(0,.200,-.130),spine=(0,.205,-.030),chest=(0,.205,.085),neck=(0,.225,.150),head=(0,.268,.190))
for s,n in ((1,'L'),(-1,'R')): BONES|={'fu'+n:(s*.040,.165,.108),'fl'+n:(s*.041,.098,.100),'fp'+n:(s*.041,.030,.108),'hu'+n:(s*.040,.170,-.125),'hl'+n:(s*.045,.108,-.098),'hm'+n:(s*.044,.062,-.150),'hp'+n:(s*.044,.022,-.136),'ear'+n:(s*.034,.335,.222)}
TL=[(0,.238,-.186),(0,.262,-.222),(0,.292,-.246),(0,.326,-.258),(0,.362,-.262),(0,.398,-.258),(0,.430,-.250)]
for i in range(6): BONES[f't{i}']=TL[i]
BN=list(BONES); PAR={'hips':None,'spine':'hips','chest':'spine','neck':'chest','head':'neck'}|{f't{i}':(f't{i-1}' if i else 'hips') for i in range(6)}
for n in 'LR': PAR|={'fu'+n:'chest','fl'+n:'fu'+n,'fp'+n:'fl'+n,'hu'+n:'hips','hl'+n:'hu'+n,'hm'+n:'hl'+n,'hp'+n:'hm'+n,'ear'+n:'head'}
def vert(p,uv,w,fuv=(0,0,0),buv=(0,0,0)):
    w=sorted(((b,x) for b,x in w.items() if x>0),key=lambda q:-q[1])[:4]; t=sum(x for _,x in w); V.append(tuple(p)); UV.append(uv); W.append([(BN.index(b),x/t) for b,x in w]); FUV.append(fuv); BUV.append(buv); return len(V)-1
# rings: z, y centre, half width, up, down, tilt of the ring, weights, v along the coat picture
R=[(-.212,.216,.012,.012,.014,0,{'hips':1},1.0),(-.202,.208,.040,.036,.048,0,{'hips':1},.95),(-.172,.200,.062,.058,.072,0,{'hips':1},.86),(-.128,.196,.074,.067,.071,0,{'hips':.85,'spine':.15},.74),(-.080,.193,.075,.066,.063,0,{'hips':.45,'spine':.55},.62),(-.030,.189,.077,.065,.068,0,{'spine':1},.50),(.022,.187,.077,.068,.075,0,{'spine':.6,'chest':.4},.38),(.068,.190,.075,.072,.082,0,{'spine':.15,'chest':.85},.28),(.108,.197,.071,.076,.085,.05,{'chest':1},.19),(.143,.210,.067,.074,.073,.28,{'chest':.85,'neck':.15},.11),(.165,.233,.063,.072,.062,.62,{'chest':.35,'neck':.65},.05),(.180,.259,.060,.062,.056,.72,{'neck':.75,'head':.25},.0)]
NB=len(R); HY,HZ,D=.292,.250,.052   # between the eyes, distance of the eyes
H=[(.196,.283,.0575,.060,.058,.40,{'neck':.2,'head':.8})]
# the head, point by point like a sculptor: (x out, y from the line of the eyes, z forward) in mm, then the place in the photo (left out = same x,y) and a weight for the photo
Z0=.262   # z = 0 is the middle of the eyes
# head points in mm: (x,y,z),(place in the face picture). Fitted to a real measurement: 11 landmarks solved in 3D from eight camera angles
# (eyes at y 0, nose top 28 below and 38 in front of them; the user wanted it fitted again on the outline from six cameras: full pads beside the nose, bridge one straight line, mouth 48 below, ear tips 81 above).
BACK=[((0.0, 51.5, -35.0),(0, 55),0.5),((22.0, 50.0, -38.0),(23, 51),0.5),((50.0, 31.0, -42.0),(54, 33),0.5),((57.9, 5.0, -43.0),(62, 4),0.7),((56.6, -25.1, -40.0),(59, -18),0.6),((36.8, -50.1, -36.0),(46, -40),0.3),((0.0, -62.0, -34.0),(0, -62),0.3)]
HP=dict(dahi=((0.0, 36.0, 5.0),), alis_t=((0.0, 16.0, 16.1),), batang=((0.0, -2.5, 26.4),), batang2=((0, -12.4, 31.9),), hidung=((0.0, -22.2, 37.3),), hidung2=((0.0, -34.0, 34.6),), bibir=((0.0, -44.2, 31.6),), dagu=((0.0, -60.8, 14.0),(0, -59.2)), bawah=((0.0, -63.4, -7.9),(0, -61.5)),
 dahi_s=((19.8, 33.8, 1.6),), pelipis=((44.5, 23.6, -17.5),(47, 24)), mata_d=((19.0, -3.5, 14.1),), mata_a=((32.5, 14.0, 3.5),), mata_l=((44.7, -1.0, -4.2),), mata_b=((30.5, -14.0, 6.5),), mata=((31.5, 0.0, 5.0),),
 pipi=((47.9, -22.7, -5.5),(51, -22)), pangkal=((16.5, -12.8, 26.2),), kumis=((33.6, -27.0, 18.3),), kumis_d=((15.6, -24.8, 35.4),), kumis_b=((16.2, -44.2, 30.2),), kumis_s=((28.4, -48.2, 18.4),), bantal=((23.0, -34.8, 34.2),), dagu_s=((17.6, -60.8, 12.2),(16.2, -58.0)), rahang=((34.2, -50.6, -10.8),(40, -44.5)))
HF=[('b0','dahi','dahi_s','b1'),('b1','dahi_s','pelipis','b2'),('pelipis','mata_l','b3','b2'),('mata_l','pipi','b4','b3'),('pipi','rahang','b5','b4'),('rahang','bawah','b6','b5'),('dahi','alis_t','dahi_s'),('alis_t','mata_d','mata_a','dahi_s'),('dahi_s','mata_a','pelipis'),('mata_a','mata_l','pelipis'),('alis_t','batang','mata_d'),
 ('mata_d','mata','mata_a'),('mata_a','mata','mata_l'),('mata_l','mata','mata_b'),('mata_b','mata','mata_d'),('batang','batang2','pangkal','mata_d'),('mata_d','pangkal','mata_b'),('pangkal','kumis','pipi','mata_b'),('mata_l','mata_b','pipi'),('batang2','hidung','kumis_d','pangkal'),('pangkal','kumis_d','kumis'),('hidung','hidung2','kumis_d'),
 ('hidung2','bibir','kumis_b','kumis_d'),('kumis_d','kumis_b','bantal'),('kumis_b','kumis_s','bantal'),('kumis_s','kumis','bantal'),('kumis','kumis_d','bantal'),('bibir','dagu','dagu_s','kumis_b'),('kumis_b','dagu_s','kumis_s'),('dagu','bawah','dagu_s'),('kumis_s','dagu_s','rahang'),('kumis','kumis_s','rahang','pipi'),('dagu_s','bawah','rahang')]
FW,FTOP,FHH=.068,.062,.136
def fuv(p,z,inside): return (0.5+.5*p[0]/FW,1-(FTOP-(p[1]-HY))/FHH,float(inside))
ring=[]; rows=[(*r[:7],r[7],0) for r in R]+[(*h,None,1) for h in H]
for k,(z,y,w,t,b,tl,wt,v,hd) in enumerate(rows):
    r=[]
    for i in range(N+1):
        a=i/N*2*np.pi; s,c=np.sin(a),np.cos(a); e=.9 if hd else 1; x=np.sign(s)*abs(s)**e*w; h=(t if c>0 else b)*np.sign(c)*abs(c)**e
        if hd and k-NB in (3,4) and i in (2,10): h-=.001
        p=(x,y+h*np.cos(tl),z-h*np.sin(tl)); u=1-abs(1-2*i/N); u=u if hd or k>1 else lerp(.35,u,(.0,.55)[k])   # 0 back, 1 belly, the same picture on both sides
        f=(0,0,0); vv=.04 if hd else v
        r.append(vert(p,(u,vv),wt,f))
    ring.append(r)
hw=lambda q:(q[0]/1000,HY+q[1]/1000,Z0+q[2]/1000); hf=lambda q,s:(.5+.5*s*q[0]/1000/FW,1-(FTOP-q[1]/1000)/FHH)
br=[]
for i in range(N+1): q,f,w_=BACK[i if i<=6 else N-i]; s_=1 if i<=6 else -1; p=hw(q); br.append(vert((s_*p[0],p[1],p[2]),(1-abs(1-2*i/N),.06),{'head':1},(*hf(f,s_),w_)))
ring.append(br)
def quad(a,b,c,d,m=0): TRI.extend([(a,b,c),(a,c,d)]); MAT.extend([m,m])
FL,HL=(7,9),(2,4); hole=set()
for r0,r1 in (FL,HL):
    for r in range(r0,r1):
        for i in (3,4,N-4,N-5): hole.add((r,i))
for r in range(len(ring)-1):
    for i in range(N):
        if (r,i) not in hole: quad(ring[r][i],ring[r+1][i],ring[r+1][i+1],ring[r][i+1])
c=vert((0,.216,-.215),UV[ring[0][0]],rows[0][6]); [(TRI.append((c,ring[0][i],ring[0][i+1])),MAT.append(0)) for i in range(N)]
for s_ in (1,-1):
    ix={f'b{i}':br[i if s_>0 else N-i] for i in range(7)}
    for n,q in HP.items():
        p=q[0]; f=q[1] if len(q)>1 else p[:2]
        if p[0]==0 and s_<0: ix[n]=mid[n]; continue
        w=hw(p); ix[n]=vert((s_*w[0],w[1],w[2]),(abs(np.arctan2(p[0],p[1]+6))/np.pi,.07+.05*(p[2]+30)/76),{'head':1},(*hf(f,s_),1.0))
    if s_>0: mid=dict(ix)
    for f in HF:
        for t in ([f] if len(f)==3 else [(f[0],f[1],f[2]),(f[0],f[2],f[3])]):
            a,b,c=(ix[k] for k in t); A_,B__,C__=(np.array(V[k]) for k in (a,b,c)); o=np.dot(np.cross(B__-A_,C__-A_),(A_+B__+C__)/3-np.array((0,HY-.008,Z0-.025))); TRI.append((a,b,c) if o>0 else (a,c,b)); MAT.append(0)
# legs: 8 points round, the first loop is the hole in the body.  y, z, x, rx, rz front, rz back
FLEG=[(.122,.106,.045,.0250,.030,.030),(.098,.102,.043,.0215,.0235,.0245),(.072,.103,.041,.0185,.0195,.0195),(.046,.106,.041,.0170,.0180,.0175),(.030,.109,.041,.0190,.0215,.0185),(.018,.112,.041,.0235,.0315,.0205),(.004,.112,.041,.0225,.0310,.0200)]
HLEG=[(.146,-.118,.046,.0310,.052,.044),(.116,-.108,.047,.0265,.039,.039),(.088,-.122,.046,.0195,.0245,.0245),(.062,-.146,.044,.0155,.0175,.0170),(.042,-.143,.044,.0155,.0170,.0160),(.026,-.137,.044,.0185,.0210,.0175),(.016,-.133,.044,.0230,.0330,.0200),(.004,-.133,.044,.0220,.0320,.0195)]
FWT=[{'chest':.45,'fu':.55},{'fu':.6,'fl':.4},{'fl':1},{'fl':.75,'fp':.25},{'fl':.3,'fp':.7},{'fp':1},{'fp':1}]; HWT=[{'hips':.4,'hu':.6},{'hu':.65,'hl':.35},{'hu':.1,'hl':.9},{'hl':.45,'hm':.55},{'hm':1},{'hm':.5,'hp':.5},{'hp':1},{'hp':1}]
ANG=[135,90,45,0,-45,-90,-135,180]   # 90 outside, 0 front, -90 inside
for s,n in ((1,'L'),(-1,'R')):
    for (r0,r1),LG,WT,m in ((FL,FLEG,FWT,1),(HL,HLEG,HWT,2)):
        ix=(lambda i:i) if s>0 else (lambda i:N-i); body=[(r0,3),(r0+1,3),(r1,3),(r1,4),(r1,5),(r0+1,5),(r0,5),(r0,4)]; loop=[]
        for q,(r,i) in enumerate(body):
            o=ring[r][ix(i)]; f=abs(ANG[q])/180 if ANG[q]!=180 else 1; bone={'chest':.8,'fu'+n:.2} if m==1 else {'hips':.8,'hu'+n:.2}; W[o]=[(BN.index(b),x) for b,x in bone.items()]; loop.append(vert(V[o],(f,1.0),bone,(0,0,0),(*UV[o],1.0)))
        prev=loop; B_=np.array([BUV[q][:2] for q in loop]); C_=B_.mean(0); B_=C_+(B_-C_)*.62
        for k,(y,z,x,rx,rf,rb) in enumerate(LG):
            w={(b if b in('chest','hips') else b+n):q for b,q in WT[k].items()}; cur=[]
            for a in ANG: q=np.radians(a); cur.append(vert((s*(x+rx*np.sin(q)),y,z+(rf if np.cos(q)>0 else rb)*np.cos(q)),(abs(a)/180,1-(k+1)/len(LG)*.98),w,(0,0,0),(*B_[ANG.index(a)],(.55,0,0)[min(k,2)])))
            for i in range(8):
                j=(i+1)%8; quad(*((prev[i],prev[j],cur[j],cur[i]) if s>0 else (prev[j],prev[i],cur[i],cur[j])),m)
            prev=cur
        y,z,x=LG[-1][:3]; c=vert((s*x,.002,z+.004),(.5,.01),{WT[-1] and list(WT[-1])[0]+n:1})
        for i in range(8): j=(i+1)%8; TRI.append((prev[i],prev[j],c) if s>0 else (prev[j],prev[i],c)); MAT.append(m)
# tail: 6 sides, starts inside the rump
tp=[(0,.222,-.170)]+TL; rad=[.025,.0215,.0185,.0165,.0150,.0135,.0120,.0085]; prev=None
for k,p in enumerate(tp):
    d=np.subtract(tp[min(k+1,len(tp)-1)],tp[max(k-1,0)]); d=d/np.linalg.norm(d); sx=np.array([1,0,0.]); up=np.cross(d,sx); w={'hips':.5,'t0':.5} if k<1 else {f't{min(k-1,5)}':.5,f't{max(k-2,0)}':.5} if k>1 else {'t0':.8,'hips':.2}
    cur=[vert(np.array(p)+sx*np.cos(a)*rad[k]+up*np.sin(a)*rad[k],(1-abs(1-2*i/6),1-k/8),w) for i in range(7) for a in [i/6*2*np.pi]]
    if prev: [quad(prev[i],prev[i+1],cur[i+1],cur[i],3) for i in range(6)]
    prev=cur
c=vert((0,.446,-.245),(.5,0),{'t5':1}); [ (TRI.append((prev[i],prev[i+1],c)),MAT.append(3)) for i in range(6)]
# ears: a hollow shell. inside = the ear of the photo (4), outside = coat (0)
for s,n in ((1,'L'),(-1,'R')):
    A,B,K,C=(.0494,.3222,.2235),(.0112,.3400,.2320),(.0370,.3200,.1990),(.0386,.3735,.2270); I=(.0300,.3330,.2140); w={'ear'+n:1}; g=lambda p,uv,m,wt=w:vert((s*p[0],p[1],p[2]),uv,wt)
    a,b,t,i=g(A,(.40,.10),4),g(B,(.88,.36),4),g(C,(.12,.95),4),g(I,(.52,.32),4); o=lambda x,y,z:TRI.append((x,y,z) if s>0 else (y,x,z)); [ (o(*q),MAT.append(4)) for q in ((a,i,t),(i,b,t),(a,b,i))]
    a,b,t,k=g(A,(.25,.10),0),g(B,(.1,.10),0),g(C,(.15,.02),0),g(K,(.15,.16),0); [ (o(*q),MAT.append(0)) for q in ((k,a,t),(b,k,t),(a,k,b))]
V=np.array(V,float); sq=lambda z:np.where(z<.10,.10+(z-.10)*.90,z); V[:,2]=sq(V[:,2]); BONES={k:(x,y,float(sq(z))) for k,(x,y,z) in BONES.items()}; TRI=np.array(TRI); MAT=np.array(MAT)
# shade of the places that see less sky (one ray fan per point)
def ao():
    U,inv=np.unique(np.round(V,5),axis=0,return_inverse=True); inv=inv.ravel(); fn=np.cross(V[TRI[:,1]]-V[TRI[:,0]],V[TRI[:,2]]-V[TRI[:,0]]); nn=np.zeros_like(U)
    for k in range(3): np.add.at(nn,inv[TRI[:,k]],fn)
    nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; r=np.random.default_rng(3).normal(size=(90,3)); r/=np.linalg.norm(r,axis=1,keepdims=True); a,e1,e2=V[TRI[:,0]],V[TRI[:,1]]-V[TRI[:,0]],V[TRI[:,2]]-V[TRI[:,0]]; out=np.zeros(len(U))
    for q in range(len(U)):
        d=r*np.where((r@nn[q])[:,None]<0,-1,1); o=U[q]+nn[q]*.002; h=np.cross(d[:,None],e2[None]); det=(h*e1).sum(-1); iv=np.where(abs(det)>1e-12,1/np.where(det==0,1,det),0); s_=o-a; u=(h*s_).sum(-1)*iv; qv=np.cross(s_,e1); v=(d[:,None]*qv).sum(-1)*iv; t=(e2*qv).sum(-1)*iv; hit=((u>0)&(v>0)&(u+v<1)&(t>1e-4)&(t<.16)).any(1); w=(d@nn[q]); out[q]=1-(hit*w).sum()/w.sum() if w.sum()>1e-6 else 1
    return out[inv]
# ---------------------------------------------------------------- pictures
def noise(h,w,s,sd): r=np.random.default_rng(sd); return cv2.resize(r.random((h//s+2,w//s+2)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)-.5
SIDE=np.asarray(Image.open(F+'badan.jpg').convert('RGB')).astype('float32')
def cubic(P_,t): t=np.clip(t,0,1)*(len(P_)-1); i=np.minimum(t.astype(int),len(P_)-2); f=(t-i)[...,None]; p=np.array(P_,'float32'); g=lambda k:p[np.clip(k,0,len(P_)-1)]; return .5*((2*g(i))+(-g(i-1)+g(i+1))*f+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*f*f+(-g(i-1)+3*g(i)-3*g(i+1)+g(i+2))*f**3)
def warp(top,bot,h,w,flip=False):   # rows = along the body, columns = from edge to edge
    t,a=np.mgrid[0:h,0:w].astype('float32'); t/=h-1; a/=w-1; p=cubic(top,t)*(1-a[...,None])+cubic(bot,t)*a[...,None]; sc=max(1,np.linalg.norm(np.subtract(top[-1],top[0]))/h); im=cv2.GaussianBlur(SIDE,(0,0),sc*.42) if sc>1.2 else SIDE; return cv2.remap(im,p[...,0].astype('float32'),p[...,1].astype('float32'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
GR=np.array([[0,64,52,41],[60,103,85,67],[110,152,130,105],[150,184,162,134],[190,210,191,164],[255,240,228,209]],'float32')
def warm(im,sig,gain=1.0,mid=112,keep=.12):   # sunlight and shade out, the colours of the cat with the face in
    L=cv2.cvtColor(im.clip(0,255).astype('uint8'),cv2.COLOR_RGB2GRAY).astype('float32'); lo=cv2.GaussianBlur(L,(0,0),sig,borderType=cv2.BORDER_REFLECT); sd=np.sqrt(cv2.GaussianBlur((L-lo)**2,(0,0),sig,borderType=cv2.BORDER_REFLECT))+6; q=mid+(L-lo)/sd*31*gain+(lo-lo.mean())*.22; q=np.where(q<104,104-(104-q)*.5,q); o=np.dstack([np.interp(q,GR[:,0],GR[:,k]) for k in (1,2,3)]); return o*(1-keep)+(im+(q-L)[...,None])*keep,q
def white(q,base=(232,222,208)): d=(cv2.GaussianBlur(q,(0,0),.8)-cv2.GaussianBlur(q,(0,0),14))[...,None]; return np.array(base,'float32')+d*.42
def save(n,im,a=None): im=im.clip(0,255).astype('uint8'); im=im if a is None else im*(cv2.dilate((a>0).astype('uint8'),np.ones((49,49),'uint8'))[...,None]); Image.fromarray(im if a is None else np.dstack([im,(a*255).clip(0,255).astype('uint8')])).save(P+f'k7_{n}.png')
def coat():
    top=[(1690,690),(1800,735),(1950,785),(2070,810),(2200,832),(2400,862),(2600,900),(2790,945),(2925,1035),(3040,1165),(3110,1330)]; bot=[(1400,985),(1500,1310),(1690,1500),(1900,1530),(2130,1540),(2350,1625),(2560,1700),(2760,1720),(2890,1690),(2970,1660),(3030,1620)]
    h,w=1536,1024; im=warp(top,bot,h,w); o,q=warm(im,120,1.10); y,x=np.mgrid[0:h,0:w].astype('float32'); v,a=y/h,x/w; wob=noise(h,w,120,2)*.10+noise(h,w,36,3)*.04
    o=lerp(o,o*np.array([.80,.77,.75]),(ss(1-a/.13)*.55)[...,None])                                      # darker line on the back
    k_=np.ones((1,27),'float32')/27; cb=cv2.filter2D(o.astype('float32'),-1,k_); cb=cv2.GaussianBlur(cb,(0,0),.9); o=lerp(o,cb+(cb-cv2.GaussianBlur(cb,(0,0),9))*1.1,.74); o=o*(1.06+noise(h,w,150,31)*.26+noise(h,w,64,32)*.16)[...,None]
    bl=ss((a+wob-.86)*7)*ss((v-.16)*8)*.62; bib=ss((a+wob-(.74+.8*np.clip(v-.02,0,1)))*6)*ss((.30-v)*7)*.10; o=o*(1-.34*ss((a+wob-.42)*3.2)*ss((.24-v)*9))[...,None]; o=lerp(o,white(q),np.clip(np.maximum(bl,bib),0,1)[...,None]); save('coat',o[::-1])
def leg(n,L,Rr,sock,t0):
    h,w=1024,384; im=warp(L,Rr,h,w); o,q=warm(im,70,.72); y,x=np.mgrid[0:h,0:w].astype('float32'); v=y/h; m=ss((v-sock-noise(h,w,46,5)*.10-noise(h,w,14,6)*.03)*16)[...,None]; wh=white(q); toe=np.zeros((h,w),'float32')
    for c in (.10,.34): toe+=np.exp(-((x/w-c)/.018)**2)*ss((v-.895)*26)
    wh=lerp(wh,np.array([120,98,86.]),np.clip(toe*.38,0,1)[...,None])*(1-.16*ss((v-.93)*14))[...,None]; o=lerp(o,wh,m); save(n,o)
def tail():
    C=[(3010,1640),(3110,1760),(3200,1868),(3330,1950),(3450,2010),(3560,2055)]; hw=[62,62,60,56,50,44]; d=np.gradient(np.array(C,float),axis=0); nr=np.c_[-d[:,1],d[:,0]]/np.linalg.norm(d,axis=1)[:,None]; o,q=warm(warp([tuple(np.add(c,-k*n)) for c,k,n in zip(C,hw,nr)],[tuple(np.add(c,k*n)) for c,k,n in zip(C,hw,nr)],1024,256),110,.85,110); v=(np.mgrid[0:1024,0:256][0]/1024)[...,None]; ringy=ss((np.sin((v+noise(1024,256,60,8)[...,None]*.04)*2*np.pi*6.2)-.15)*1.7); o=o*(1-.17*ringy*ss((v-.05)*6)); o=lerp(o,o*.62,ss((v-.86)*9)); save('tail',o)
PT=np.array([[293,568,-29,0],[207,570,-41.5,0],[367,572,-16.5,-.3],[290,490,-29,12.3],[290,652,-29,-12.3],[672,578,29,0],[762,575,41.5,0],[578,592,16.5,-.8],[678,508,29,12.3],[662,668,29,-12.3],
 [345,838,-9.6,-30],[502,850,9.6,-30],[430,905,0,-39.5],[440,985,0,-50],[446,1037,0,-62],[470,700,0,-14],[475,560,0,3],[470,285,0,50],[310,300,-27,47],[765,310,27,47],[108,600,-60,0],[928,600,60,0],[200,800,-46,-26],[800,800,46,-26],[310,950,-25,-48],[590,970,25,-48]],float)   # photo (crop of 180,120) -> the head in mm, eyes level, nose in the middle
PB=np.array([[547,507,29,0],[612,497,42,.6],[480,520,15.5,-1],[540,458,28,12.3],[546,555,29.5,-12.3],[394,442,0,0],[462,272,0,30],[505,160,0,51],[322,636,0,-29.8],[370,672,9.8,-30.6],[300,716,0,-40.2],[296,742,0,-48.5],[308,797,0,-62],
 [770,600,60,0],[690,690,48,-24],[470,748,25,-46],[430,690,21,-35],[625,250,25,48],[735,395,46,34],[545,308,16,31]],float)   # the striped photo (crop 1000 wide) -> the head in mm, one half, the other half is its mirror
def tps(P_,Q,x,y):
    U=lambda r2:np.where(r2>0,r2*np.log(np.maximum(r2,1e-12)),0); n=len(P_); K=U(((P_[:,None]-P_[None])**2).sum(-1))+np.eye(n)*2.0; A=np.zeros((n+3,n+3)); A[:n,:n]=K; A[:n,n]=1; A[:n,n+1:]=P_; A[n,:n]=1; A[n+1:,:n]=P_.T; c=np.linalg.solve(A,np.r_[Q,np.zeros((3,2))]); o=c[n]+x[...,None]*c[n+1]+y[...,None]*c[n+2]
    for i in range(n): o=o+U((x-P_[i,0])**2+(y-P_[i,1])**2)[...,None]*c[i]
    return o
PB=np.vstack([PB,[600,742,0,0]]); PB[:,2:]=[[31.6,0],[44,.6],[19.5,-1],[31,12.3],[32,-12.5],[0,0],[0,30],[0,51],[0,-30],[13,-34],[0,-43],[0,-53],[0,-68],[64,0],[55,-28],[27,-54],[25,-40],[25,48],[48,34],[16,31],[43,-48]]
PN=np.array([[1048,992,0,-32],[960,985,11,-32.2],[940,1015,14.6,-35.5],[1007,1048,8,-38.6],[975,1070,9.6,-41],[1020,1110,5,-45],[1052,1132,0,-47.5],[1052,1172,0,-53.5],[980,1215,9,-56.6],[930,1236,17,-60],[1052,1262,0,-61],[1052,1300,0,-70],[920,1120,18,-46],[860,1100,26,-42],[940,920,15,-18],[1052,850,0,-6],[870,880,20,-10],[860,1200,28,-55]],float)   # nose and mouth of the ginger cat -> mm
def stroke(x,y,P,w0,w1,soft=.5):
    """a soft tapering line through the points P (mm): 1 on the line, 0 beside it"""
    P=np.array(P,float); n=len(P)-1; out=np.zeros_like(x)
    for k in range(n):
        a,b=P[k],P[k+1]; d=b-a; t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1); w=lerp(w0,w1,(k+t)/n); out=np.maximum(out,ss((w+soft-np.hypot(x-a[0]-t*d[0],y-a[1]-t*d[1]))/(2*soft)))
    return out
def face():
    """fur, nose and mouth are photos of real cats, set to the measured places. the eye is built round, from the front"""
    A=np.asarray(Image.open(F+'muka.jpg').convert('RGB')).astype('float32'); S=1024; Y,X=np.mgrid[0:S,0:S].astype('float32'); hx=(X/S-.5)*2*FW; hy=FTOP-Y/S*FHH; KE=1; x,y=hx*1000,hy*1000; ax=np.abs(x); yr=y; axr=ax
    kn=np.array([[-73,-78],[-61.6,-67.5],[-52.4,-59.8],[-43.7,-53.2],[-36.1,-47.5],[-22.3,-31.6],[-12.6,-16],[0,0],[70,70]]); t_=np.linspace(-80,70,600); y=np.interp(y,t_,cv2.GaussianBlur(np.interp(t_,kn[:,0],kn[:,1])[None].astype('float32'),(0,0),6)[0]).astype('float32'); ax=ax*(1+.06*np.exp(-(ax/17)**4)*ss((-19.4-yr)/8)*ss((yr+43)/6))
    c3=lambda *q:np.array(q,'float32')
    def take(f,P,k=1.0,bl=.8):
        I=cv2.GaussianBlur(np.asarray(Image.open(F+f).convert('RGB')).astype('float32'),(0,0),bl); m=cv2.resize(tps(P[:,2:],P[:,:2],ax[::4,::4],y[::4,::4]).astype('float32'),(S,S),interpolation=cv2.INTER_CUBIC)*k; return cv2.remap(I,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    g=S/768
    fur=take('belang.jpg',PB,1.4); fl=fur.mean(-1); lo=cv2.GaussianBlur(fl,(0,0),70*g); fur=fur*(118/np.maximum(lo,30))[...,None]**.55; fur=255*(fur.clip(0,255)/255)**.72*1.06; fl=fur.mean(-1,keepdims=True); fur=fl+(fur-fl)*.80; md=cv2.GaussianBlur(fur,(0,0),1.6*g); fur=lerp(fur,md,.35)+(md-cv2.GaussianBlur(fur,(0,0),24*g))*.06
    fl=fur.mean(-1,keepdims=True); fur=np.where(fl>150,150+(fl-150)*.72,fl)+(fur-fl); fur=fur*lerp(c3(1.035,.985,.905),c3(1.03,1.02,1.0),ss((fl-120)/50))+4
    ck=(ss((-12-y)/12)*ss((ax-15)/10))[...,None]; fl=fur.mean(-1,keepdims=True); fur=lerp(fur,(fl+(fur-fl)*.7)*1.12+34*ss((fl-62)/60),ck*.9); wb=np.exp(-((np.hypot((ax-31.6)/20,(y-1)/20)-.85)/.42)**2)[...,None]; fl=fur.mean(-1,keepdims=True); fur=lerp(fur,(fl+(fur-fl)*.6)*1.06+30*ss((fl-78)/50),wb*.75)
    pad=(ss((ax-15)/5)*ss((37-ax)/5)*ss((y+61)/5)*ss((-32.5-y)/4))[...,None]; fb=cv2.GaussianBlur(fur,(0,0),26*g); fur=lerp(fur,lerp(fb,fb.mean(-1,keepdims=True)*c3(1.03,1.0,.96),.6)*1.12+22+(fur-cv2.GaussianBlur(fur,(0,0),3.0*g))*.8,pad*.92)   # clean pads: the spots of the photo out, the hairs stay
    wh_=(np.maximum(ss((ax-9)/6)*ss((34-ax)/8)*ss((y-4)/8)*ss((40-y)/14),ss((ax-24)/8)*ss((-10-yr)/8)*ss((62-ax)/8)))[...,None]; fl=fur.mean(-1,keepdims=True); fur=lerp(fur,(fl+(fur-fl)*.75)*1.05+36*ss((fl-78)/46),wh_*.85)
    rg=noise(S,S,12,15)*1.5+noise(S,S,30,16)*2.0
    # plain cheek (user: no lines on the cheek): one soft colour from light beside the muzzle to the brown of the neck, short quiet hairs. Upright grain, because the side of the face pulls the picture wide
    dd=np.hypot(ax-31.6,yr); ckm=ss((dd-12.5+rg*.7)/4.5)*ss((ax-22)/8)*ss((13-yr)/10); gr=lambda sy,sx,sd:cv2.resize(np.random.default_rng(sd).random((S//sy+2,S//sx+2)).astype('float32'),(S,S),interpolation=cv2.INTER_CUBIC)-.5
    out=ss((ax-35+rg*1.2)/23)[...,None]; jw=ss((-30-yr+rg*.6)/22)[...,None]; pc=lerp(lerp(c3(222,207,187),c3(160,138,112),out),c3(228,217,202),jw*.75*(1-out*.6)); pc=lerp(pc,c3(240,231,218),(np.exp(-((dd-11)/7.5)**2)*(1-.55*ss((ax-40)/8))*.85)[...,None])
    hf=(fur-cv2.GaussianBlur(fur,(0,0),2.6*g)).mean(-1,keepdims=True).clip(-26,26)*(1-ss((ax-36)/9))[...,None]*.75; pc=pc+hf+((gr(26,7,41)*20+gr(11,3,42)*17)*(.35+.65*ss((ax-30)/14)))[...,None]*c3(1.0,.96,.90); fur=lerp(fur,pc,ckm[...,None])
    # nose, muzzle and chin of the ginger cat: the fur to grey white, the nose brick red, the bridge stays ginger
    N=take('oren.jpg',PN,1.0,1.3); nl=N.mean(-1,keepdims=True); br=(ss((-6-y)/9)*ss((y+34)/3)*ss((17-ax+.10*(y+20))/5))[...,None]; low=ss((-29-y)/7)[...,None]
    nm=np.zeros((S,S),'uint8'); pol=[(0,-31.5),(6,-31.8),(11,-31.6),(14.6,-34),(14.4,-36.2),(11,-39),(9.2,-42),(5.6,-45),(2.2,-47.8),(0,-48.4)]; pts=[((p/1000/FW/2+.5)*S,(FTOP-q/1000)/FHH*S) for p,q in pol+[(-p,q) for p,q in pol[::-1]]]; cv2.fillPoly(nm,[np.int32(np.round(pts))],255); nose=cv2.remap(cv2.GaussianBlur(nm.astype('float32')/255,(0,0),2.4*g),((np.sign(x)*ax/1000/FW/2+.5)*S).astype('float32'),((FTOP-y/1000)/FHH*S).astype('float32'),cv2.INTER_LINEAR)[...,None]
    wh=(nl+(N-nl)*.30)*c3(1.0,.985,.965); wl=cv2.GaussianBlur(wh,(0,0),26*g); wh=wh*(176/np.maximum(wl.mean(-1,keepdims=True),60))**.7+(wh-cv2.GaussianBlur(wh,(0,0),5*g))*.35
    ns=(nl/150)**1.25*c3(166,98,76)*(1-.36*ss((ax-9)/6)-.42*ss((-36.5-y)/9))[...,None]+c3(8,3,2); gi=(nl+(N-nl)*.86)*c3(.99,.94,.86)*.98+4
    ch=ss((-53.6-y-.16*ax)/2.6)[...,None]; wh=lerp(wh,c3(186,178,168)+(nl-cv2.GaussianBlur(nl,(0,0),9*g)[...,None])*.35,ch*.95); mz=(ss((y+100)/1)*low[...,0]*ss((27-ax+.30*(y+45))/9))[...,None]; o=lerp(fur,gi,br*.86); o=lerp(o,wh,mz); o=lerp(o,ns,nose)
    dk=lambda m,c,k:lerp(o,o*np.array(c,'float32'),(m*k)[...,None])
    rough=noise(S,S,9,5)*.5+noise(S,S,22,6)*.5
    o=dk(np.maximum(stroke(ax,y,[(7.2,-38.2),(9.6,-39.6),(11.4,-38.6)],1.2,.4,.9),0),(.22,.15,.14),.95)                                   # nostril
    o=dk(stroke(ax,y,[(0,-46.5),(0,-53)],1.5,1.5,.8),(.22,.16,.15),.92); o=dk(stroke(ax,y,[(0,-53.2),(4,-54.2),(9.5,-57),(16,-59.6)],1.15,.12,.8)*lerp(1,.30,ss((ax-3)/8)),(.30,.24,.24),.82)   # the line under the nose, the mouth
    for P,w,k in (([(20.5,-43.4),(25,-42.0),(33.5,-38.6)],.95,.80),([(26,-37.6),(29.8,-35.6)],.7,.60),([(21.5,-47.6),(24.6,-47.2)],.6,.62),([(26.2,-46.8),(32.6,-44.4)],.95,.80),([(24.2,-52.0),(30.0,-50.4)],.9,.78),([(13,-50.2),(20.5,-50.6)],.4,.30),([(19,-56.4),(25,-55.4)],.55,.50)): o=dk(stroke(ax+rough*.8,y+rough*1.1,P,w*.55,w,.55)*np.clip(1+rough*.9,0,1.1),(.30,.23,.17),k)   # rows on the whisker pads
    o=dk(stroke(ax+rough,y,[(18.6,-15),(17.6,-21),(16.8,-27)],1.5,.6,1.6),(.52,.39,.29),.50)                                                # tear line
    ring=np.exp(-((np.hypot((ax-31.6)/12,(y+.4)/12.3)/KE-1.22)/.13)**2)[...,None]; o=lerp(o,o.mean(-1,keepdims=True)*c3(1.03,1.0,.97),ring*.5); o=o*(1+.20*ring)+ring*14
    # the eye: round, thick upper lid, amber, tall pupil, one soft window in it
    y,ax=yr,axr; clean=o.copy(); v=(y+.4)/KE-.4; an=np.arctan2(y,ax-31.6); fib=cv2.GaussianBlur((noise(S,S,7,9)+noise(S,S,14,10)).astype('float32'),(0,0),1.5)
    def blob(P,mirror=True):
        """closed smooth outline through P (mm): distance to its edge in mm, + inside"""
        n=len(P); P=(np.array(P,float)-(31.6,-.4))*KE+(31.6,-.4); t=np.linspace(0,n,n*24,endpoint=False); k=t.astype(int); f=(t-k)[:,None]; q=lambda d:P[(k+d)%n]; c=.5*(2*q(0)+(q(1)-q(-1))*f+(2*q(-1)-5*q(0)+4*q(1)-q(2))*f*f+(3*q(0)-q(-1)-3*q(1)+q(2))*f**3); m=np.zeros((S*2,S*2),'uint8')
        for s_ in ((1,-1) if mirror else (1,)): cv2.fillPoly(m,[np.int32(np.round(np.c_[(s_*c[:,0]/1000/FW/2+.5)*2*S,(FTOP-c[:,1]/1000)/FHH*2*S]))],255)
        d=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(255-m,cv2.DIST_L2,5); return cv2.GaussianBlur(cv2.resize(d,(S,S),interpolation=cv2.INTER_AREA),(0,0),1.0)*(2000*FW/(2*S))
    EY=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mata.json'))); out,op,pu,wi=[blob(EY[k]) for k in ('out','op','pu','win')]   # lids, seen eyeball, pupil, reflection: measured (mm), the same for both eyes, mirrored
    pm=((out>-3.0)*255).astype('uint8'); fil=cv2.inpaint(o.clip(0,255).astype('uint8'),pm,9,cv2.INPAINT_TELEA).astype('float32'); fil=cv2.GaussianBlur(fil,(0,0),2.2*g)+(noise(S,S,3,21)*3.0+noise(S,S,7,22)*3.5)[...,None]; o=lerp(o,fil,ss((out+3.4)/1.0)[...,None])   # the lids of the photo's own eye out
    hr=(gr(12,4,43)*9+gr(5,3,44)*7)[...,None]; o=lerp(o,lerp(c3(238,229,215)+hr,pc,ss((-out-1.2+rg*.8)/8.5)[...,None]),(ss((ax-22)/9)*ss((12-yr)/12)*ss((11+out)/4))[...,None])   # the white round the eye runs softly into the plain cheek
    o=dk(stroke(ax+rough*.5,yr,[(21.6,-9.0),(19.5,-11.5),(18.4,-14.6),(17.4,-18.4)],1.25,.75,1.3),(.36,.23,.15),.80)
    w=np.clip((ax-31.7)/12,-1,1); low_o=ss((-v-2)/8)                                                                                         # w: -1 toward the nose, +1 outside
    ir=lerp(c3(172,148,84),c3(202,176,134),ss((w+.75)/1.3)[...,None]); ir=lerp(ir,c3(200,168,114),(low_o*.6)[...,None])*(1+fib*.22)[...,None]; ir=lerp(ir,c3(128,132,84),(ss((2.6+pu)/2.6)*ss((.5-w)/.8)*.65)[...,None]); ir=lerp(ir,c3(150,136,104),(ss((1.6+pu)/1.6)*.45)[...,None]); ir=ir*(1-.42*ss((1.5-op)/1.5)*ss((v+7)/6))[...,None]
    rim=lerp(c3(150,118,84),c3(70,36,20),ss((-w-.05)/.5)[...,None]); rim=lerp(rim,c3(96,62,44),(ss((w-.45)/.35)*ss((v+7)/5))[...,None]); rim=lerp(rim,c3(14,7,5),ss((v-1.0)/4.5)[...,None])
    e=lerp(rim,ir,ss((op+.45)/.9)[...,None]); e=lerp(e,c3(6,10,14),ss((pu+.45)/1.0)[...,None]); e=lerp(e,c3(10,7,7),(ss((v-6.8)/1.6)*ss((.8-op)/1.2))[...,None])
    e=lerp(e,lerp(c3(146,160,180),c3(160,173,196),ss((v-.5)/6+fib*.35)[...,None]),(ss((wi+.45)/.95)*.96)[...,None])
    al=ss((out+.35)/.9); o=lerp(o,e,al[...,None]); o=lerp(o,cv2.GaussianBlur(o,(0,0),1.1*g),(al*.8)[...,None])
    base=o.copy(); PX=lambda p,q:(int((p/FW/2+.5)*S),int((FTOP-q)/FHH*S)); b8=clean.clip(0,255).astype('uint8')
    for s in (1,-1):
        m=np.zeros((S,S),'uint8'); w_,h_=int(.0155/FW/2*S),int(.0150/FHH*S); sx,sy=PX(s*.0335,.0310); cv2.ellipse(m,(sx,sy),(w_,h_),0,0,360,255,-1); x0,y0=sx-w_-3,sy-h_-3; b8=cv2.seamlessClone(b8[y0:sy+h_+3,x0:sx+w_+3].copy(),b8,m[y0:sy+h_+3,x0:sx+w_+3],PX(s*.0316,-.0002),cv2.NORMAL_CLONE)
    lid=b8.astype('float32'); edge=np.hypot(hx/.0720,np.where(hy>0,hy/.0560,hy/.0740)); al=ss((1-edge)*6.5); Image.fromarray(base.clip(0,255).astype('uint8')).save('out/muka_datar.png')
    def shut(k):   # k 0 open .. 1 closed: the lid comes down like a curtain
        c=base.copy()
        for s in (1,-1):
            gx=(hx-s*.0316)/(.0133*KE); gy=(hy-.0004)/(.0134*KE)-.03; yl=lerp(1.05,-.52,k)-.18*(1-gx**2)*k+.10*(1-gx**2)*(1-k); m=(ss((gy-yl)/.10)*ss((1.22-np.hypot(gx,gy))*6))[...,None]; low_=(ss((yl-gy)/.10)*ss((1.22-np.hypot(gx,gy))*6)*ss((k-.8)*6))[...,None]; c=lerp(c,lid*.96,np.maximum(m,low_)); ln=np.exp(-((gy-yl)/.085)**2)*ss((1.03-np.abs(gx))*6); c=lerp(c,np.array([38,28,24.]),np.clip(ln*.92,0,1)[...,None])
        return c
    save('face',base,al); save('half',shut(.42),al); save('blink',shut(1),al)
    e=A[140:560,190:500]; e=cv2.GaussianBlur(cv2.resize(e,(310,420)),(0,0),1.6); e=255*(e/255)**.50*1.02; l=e.mean(-1,keepdims=True); e=(l+(e-l)*.42)*.80+np.array([112,105,101]); save('ear',e)
if __name__=='__main__':
    import multiprocessing as mp
    with mp.Pool(4) as p:
        J=[p.apply_async(coat),p.apply_async(leg,('front',[(1560,1330),(1700,1560),(1745,1750),(1790,1950),(1800,2150),(1770,2290),(1790,2395)],[(2000,1330),(1985,1560),(1975,1750),(1960,1950),(1950,2150),(1955,2290),(1940,2395)],.60,0)),p.apply_async(leg,('hind',[(2640,1230),(2700,1480),(2800,1720),(2815,1850),(2800,1960),(2720,2100),(2690,2190)],[(3080,1230),(3110,1480),(3040,1700),(2985,1820),(2930,1960),(2890,2100),(2860,2190)],.66,0)),p.apply_async(tail),p.apply_async(face)]; [j.get() for j in J]
    # the first ring behind the head takes the picture place of the head next to it (weight 0): otherwise the whole face is squeezed into that strip
    nb={}
    for t in TRI.tolist():
        on=[i for i in t if FUV[i][2]>0]
        for i in t:
            if FUV[i][2]<=0 and on: nb.setdefault(i,set()).update(on)
    for i,q in nb.items(): FUV[i]=(*np.mean([FUV[k][:2] for k in q],0),0)
    A=ao(); json.dump(dict(v=np.round(V,5).ravel().tolist(),uv=np.round(np.array(UV,float),4).ravel().tolist(),fuv=np.round(np.array(FUV,float),4).ravel().tolist(),buv=np.round(np.array(BUV,float),4).ravel().tolist(),ao=np.round(A,3).tolist(),si=[ (w+[(0,0)]*4)[k][0] for w in W for k in range(4)],sw=[round((w+[(0,0)]*4)[k][1],4) for w in W for k in range(4)],tri=[TRI[MAT==m].ravel().tolist() for m in range(5)],bones=[[b,PAR[b],list(BONES[b])] for b in BN]),open('src/kucing7.json','w')); print(len(V),'points',len(TRI),'triangles, ao',A.min().round(2),A.mean().round(2))
    S=Image.new('RGB',(1720,900),(90,90,90)); x=0
    for n,w,h in (('coat',420,630),('front',170,450),('hind',170,450),('tail',110,450),('face',400,400),('half',400,400)):
        t=Image.open(P+f'k7_{n}.png').resize((w,h)); S.paste(t,(x,0),t.split()[3] if t.mode=='RGBA' else None); x+=w+8
    S.paste(Image.open(P+'k7_ear.png'),(900,460)); S.save('out/lihat.jpg',quality=92)
