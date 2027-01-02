# python tools/check.py out/silent.mp4   -> errors per frame (scene facts, anatomy, slow zoom, loop, pixels), out/all_N.jpg with EVERY frame and out/hands_N.jpg with magnified hands and feet. Exit 1 on errors.
import re, json, os, subprocess, sys, numpy as np
V=sys.argv[1]; dry=V.endswith(".json"); pj=V if dry else V.replace(".mp4",".probe.json"); P=json.load(open(pj)) if os.path.exists(pj) else []; E,Wn=[],[]
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor
O=os.path.dirname(V) or "."; PB={p["f"]:p for p in P}; FT=ImageFont.load_default(20); SW,SH,per=150,267,60
for g in os.listdir(O) if not dry else []:
    if g.startswith(("all_","hands_")) and g.endswith(".jpg"): os.remove(f"{O}/{g}")
# one pass over the video: tiny frames for the numbers, all_N.jpg = every frame, hands_N.jpg = magnified hands and feet
if not dry:
    small,sheet,crops=[],None,[]; EV=int(os.environ.get("HANDS_EVERY","5")); pool=ThreadPoolExecutor(3); jobs=[]
    def label(im,t): d=ImageDraw.Draw(im); d.rectangle((0,0,13*len(t)+4,24),fill="black"); d.text((3,0),t,fill="white",font=FT); return im
    ff=subprocess.Popen(["ffmpeg","-v","error","-i",V,"-vf","scale=720:1280:flags=neighbor","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE); n=0
    while True:
        b=ff.stdout.read(720*1280*3)
        if len(b)<720*1280*3: break
        im=Image.frombuffer("RGB",(720,1280),b); m=im.resize((SW,SH),Image.BOX); small.append(np.asarray(m.resize((54,96),Image.BOX),np.float32))
        if n%per==0:
            if sheet: jobs.append(pool.submit(sheet.save,f"{O}/all_{n//per}.jpg",quality=85))
            sheet=Image.new("RGB",(SW*12,SH*5))
        sheet.paste(label(m,str(n)),(n%per%12*SW,n%per//12*SH)); p=PB.get(n)
        if p and p.get("on") and (n%EV==0 or p.get("bad")):
            for k in ("handL","handR","footL","footR"):
                x,y,z,*_,dist=p["pts"][k]
                if k.startswith("foot") and n%(EV*3): continue
                if z<1 and abs(x)<.97 and abs(y)<.97:
                    c=max(70,min(260,150/max(.3,dist*np.tan(np.radians(p["fov"]/2))))); X,Y=(x+1)*360,(1-y)*640; q=im.crop((int(X-c),int(Y-c),int(X+c),int(Y+c))).resize((220,220),Image.LANCZOS); crops.append(label(q,f"{n} {k[:4]} {k[-1]}"+(" !" if p.get("bad") else "")))
        n+=1
    if sheet: jobs.append(pool.submit(sheet.save,f"{O}/all_{(n-1)//per+1}.jpg",quality=85))
    for k in range(0,len(crops),40):
        h=Image.new("RGB",(220*8,220*5)); [h.paste(q,(i%8*220,i//8*220)) for i,q in enumerate(crops[k:k+40])]; h.save(f"{O}/hands_{k//40+1}.jpg",quality=88)
    [j.result() for j in jobs]; raw=np.stack(small); N=len(raw)
else: N=len(P)
def runs(fs):
    o=[]
    for f in sorted(set(fs)):
        if o and f==o[-1][1]+1: o[-1][1]=f
        else: o.append([f,f])
    return ", ".join(str(a) if a==b else f"{a}-{b}" for a,b in o)
def err(fs,m): fs and E.append(f"{m}: frame {runs(fs)}")
def warn(fs,m): fs and Wn.append(f"{m}: frame {runs(fs)}")
cuts=set(); ev=set()
if not P: Wn.append("no probe data: add probe() to the scene, only pixels are checked")
else:
    miss=set(range(N))-{p["f"] for p in P}; err(miss,"no probe")
    for a,b in zip(P,P[1:]):
        if a["shot"]!=b["shot"] and not b.get("link"): cuts.add(b["f"])
    ev={e for p in P for e in p["events"]}
    inside=lambda q,m: q[2]<1 and abs(q[0])<m and abs(q[1])<m
    # camera: always alive, never wild. speed = apparent picture motion per second, in screen heights
    def mot(a,b): v=lambda p:np.array(p["look"]); c=lambda p:np.array(p["cam"]); return (np.degrees(np.arccos(np.clip(v(a)@v(b),-1,1)))/a["fov"]+np.linalg.norm(c(a)-c(b))/2)*30
    S={}
    for a,b in zip(P,P[1:]):
        if a["shot"]==b["shot"]: S.setdefault(a["shot"],[]).append((b["f"],mot(a,b)))
    # slow zoom: every shot must grow or shrink by at least 10 % (user's rule)
    Z={}
    for p in P: Z.setdefault(p["shot"],[]).append(p.get("span",0))
    for k,v in Z.items():
        if len(v)>20 and min(v)>0 and max(v)/min(v)<1.10: E.append(f"slow zoom under 10 % in shot {k+1} ({(max(v)/min(v)-1)*100:.0f} %)")
    # anatomy (body.ts): what no human body can do, and hands or tools that pass through things
    B={}
    for p in P:
        for m in p.get("bad",[]): B.setdefault(m,[]).append(p["f"])
    for m,fs in B.items(): (err if len(fs)>3 else warn)(fs,"ANATOMY "+m)   # 3 frames or less: nobody sees it, do not render again for it
    # what must be whole in the picture (probe: must), and labels (Callout in kit.ts): whole, clear of the captions, pointing at something visible, at most two per film
    M={}
    for p in P:
        for k in p.get("cut",[]): M.setdefault(f"MUST BE SEEN WHOLE but is cut off: {k}",[]).append(p["f"])
        for l in p.get("labels",[]):
            x0,y0,x1,y1=l["box"]; to=l.get("to")
            if x0<.02 or x1>.98 or y0<.05 or y1>.62: M.setdefault(f"label {l['t']} leaves the safe area",[]).append(p["f"])
            if to and not(.02<to[0]<.98 and .02<to[1]<.95): M.setdefault(f"label {l['t']} points at something outside the picture",[]).append(p["f"])
    for m,fs in M.items(): err(fs,m)
    names=sorted({l["t"] for p in P for l in p.get("labels",[])}); len(names)>2 and Wn.append(f"{len(names)} labels {names}: keep one or two, for words the viewer does not know")
    if not any("bad" in p for p in P): E.append("no anatomy data: pass bad: anatomy(actor, tools) to probe()")
    loop=max(p.get("loop",0) for p in P); pairs=list(zip(P,P[1:]))+([(P[-1],{**P[0],"f":P[-1]["f"]+1,"link":True})] if loop else [])
    for a,b in pairs:
        if b["f"] in cuts or not(a["on"] and b["on"] and "pts" in a): continue
        for k,lim in (("handL",.3),("handR",.3),("footL",.3),("footR",.3),("loarmL",.22),("loarmR",.22)):
            q=float(np.linalg.norm(np.subtract(a["pts"][k][3:6],b["pts"][k][3:6])))
            if q>lim: E.append(f"{k.replace('loarm','elbow ')} jumps {q:.2f} m in one frame: frame {b['f']%N}")
        for k in a.get("turn",{}):   # a hand that turns over from one frame to the next
            q=2*np.degrees(np.arccos(min(1,abs(float(np.dot(a["turn"][k],b["turn"][k]))))))
            if q>45: Wn.append(f"{k} turns {q:.0f} deg in one frame: frame {b['f']%N}")
    for k,v in S.items():
        m=float(np.median([x for _,x in v]))
        if m<.012: E.append(f"camera is static in shot {k+1} (speed {m:.3f})")
        elif m>.6: Wn.append(f"camera is busy all through shot {k+1} (speed {m:.2f})")
    warn([p["f"] for p in P if p["on"] and p["up"]<-.2],"character upside down: hard to read")
    base=lambda q: re.findall(r"[a-z]+\d?",q)[1 if ">" in q else 0]; run=[]   # expressions: all are allowed, but one that stays shorter than 10 frames looks like a flicker
    for p in P:
        b=base(p["face"]); b="flat" if b=="blink" else b
        if run and run[-1][0]==b: run[-1][2]=p["f"]
        else: run.append([b,p["f"],p["f"]])
    warn([a for b,a,z in run[1:-1] if z-a<9],"expression shorter than 10 frames, looks like a flicker"); print("expressions:",", ".join(f"{b} {a}" for b,a,z in run))
    need=[p for p in P if p["needs"]!="none"]; face=[p for p in P if p["needs"]=="face"]
    err([p["f"] for p in need if not p["on"]],"CHARACTER MISSING")
    body=[p for p in P if p["needs"]=="body"]; err([p["f"] for p in body if p["on"] and not (inside(p["head"],1.02) and inside(p["hipN"],1.02))],"head or hips out of frame")
    err([p["f"] for p in face if p.get("hidden",0)>=2],"FACE COVERED by an object"); warn([p["f"] for p in face if p.get("hidden",0)==1],"face partly covered")
    err([p["f"] for p in face if not inside(p["head"],.92)],"face out of frame")
    err([p["f"] for p in face if p["facing"]<.62],"face turned away or seen from above/below"); warn([p["f"] for p in face if p["facing"]<.8],"face at a steep angle"); warn([p["f"] for p in face if p["size"]>.62],"face too close, cut off"); warn([p["f"] for p in face if p["size"]<.12],"face small")
    err([p["f"] for p in P if p["lens"]<.22],"limb in the lens"); err([p["f"] for p in P if p["low"]<-.06],"limb through the floor")
    warn([p["f"] for p in face if abs(p["head"][1]+.36)<p["size"]*.55],"caption over the mouth or eyes")
    for a,b in zip(P,P[1:]):
        if b["f"] in cuts or b["f"]!=a["f"]+1: continue
        if a["on"]!=b["on"]: E.append(f"character pops in or out inside a shot: frame {b['f']}")
        if np.linalg.norm(np.subtract(a["hip"],b["hip"]))>.4: E.append(f"character teleports: frame {b['f']}")
    L=np.array([[i]+[c for c in (e-s,)] for i,(s,e) in enumerate(zip([0]+sorted(cuts),sorted(cuts)+[N]))]); err([int(sorted([0]+list(cuts))[i]) for i,l in L if l<8],"shot shorter than 8 frames starts at")
if not dry:
    d=np.abs(np.diff(raw,axis=0)).mean((1,2,3)); near=lambda f,S,k: any(0<=f-s<=k for s in S)
    for i in range(1,N-1):
        skip=np.abs(raw[i+1]-raw[i-1]).mean()
        if min(d[i-1],d[i])>9 and skip<.45*min(d[i-1],d[i]): E.append(f"single odd frame (flicker): frame {i}")
    err([i for i in range(N) if raw[i].std()<9],"blank frame"); err([i for i in range(N) if raw[i].mean()<6 or raw[i].mean()>247],"black or white frame")
    lum=raw.mean((1,2,3))
    for c in sorted(cuts):   # a wall or a light that switches one frame late
        if c+2<N and abs(lum[c]-lum[c+1])>8 and abs(lum[c+1]-lum[c+2])<.3*abs(lum[c]-lum[c+1]): E.append(f"first frame after the cut has other light than the next one (flash): frame {c}")
    med=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]); warn([i+1 for i in range(len(d)) if d[i]>max(14,5*med[i]) and not near(i+1,cuts,0) and not near(i+1,ev,4)],"sudden jump, not a cut or a listed event")
    r=0
    for i,x in enumerate(d):
        r=r+1 if x<.12 else 0
        if r==12: Wn.append(f"picture frozen from frame {i-10}")
    if os.path.exists("public/voice.wav"):   # user's rule: the film ends with the last word, the way back to frame 0 happens under the last words
        # -32 dB: the last taps of a rolled R, an S or a T are quiet but heard
        v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","public/voice.wav","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,"<f4"); e=np.array([np.sqrt((v[i:i+400]**2).mean()) for i in range(0,len(v)-400,400)]); hot=np.where(e>.025*np.percentile(e,95))[0]; ve=(hot[-1]+1)/4; print(f"NARRATION ends at frame {ve:.1f}, film at {len(raw)}")
        if len(raw)-ve>2.5: E.append(f"the film runs {len(raw)-ve:.1f} frames on after the last word: set END to {int(np.ceil(ve))} and start the way back to frame 0 earlier")
        if ve-len(raw)>.2: E.append(f"the last word is cut off: it needs END = {int(np.ceil(ve))}")
    if P and loop:
        a,b=np.abs(raw[-1]-raw[0]).mean(),float(np.median(np.r_[d[:8],d[-8:]])); print(f"LOOP last frame -> first frame: {a:.1f}, normal step near the ends: {b:.1f}")
        if a>max(3,2.2*b): E.append(f"loop is not seamless: the jump from the last frame to frame 0 is {a/max(b,.1):.1f}x a normal step")
if not dry:   # the face, held still and compared frame by frame (tools/wajah.py)
    FJ=V.replace(".mp4",".wajah.json")
    if os.path.exists(FJ): sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import wajah; e2,w2,n2=wajah.check(V,FJ); E+=e2; Wn+=w2; print(f"FACE CHECK: {n2} faces looked at, {len(e2)} errors")
    else: E.append("no face facts (.wajah.json next to the video): render with the current tools/render.mjs and src/Stage.tsx")
for e in E: print("ERROR  ",e)
for w in Wn: print("warning",w)
if dry: print(f"{N} frames probed, {len(E)} errors, {len(Wn)} warnings (no pictures yet)"); sys.exit(bool(E))
print(f"{N} frames, {len(E)} errors, {len(Wn)} warnings. Now LOOK: all_*.jpg = every frame, hands_*.jpg = hands and feet magnified ('!' = flagged)."); sys.exit(bool(E))
