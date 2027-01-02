# Fine expressions straight from the photos: python3 tools/muka_foto.py <photo folder>  -> foto/wajah/grin.png, gape.png, shock.png (1024x768, same map as the others), then python3 tools/muka.py. Needs foto/wajah/flat.png
# Teeth are made even (user's wish), lips and mouth keep their shape. The skin gets the light of the resting face, so the face does not change colour. Coordinates read at 1125 px width.
import sys, os, glob, numpy as np, cv2
U=sys.argv[1].rstrip("/")+"/"; HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DST=HERE+"/foto/wajah/"; W,H=1024,768
P={"grin":("bcb36e81",(430,1020),(692,1018),(556,1170),(562,1562),2.0,2.1),"gape":("298d61bd",(445,873),(733,868),(590,1035),(600,1462),2.0,1.86)}
f=lambda L,x:np.interp(x,*zip(*L)); ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); bl=lambda o,s:cv2.GaussianBlur(np.asarray(o,"float32"),(0,0),s)
def grid(k,x0,x1,y0,y1): X,Y=np.meshgrid(np.arange(int(x0*k),int(x1*k)),np.arange(int(y0*k),int(y1*k))); return X,Y,(X+.5)/k,(Y+.5)/k,(slice(Y[0,0],Y[-1,0]+1),slice(X[0,0],X[0,-1]+1))
def row(x,y,mid,w,ratio,a,b,up,col):   # one row of teeth: a = gum side, b = biting edge (curves), returns colour and cover
    e=[mid]
    for s in (1,-1):
        q=mid
        for r in ratio: q+=s*w*r; e.append(q)
    e=np.array(sorted(e)); i=np.clip(np.searchsorted(e,x)-1,0,len(e)-2); wd=e[i+1]-e[i]; u=(x-e[i])/wd*2-1; n=np.where(i>=len(ratio),i-len(ratio),len(ratio)-1-i)
    tall=np.array([0,-1.7,-.3,-1.6,-2.2,-2.6]+[-3]*9)[n]*(1 if up else .3); rnd=(2.0+.9*(n==2))*np.abs(u)**3.2+(1.4*(np.abs(u)>.86)*(np.abs(u)-.86)/.14)      # laterals a little shorter, corners rounded
    d=(b+tall-rnd-y) if up else (y-(b-tall+rnd)); inn=(y-a) if up else (a-y); cov=np.clip(d/1.1+.5,0,1)*np.clip(inn/1.5,0,1)
    v=np.clip(inn/np.maximum(inn+d,1),0,1); side=np.clip(np.abs(x-mid)/(w*4.6),0,1); hue=np.array([0,.012,-.03,-.012,-.02,-.03]+[-.03]*9)[n]
    sh=(1-.17*np.abs(u)**3)*(1-.70*side**1.7)*(.66+.34*ss(v,0,.42))*(1-.10*ss(v,.82,1))*(1+hue)+.075*np.exp(-((u+.18)/.30)**2-((v-.48)/.26)**2)*(1-side); gap=np.exp(-((1-np.abs(u))*wd/2/.75)**2)*.42
    c=np.array(col)*sh[...,None]*(1-gap[...,None]*np.array([.75,.95,1.])); dk=np.clip(1-sh,0,1)[...,None]; c=c*(1+dk*np.array([.10,-.09,-.10])); return c,cov[...,None]   # what lies in the shade takes the red of the mouth, not green
def put(I,c,cov): return I*(1-cov)+c*cov
def teeth(I,k,n):
    if n=="grin":
        top=[(426,1271),(445,1273),(470,1279),(510,1286),(550,1288),(590,1286),(630,1280),(670,1273),(686,1276)]; bot=[(426,1273),(440,1308),(455,1328),(470,1343),(490,1352),(520,1354),(560,1353),(580,1355),(620,1358),(640,1355),(654,1346),(672,1321),(686,1280)]; x0,x1=426,686
        X,Y,x,y,S=grid(k,x0-8,x1+8,1255,1372); T,B=f(top,x),f(bot,x); I0=I[S].copy(); c0=np.array([44,18,22.]); tong=np.exp(-((x-560)/52)**2-((y-1337)/17)**2)[...,None]; q=np.zeros_like(I0)+c0+tong*np.array([62,25,28.])                    # dark mouth with a hint of the tongue
        bite=[(426,1280),(470,1300),(510,1311),(560,1317),(610,1311),(650,1299),(686,1280)]; low=[(426,1322),(470,1337),(510,1341),(560,1342),(610,1341),(650,1334),(686,1318)]
        c,cov=row(x,y,560,28.5,(1,.80,.86,.74,.70,.62,.5,.5),T-1,f(bite,x),True,(214,199,176)); lo,cl=row(x,y,561,18.5,(1,1.05,1.12,1,1,.9,.8,.8),B+2,f(low,x),False,(176,158,138)); q=put(q,lo,cl); q=put(q,c,cov)
        q*=(.70+.30*ss(y-T,0,8))[...,None]; q=bl(q,.55*k); q+=np.random.default_rng(3).normal(size=x.shape+(1,))*2; m=np.clip(np.minimum(y-T,B-y)/2.2+.25,0,1)*(x>x0)*(x<x1); m=bl(m,.5*k)[...,None]; I[S]=I0*(1-m)+q*m
    else:
        cr=lambda L:[(470+a*250/476,1090+b*210/400) for a,b in L]; top=cr([(48,212),(60,198),(100,185),(150,172),(185,164),(225,165),(260,170),(310,183),(350,194),(400,214),(427,246)]); bot=cr([(48,214),(60,245),(80,275),(110,300),(135,312),(160,317),(250,319),(320,317),(350,308),(365,299),(400,275),(427,248)]); x0,x1=top[0][0],top[-1][0]
        X,Y,x,y,S=grid(k,x0-8,x1+8,1160,1275); T,B=f(top,x),f(bot,x); I0=I[S].copy(); lu=I0.mean(-1); ins=np.clip(np.minimum(y-T,B-y)/1.6+.4,0,1)*(x>x0)*(x<x1); dk=((lu<78)&(np.minimum(y-T,B-y)>1)).astype("float32"); d=bl(dk,9*k); inn=bl(I0*dk[...,None],9*k)/np.maximum(d,1e-3)[...,None]
        a=(ss(lu-inn.mean(-1),6,18)*ins); a=bl(cv2.dilate(a.astype("float32"),np.ones((int(3*k),)*2)),.8*k)*ins; q=I0*(1-a[...,None])+inn*a[...,None]
        c,cov=row(x,y,588,24,(1,.8,.85,.7,.6),T-1,T+np.interp(np.abs(x-588),[0,24,36,46],[7.6,6.6,3.4,-1]),True,(196,180,160)); q=put(q,bl(c,.4*k),bl(cov[...,0],.5*k)[...,None]*ins[...,None]); I[S]=q
    return I
z=1.64-(np.arange(H)+.5)/H*.26; a=((np.arange(W)+.5)/W*2-1)*110; A,Z=np.meshgrid(a,z); B=abs(A); ze,zn,zc=1.521,1.485,1.414
flat=cv2.cvtColor(np.clip(cv2.resize(cv2.imread(DST+"flat.png").astype("float32"),(W,H),interpolation=cv2.INTER_LANCZOS4),0,255),cv2.COLOR_BGR2RGB)
def lens(e): r2=np.minimum(((B-15)/15)**2+((Z-ze)/.017)**2,1); g=1+(e-1)*(1-r2)**1.5; A1=15+(B-15)*g; return np.interp(abs(A1),[0,5,10,15,20,24,30,40,60,72,110],[0,.33,.68,1,1.34,1.56,1.70,1.83,1.94,1.99,2.05]),ze+(Z-ze)*g
narrow=np.interp(Z,[1.40,1.414,1.43,1.46,1.485,1.55,1.60],[.45,.52,.72,.89,.98,.98,.86])
def sample(n):
    p,l,r,no,c,eL,eR=P[n]; I=cv2.cvtColor(cv2.imread(glob.glob(U+p+"*")[0]),cv2.COLOR_BGR2RGB).astype("float32"); k=I.shape[1]/1125; I=teeth(I,k,n); cv2.imwrite(HERE+f"/out/foto_{n}_gigi.jpg",np.clip(I,0,255).astype("uint8")[...,::-1])
    xs,Zl=lens(1.07); l,r,no,c=[np.array(q,float)*k for q in (l,r,no,c)]; m=(l+r)/2; E=np.linalg.norm(r-l)/2; ux=(r-l)/(2*E); uy=np.array([-ux[1],ux[0]]); dn,dc=(no-m)@uy,(c-m)@uy
    y=np.interp(-Zl,[-1.64,-ze,-zn,-zc,-1.38],[-(1.64-ze)/.0295*E,0,dn,dc,dc+(zc-1.38)/.0295*E]); cx=np.interp(y,[0,dn,dc],[0,(no-m)@ux,(c-m)@ux])*(1-np.clip(xs-1,0,1)); e=np.where(A<0,eL,eR)/2
    out=np.where(xs>1,1+(xs-1)*np.maximum(e*narrow*2-1,-.4),xs*np.minimum(1,.4+.6*narrow/.7)); x=np.sign(A)*out*E+cx; I=bl(I,E/70*1.0); return cv2.remap(I,(m[0]+x*ux[0]+y*uy[0]).astype("float32"),(m[1]+x*ux[1]+y*uy[1]).astype("float32"),cv2.INTER_CUBIC)
top=np.interp(B,[0,15,30,45,60,80],[1.583,1.578,1.565,1.548,1.53,1.49]); lim=np.interp(Z,[1.41,1.425,1.45,1.475,1.50],[26,38,56,70,80]); sk=((B<lim-12)&(Z<top)&(Z>1.420)&~((B<42)&(Z>1.505)&(Z<1.553))&~((B<30)&(Z>1.424)&(Z<1.486))&~((B<13)&(Z>1.478)&(Z<1.494))).astype("float32")
def light(q):
    out=np.zeros_like(q); got=np.zeros(q.shape[:2],"float32")
    for s in (28,56,120,240): d=bl(sk,s); v=bl(q*sk[...,None],s)/np.maximum(d,1e-6)[...,None]; w=np.clip(d/.35,0,1)*(1-got); out+=v*w[...,None]; got+=w
    return out/np.maximum(got,1e-6)[...,None]
Lf=light(flat); whole=(ss(B,60,46)*ss(Z,1.405,1.42)*ss(Z,1.56,1.55))[...,None]
for n in P: q=sample(n); q=np.clip(q*np.clip(Lf/light(q),.45,2.2),0,255); q=flat*(1-whole)+q*whole; cv2.imwrite(DST+n+".png",np.clip(q,0,255).astype("uint8")[...,::-1]); print("FOTO",n)
# shock (eyes wide, mouth shut) is the same photo as gape: its eyes and brows fine, the rest is the resting face
m=(ss(B,46,35)*ss(B,36,27)*ss(Z,1.498,1.507)*ss(Z,1.558,1.549))[...,None]; cv2.imwrite(DST+"shock.png",np.clip(flat*(1-m)+q*m,0,255).astype("uint8")[...,::-1])
