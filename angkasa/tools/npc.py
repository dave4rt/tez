# The faces of the other people (nobody's face, made by a picture model, see reference/NPC.md)
#   python3 tools/npc.py budi [mei ...]     from foto/npc/<name>/{neutral,blink,shock,gape,angry,grin,sulk,bored}.jpg + titik.json -> public/npc/<name>_<expression>.jpg, skin colour into src/npc.json, sheet out/npc_<name>.jpg
#   titik.json = points per picture in pixels, written by tools/npc_titik.py (needs mediapipe), or by hand: eyeL eyeR nose lipT lip lipB chin wL wR (screen left, right; wL wR = edge of the face at the height of the eyes)
import numpy as np, cv2, os, sys, json, subprocess, tempfile
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W,H=1024,768; AMAX=110; Z0,Z1=1.38,1.64; ze,zn,zl,zc=1.521,1.485,1.4555,1.414
A,Z=np.meshgrid(((np.arange(W)+.5)/W*2-1)*AMAX,Z1-(np.arange(H)+.5)/H*(Z1-Z0)); A=A.astype("float32"); Z=Z.astype("float32"); B=abs(A)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); bl=lambda o,s:cv2.GaussianBlur(o,(0,0),s)
narrow=np.interp(Z,[1.40,1.414,1.43,1.46,1.485,1.55,1.60],[.45,.52,.72,.89,.98,.98,.86])
def lens(e=1.07):   # the same table as tools/faces.py: eyes keep their true shape, temples and cheeks are stretched to the head
    r2=np.minimum(((B-15)/15)**2+((Z-ze)/.017)**2,1); g=1+(e-1)*(1-r2)**1.5; A1=15+(B-15)*g; return np.interp(A1,[0,5,10,15,20,24,30,40,60,72,110],[0,.33,.68,1,1.34,1.56,1.70,1.83,1.94,1.99,2.05]),ze+(Z-ze)*g
def warp(im,t,b):
    """t = points of this picture, b = points of the resting face: eyes and widths always come from b, so that nothing moves but the expression"""
    l,r=np.array(b["eyeL"],float),np.array(b["eyeR"],float); m=(l+r)/2; E=np.linalg.norm(r-l)/2; ux=(r-l)/(2*E); uy=np.array([-ux[1],ux[0]]); d=lambda q,k:(np.array(q[k],float)-m)@uy; x_=lambda q,k:(np.array(q[k],float)-m)@ux
    xs,zz=lens(); buka=max(0,(d(t,"lipB")-d(t,"lipT"))-(d(b,"lipB")-d(b,"lipT")))/E
    kn=[(Z1,-(Z1-ze)/.0295*E),(ze,0),(zn,d(b,"nose"))]+([(zl,d(b,"lip"))] if buka<.12 else [(zl+.0085,(d(t,"lipT")))])+[(zc,d(t,"chin")),(Z0,d(t,"chin")+(zc-Z0)/.0295*E)]
    y=np.interp(-zz,[-q[0] for q in kn],[q[1] for q in kn]); cx=np.interp(y,[0,d(b,"nose"),d(t,"chin")],[0,x_(b,"nose"),x_(t,"chin")])*(1-np.clip(xs-1,0,1))
    e=np.where(A<0,abs(x_(b,"wL"))/E,abs(x_(b,"wR"))/E)/2; out=np.where(xs>1,1+(xs-1)*np.maximum(e*narrow*2-1,-.4),xs*np.minimum(1,.4+.6*narrow/.7)); x=np.sign(A)*out*E+cx
    return cv2.remap(im,(m[0]+x*ux[0]+y*uy[0]).astype("float32"),(m[1]+x*ux[1]+y*uy[1]).astype("float32"),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
skin=((B<44)&(Z<1.572)&(Z>1.425)&~((B<42)&(Z>1.505)&(Z<1.556))&~((B<30)&(Z<1.484))&~((B<13)&(Z>1.478)&(Z<1.494))).astype("float32")
def low(q,s=60): return np.maximum(bl(q*skin[...,None],s)/np.maximum(bl(skin,s),1e-3)[...,None],1)
def look(q,d): e=np.exp(-((B-15)/7.5)**4-((Z-ze)/.0062)**4); return cv2.remap(q,((A+d*e)/AMAX+1)/2*W-.5,(Z1-Z)/(Z1-Z0)*H-.5,cv2.INTER_LINEAR)
def lid(q,k):   # the lids come down: k = 1 shut, .5 half (tired)
    u=Z-(ze-.0015); h0,w=.0065,.0165; h1=h0+(.0011-h0)*k; t=abs(u); sq=np.where(t<h1,t*h0/h1,np.where(t<w,h0+(t-h1)*(w-h0)/(w-h1),t))*np.sign(u); m=np.clip(1.25-((B-15)/14)**2,0,1); m=m*m*(3-2*m); z2=ze-.0015*(t<w)+np.where(t<w,sq*m+u*(1-m),u-.0015); half=np.where(u>0,z2,Z) if k<1 else z2
    return cv2.remap(q,((A/AMAX+1)/2*W-.5).astype("float32"),((Z1-half)/(Z1-Z0)*H-.5).astype("float32"),cv2.INTER_LINEAR)
eyes=ss(B,46,35)*ss(Z,1.498,1.507)*ss(Z,1.566,1.555); mouth=ss(B,34,25)*ss(Z,1.420,1.430)*ss(Z,1.485,1.477); wide=ss(B,44,31)*ss(Z,1.402,1.412)*ss(Z,1.488,1.479)
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
def warna(p): q=cv2.imread(p)[...,::-1].astype(float); k=(B>45)&(B<70)&(Z>1.47)&(Z<1.51); return np.median(q[k],0)
J=HERE+"/src/npc.json"; N=json.load(open(J))
for n in sys.argv[1:]:
    D=f"{HERE}/foto/npc/{n}/"; t=json.load(open(D+"titik.json")); b=t["neutral"]; res={}
    for e in ("neutral","blink","shock","gape","angry","grin","sulk","bored"): 
        if e not in t:
            if e not in("blink","bored","shock"): print(n,"has no",e)   # blink and bored come from the resting face, shock takes the eyes of gape
            continue
        res[e]=warp(cv2.imread(D+e+".jpg")[...,::-1].astype("float32"),t[e],b)
    if "shock" not in res and "gape" in res: res["shock"]=res["gape"]
    base=res["neutral"]; tone=np.median(base[skin>0],0); L=low(base); T=(L+L[:,::-1])/2; T=tone*np.clip(T/tone,.8,1.15)**.6; base=np.clip(base*np.clip(T/L,.5,2),0,255); O={"neutral":base,"flat":base}
    for e,q in res.items():
        if e=="neutral": continue
        q=np.clip(q*np.clip(T/low(q),.5,2),0,255); m={"blink":eyes,"shock":eyes,"bored":eyes,"gape":np.maximum(eyes,wide),"grin":np.maximum(eyes,wide)}.get(e,np.maximum(eyes,mouth))[...,None]; tembok=((abs(q/np.maximum(q.sum(-1,keepdims=True),1)-T/T.sum(-1,keepdims=True)).sum(-1)>.12)&(B>31)&(Z<1.49)).astype("float32"); m=m*(1-np.clip(bl(cv2.dilate(tembok,np.ones((15,15))),5)*1.3,0,1))[...,None]; O[e]=base*(1-m)+q*m
    # clean forehead above the brows' own zone, dark (hair) at the very top; a bald head keeps its skin
    top=np.interp(B,[0,15,30,45,60,80],[1.588,1.583,1.568,1.552,1.535,1.50]); lim=np.interp(Z,[1.41,1.425,1.45,1.475,1.50],[26,38,56,70,80]); rm=((base.mean(-1)<.74*T.mean(-1))&(Z>1.551)&~((B<34)&(Z<1.556))).astype("float32"); rm=1-np.clip(bl(cv2.dilate(rm,np.ones((25,25))),5)*1.2,0,1)   # the hair of the photo goes, the model has its own
    c1=base/np.maximum(base.sum(-1,keepdims=True),1); c2=T/T.sum(-1,keepdims=True); li=base.mean(-1)/T.mean(-1); bg=(((abs(c1-c2).sum(-1)>.13)&(B>19)|(abs(li-1)>(.05 if N[n].get("mulus") else .16))&(B>(31 if N[n].get("mulus") else 38)))&(Z<1.478)).astype("float32"); bg=1-np.clip(bl(cv2.dilate(bg,np.ones((21,21))),7)*1.3,0,1)   # wall, hair or shirt beside a narrow jaw is no skin
    f=(np.clip((lim-B)/16,0,1)*ss(Z,1.402,1.418)*ss(Z,top+.003,top-.009)*np.where(Z>1.551,rm,1)*bg)[...,None]; hz=(ss(Z,1.6,1.606)*(N[n]["rambut"]!="botak"))[...,None]; hr=np.array(N[n]["warna"])*255*.8
    for e in O: O[e]=(O[e]*f+T*(1-f))*(1-hz)+hr*hz
    if N[n].get("sipit"):   # very narrow eyes (user's wish for Ko Liang): the lids stand lower in every expression
        for e in O: O[e]=lid(O[e],N[n]["sipit"]*(.6 if e in("shock","gape") else 1))
    if "blink" not in O: O["blink"]=lid(O["flat"],1)
    if "bored" not in O: O["bored"]=lid(O["flat"],.62 if not N[n].get("sipit") else .5)
    KOSONG=[e for e in("shock","gape","angry","grin","sulk") if e not in O]
    for e in KOSONG: O[e]=O["flat"]   # no photo yet: the resting face stands in, so that the stage finds all files
    if KOSONG: print(n,"NOT READY, resting face instead:",*KOSONG)
    O["side"],O["side2"]=look(O["flat"],4),look(O["flat"],-4)
    X=tempfile.mkdtemp()+"/"; [cv2.imwrite(X+e+".png",np.clip(q,0,255).astype("uint8")[...,::-1]) for e,q in O.items()]; os.makedirs(HERE+"/public/npc",exist_ok=True); os.makedirs(HERE+"/out",exist_ok=True)
    r=subprocess.run([sys.executable,HERE+"/tools/muka.py",str(.75 if N[n]["wanita"] else 1.0)],env={**os.environ,"WAJAH":X,"KELUAR":f"{HERE}/public/npc/{n}_"},capture_output=True,text=True); print(n,(r.stdout+r.stderr).strip()[-300:])
    k=lin(warna(f"{HERE}/public/npc/{n}_flat.jpg"))/lin(warna(HERE+"/public/face_flat.jpg")); N[n]["kulit"]=[round(float(v),3) for v in k]; json.dump(N,open(J,"w"),indent=1)
    s=np.zeros((3*288,4*384,3),"uint8"); [s.__setitem__((slice(i//4*288,i//4*288+288),slice(i%4*384,i%4*384+384)),cv2.resize(cv2.imread(f"{HERE}/public/npc/{n}_{e}.jpg"),(384,288))) for i,e in enumerate(["flat","bored","sulk","side","side2","blink","shock","angry","grin","gape"]) if os.path.exists(f"{HERE}/public/npc/{n}_{e}.jpg")]; cv2.imwrite(f"{HERE}/out/npc_{n}.jpg",s)
