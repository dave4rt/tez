# MakeHuman CC0 body + clothes -> low-poly skinned GLB (run: OUTFIT=sweater blender -b --python build_man.py -> public/man_<outfit>.glb; tools/outfits.sh builds all)
import bpy, json, os, re, mathutils
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=os.environ.get("ASSETS",HERE+"/assets"); MH=A+"/mh/makehuman/data"; PK=A+"/mhpack"; PUB=HERE+"/public"; KIND=os.environ.get("OUTFIT","sweater"); HAIR=os.environ.get("HAIR",""); WOMAN=os.environ.get("BODY","")=="w"; NAME=KIND+("_"+HAIR if HAIR else "")+("_w" if WOMAN else ""); OUT=HERE+"/out/build_"+NAME; os.makedirs(OUT,exist_ok=True)
import shutil
for n in ("body","sweater"): shutil.copy(f"{PUB}/{n}.png",OUT)
shutil.copy(HERE+"/foto/wajah/neutral.png",OUT+"/face_neutral.png")
# garment, tint (r,g,b multiply after desaturating by k) for trousers+top
SUITS={"sweater":("male_casualsuit02",None),"police":("male_casualsuit01",(.42,.52,.85,.8)),"doctor":("male_casualsuit05",(2.6,2.6,2.6,1)),"suit":("male_elegantsuit01",None),"worker":("male_worksuit01",None),"shirt":("male_casualsuit03",None),"denim":("male_casualsuit01",(1.5,1.1,.85,.75)),"jacket":("male_casualsuit05",None),"mandi":("male_casualsuit02",None),"pasien":("male_casualsuit06",(1,1,1,1)),"istri":("female_casualsuit01",(1,1,1,1)),"ibu":("female_elegantsuit01",(1,1,1,1))}   # mandi = bathing: bare chest, swimming shorts, barefoot
GARMENT,TINT=SUITS[KIND]
bpy.ops.wm.read_factory_settings(use_empty=True)
def obj(path):
    v,vt,f=[],[],[]; g=""; groups=[]
    for l in open(path):
        p=l.split()
        if not p: continue
        if p[0]=="v": v.append([float(x) for x in p[1:4]])
        elif p[0]=="vt": vt.append((float(p[1]),float(p[2])))
        elif p[0]=="g": g=p[1]
        elif p[0]=="f":
            f.append([tuple(int(y) if y else 0 for y in (x.split("/")+["0"])[:2]) for x in p[1:]]); groups.append(g)
    return v,vt,f,groups
base,_,_,_=obj(MH+"/3dobjs/base.obj")
def target(n,k):
    for l in open(f"{MH}/targets/macrodetails/{n}.target"):
        if l[0]=="#" or not l.strip(): continue
        i,x,y,z=l.split(); i=int(i); base[i][0]+=k*float(x); base[i][1]+=k*float(y); base[i][2]+=k*float(z)
target("asian-male-young",1); target("universal-male-young-averagemuscle-averageweight",0.65); target("universal-male-young-averagemuscle-maxweight",0.35)
if WOMAN:   # a woman's body up to the neck, the head stays the one the faces are made for (tools/npc.py). Same height here, the film makes her smaller (NPC in src/npc.ts)
    male=[p[:] for p in base]; base[:]=[p[:] for p in obj(MH+"/3dobjs/base.obj")[0]]
    target("asian-female-young",1); target("universal-female-young-averagemuscle-averageweight",0.75); target("universal-female-young-averagemuscle-minweight",0.25)
    J_=json.load(open(MH+"/rigs/default.mhskel"))["joints"]; B_=json.load(open(MH+"/rigs/default.mhskel"))["bones"]; nj=lambda b,n:[sum(b[i][k] for i in J_[B_[n]["head"]])/len(J_[B_[n]["head"]]) for k in range(3)]
    fm=min(p[1] for p in male[:13380]); ff=min(p[1] for p in base[:13380]); a,b=nj(male,"neck01"),nj(base,"neck01"); q=(a[1]-fm)/(b[1]-ff); print("WOMAN scale",round(q,4))
    for i,p in enumerate(base):
        w=[p[0]*q,(p[1]-ff)*q+fm,(p[2]-b[2])*q+a[2]]; h=(male[i][1]-fm)*.1; near=abs(male[i][0])<1.35; k=min(1,max(0,(h-1.345)/.055)) if near else 0; k=k*k*(3-2*k); base[i]=[w[c]*(1-k)+male[i][c]*k for c in range(3)]
W=json.load(open(MH+"/rigs/default_weights.mhw"))["weights"]; SK=json.load(open(MH+"/rigs/default.mhskel")); B=SK["bones"]
# collapse 163 bones to a PS1-size set
KEEP={"root":"hips","spine03":"spine","spine01":"chest","neck01":"neck","head":"head","jaw":"jaw"}
for s in "LR":
    KEEP.update({f"shoulder01.{s}":f"clav.{s}",f"upperarm01.{s}":f"uparm.{s}",f"lowerarm01.{s}":f"loarm.{s}",f"wrist.{s}":f"hand.{s}",f"upperleg01.{s}":f"upleg.{s}",f"lowerleg01.{s}":f"loleg.{s}",f"foot.{s}":f"foot.{s}"})
# fingers: four move together (proximal fingA, rest fingB) + thumb, so that he can grip a tool. palm.* carries no weight: it marks the side the palm faces
FING={f"finger{i}-{j}.{s}":(f"fingA.{s}" if j==1 else f"fingB.{s}") for i in (2,3,4,5) for j in (1,2,3) for s in "LR"}; FING.update({f"finger1-{j}.{s}":f"thumb.{s}" for j in (2,3) for s in "LR"})
def up(b):
    if b in FING: return FING[b]
    while b and b not in KEEP: b=B[b]["parent"]
    return KEEP[b or "root"]
vw=[{} for _ in base]
for b,l in W.items():
    n=up(b)
    for i,w in l: vw[i][n]=vw[i].get(n,0)+w
def jp(j):
    idx=SK["joints"][j]; return [sum(base[i][k] for i in idx)/len(idx) for k in range(3)]
S=0.1; feet=min(p[1] for p in base[:13380])
co=lambda p:(p[0]*S,-p[2]*S,(p[1]-feet)*S)
arm=bpy.data.armatures.new("rig"); ao=bpy.data.objects.new("rig",arm); bpy.context.collection.objects.link(ao)
bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode="EDIT")
for b,n in KEEP.items():
    e=arm.edit_bones.new(n); e.head=co(jp(B[b]["head"])); e.tail=(mathutils.Vector(e.head)+mathutils.Vector((0,0,0.08)))
for b,n in KEEP.items():
    if b!="root": arm.edit_bones[n].parent=arm.edit_bones[up(B[b]["parent"])]
for s in "LR":
    J=lambda n:mathutils.Vector(co(jp(B[f"{n}.{s}"]["head"]))); avg=lambda k:sum((J(f"finger{i}-{k}") for i in (2,3,4,5)),mathutils.Vector())/4
    a,b=avg(1),avg(2); n=(J("finger5-1")-J("finger2-1")).cross(b-a).normalized(); n=n if n.z<0 else -n
    for name,h,par in ((f"fingA.{s}",a,f"hand.{s}"),(f"fingB.{s}",b,f"fingA.{s}"),(f"thumb.{s}",J("finger1-2"),f"hand.{s}"),(f"palm.{s}",a+n*.05,f"hand.{s}"),(f"knuckle.{s}",a+(J("finger5-1")-J("finger2-1")).normalized()*.05,f"hand.{s}")):
        e=arm.edit_bones.new(name); e.head=h; e.tail=h+mathutils.Vector((0,0,.03)); e.parent=arm.edit_bones[par]
bpy.ops.object.mode_set(mode="OBJECT")
def fit(path):
    sc={}; vs=[]; mode=""; dele=set()
    for l in open(path):
        p=l.replace(" - ","-").split()
        if not p or p[0][0]=="#": continue
        if p[0] in("x_scale","y_scale","z_scale"): sc[p[0][0]]=abs(base[int(p[1])]["xyz".index(p[0][0])]-base[int(p[2])]["xyz".index(p[0][0])])/float(p[3]); continue
        if p[0]=="verts": mode="v"; continue
        if p[0]=="delete_verts": mode="d"; continue
        if mode=="v" and re.match(r"^\d",p[0]):
            if len(p)==1: vs.append(([int(p[0])]*3,[1,0,0],[0,0,0]))
            else: vs.append(([int(x) for x in p[:3]],[float(x) for x in p[3:6]],[float(x) for x in p[6:9]] if len(p)>=9 else [0,0,0]))
        elif mode=="d":
            for t in p:
                if not re.match(r"^\d",t): mode=""; break
                a=t.split("-"); dele.update(range(int(a[0]),int(a[-1])+1))
    pos,ws=[],[]
    for idx,bc,off in vs:
        pos.append([sum(base[i][k]*w for i,w in zip(idx,bc))+off[k]*sc.get("xyz"[k],1) for k in range(3)])
        d={}
        for i,w in zip(idx,bc):
            for n,x in vw[i].items(): d[n]=d.get(n,0)+max(w,0)*x
        ws.append(d)
    return pos,ws,dele,vs
def tex(src,name,size):
    im=bpy.data.images.load(src); im.scale(size,size)
    if name=="hair" and not HAIR:   # his own hair below the beanie: strands instead of a black patch
        import numpy as np
        a=np.array(im.pixels[:]).reshape(size,size,4); l=a[...,:3].mean(-1); l=l/max(np.median(l[a[...,3]>.39]),.024); a[...,:3]=np.clip(np.clip(l,0,3)[...,None]**.9*np.array([66,56,50])/255,0,1); im.pixels[:]=a.ravel().tolist()
    im.filepath_raw=f"{OUT}/{name}.png"; im.file_format="PNG"; im.save(); return im
def tint(im):
    import numpy as np
    n=im.size[0]; a=np.array(im.pixels[:]).reshape(n,n,4); r,g,b,k=TINT; l=a[...,:3].mean(-1,keepdims=True)
    if KIND=="doctor": q=np.clip(.80+.9*(l-.33),.62,.93)*np.array([1,1,.98]); y,x=np.mgrid[0:n,0:n]/n; jeans=((y<.45)&(x<.6))[...,None]; q=np.where(jeans,l*np.array([.5,.55,.65]),q)
    elif KIND=="pasien":   # hospital pyjamas: pale mint with small darker dots, top and trousers alike
        y,x=np.mgrid[0:n,0:n]; d=(((x%16)-4)**2+((y%16)-4)**2<4)|((((x+8)%16)-4)**2+(((y+8)%16)-4)**2<4); up=(np.mgrid[0:n,0:n][0]/n>.46)[...,None]; q=np.clip(.86+.5*(np.where(up,.86,np.where(l<.72,l+.22,l))-.8),.62,.97)*np.array([.76,.93,.92]); q=np.where(d[...,None],q*np.array([.55,.78,.82]),q)
    elif KIND=="istri":    # warm yellow top, jeans stay
        y=np.mgrid[0:n,0:n][0]/n; top=(y>.572)[...,None]; x=np.mgrid[0:n,0:n][1]/n; sl=((x>.72)&(y<=.572))[...,None]; m=np.median(l[top]); q=np.where(top|sl,np.clip(.80+.35*(np.clip(l,m-.08,m+.05)-.35),.6,1)*np.array([.98,.72,.16]),a[...,:3])
    elif KIND=="ibu":      # plum blouse with light stripes, dark skirt
        red=(a[...,0]-a[...,1])[...,None]; q=np.clip(np.where(l>.42,np.array([.93,.86,.90]),np.array([.47,.22,.43])*(.75+1.2*l)),0,1); y=np.mgrid[0:n,0:n][0]/n; x=np.mgrid[0:n,0:n][1]/n; q=np.where(((y>.462)&(x<.78))[...,None],np.array([.22,.20,.30])*(.8+l),q)
    else: q=np.clip((a[...,:3]*(1-k)+l*k)*np.array([r,g,b]),0,1)
    a[...,:3]=q; im.pixels[:]=a.ravel().tolist(); im.save()
def knit(o):
    """top half of the garment -> own material, pattern wrapped round body and sleeves; the neckline grows into a mock neck"""
    import bmesh, math
    me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); dl=bm.verts.layers.deform.verify(); G={g.index:g.name for g in o.vertex_groups}; ng=(o.vertex_groups.get("neck") or o.vertex_groups.new(name="neck")).index
    seen=set(); top=set()
    for v0 in bm.verts:
        if v0 in seen: continue
        st=[v0]; comp=[]; seen.add(v0)
        while st:
            v=st.pop(); comp.append(v)
            for e in v.link_edges:
                w=e.other_vert(v)
                if w not in seen: seen.add(w); st.append(w)
        if max(v.co.z for v in comp)>1.25: top.update(comp)
    # open neckline loop
    loop=[e for e in bm.edges if e.is_boundary and all(v in top and v.co.z>1.3 and abs(v.co.x)<.14 for v in e.verts)]
    nb=[mathutils.Vector(co(p)) for p in base[:13380]]; collar=set()
    print("NECKLINE",len(loop),"edges")
    for h,gap in ((1.372,.014),(1.398,.011),(1.414,.012),(1.412,.004)):
        ring=[p for p in nb if abs(p.z-(h-.012))<.012 and abs(p.x)<.09]; cx=0; cy=(min(p.y for p in ring)+max(p.y for p in ring))/2; rx=max(abs(p.x) for p in ring)+gap; ry=(max(p.y for p in ring)-min(p.y for p in ring))/2+gap; rx=min(rx,.078); ry=min(ry,.082)
        ex=bmesh.ops.extrude_edge_only(bm,edges=loop)["geom"]; vs=[g for g in ex if isinstance(g,bmesh.types.BMVert)]; loop=[g for g in ex if isinstance(g,bmesh.types.BMEdge)]; collar.update(g for g in ex if isinstance(g,bmesh.types.BMFace)); top.update(vs)
        for v in vs:
            a=math.atan2(v.co.x-cx,-(v.co.y-cy)); v.co=(cx+rx*math.sin(a),cy-ry*math.cos(a),h-.012*math.cos(a)); d=v[dl]; [d.__delitem__(k) for k in list(d.keys())]; k=(h-1.36)/.055; d[ng]=min(1,.45+.5*k); d[o.vertex_groups["chest"].index]=1-min(1,.45+.5*k)
    bm.normal_update(); uv=bm.loops.layers.uv.active; bmesh.ops.recalc_face_normals(bm,faces=[f for f in bm.faces if all(v in top for v in f.verts)])
    for f in collar:
        c=f.calc_center_median(); out=f.normal.x*c.x+f.normal.y*(c.y-cy)
        if out<0 and c.z<1.4125: f.normal_flip()
    arm_=lambda v:sum(w for g,w in v[dl].items() if G.get(g,"").split(".")[0] in("uparm","loarm","hand"))
    sh={s:mathutils.Vector(co(jp(B[f"upperarm01.{s}"]["head"]))) for s in "LR"}; wr={s:mathutils.Vector(co(jp(B[f"wrist.{s}"]["head"]))) for s in "LR"}; hem=min(v.co.z for v in top)
    for f in bm.faces:
        if not all(v in top for v in f.verts): continue
        f.material_index=2 if f in collar else 1; f.smooth=True; c=f.calc_center_median(); s="L" if c.x>0 else "R"; ax=(wr[s]-sh[s]); L=ax.length; ax.normalize(); sleeve=sum(arm_(v) for v in f.verts)/len(f.verts)>.55
        if sleeve: e1=ax.cross(mathutils.Vector((0,1,0))).normalized(); e2=ax.cross(e1); ang=lambda p:math.atan2((p-sh[s]).dot(e1),(p-sh[s]).dot(e2))
        else: ang=lambda p:math.atan2(p.x,-(p.y+.0))
        a0=ang(c)
        for l in f.loops:
            p=l.vert.co; a=ang(p); a+=2*math.pi*round((a0-a)/(2*math.pi)); 
            if f in collar: l[uv].uv=(a/(2*math.pi)*4,.012+.07*min(1,max(0,(p.z-1.33)/.09)))
            elif sleeve: t=min(1,max(0,(p-sh[s]).dot(ax)/L)); l[uv].uv=(a/(2*math.pi)*3,.97*(1-t)*.93+.0)
            else: l[uv].uv=(a/(2*math.pi)*7,max(0,(p.z-hem)/(1.40-hem))*.96)
    bm.to_mesh(me); bm.free()
    for nm in ("sweater","collar"):
        m=bpy.data.materials.new(nm); m.use_nodes=True; t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(OUT+"/sweater.png"); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes["Principled BSDF"].inputs[0]); me.materials.append(m)
def shorts(o):
    """bathing: only the trousers stay, cut to swimming shorts with a waistband, wide at the hem, own picture (white leaves on orange)"""
    import bmesh, math, numpy as np
    bm=bmesh.new(); bm.from_mesh(o.data); seen=set()
    for v0 in list(bm.verts):
        if v0 in seen: continue
        st=[v0]; comp=[]; seen.add(v0)
        while st:
            v=st.pop(); comp.append(v)
            for e in v.link_edges:
                w=e.other_vert(v)
                if w not in seen: seen.add(w); st.append(w)
        if max(v.co.z for v in comp)>1.25: bmesh.ops.delete(bm,geom=comp,context="VERTS")
    LO,HI=.600,.948
    for z,n in ((LO,(0,0,-1)),(HI,(0,0,1))): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=n,clear_outer=True)
    bm.normal_update(); uv=bm.loops.layers.uv.active; mid=lambda p:.088 if p.x>0 else -.088
    for v in bm.verts:
        k=min(1,max(0,(.80-v.co.z)/.20)); c=mid(v.co); d=mathutils.Vector((v.co.x-c,v.co.y-.0,0)); L=d.length or 1
        inner=(v.co.x*(1 if c>0 else -1))<.035
        v.co+=d/L*(.006+(.004 if inner else .020)*k)
    for f in bm.faces:
        f.smooth=True; c=f.calc_center_median(); a0=math.atan2(c.x,-c.y)
        for l in f.loops:
            q=l.vert.co; a=math.atan2(q.x,-q.y); a+=2*math.pi*round((a0-a)/(2*math.pi)); l[uv].uv=(a/(2*math.pi)*2,min(.999,max(.001,(q.z-LO)/(HI-LO))))
    bm.to_mesh(o.data); bm.free()
    n=128; y,x=np.mgrid[0:n,0:n]/n; im=np.ones((n,n,4)); col=np.array([.93,.40,.08])*np.ones((n,n,1)); rng=np.random.RandomState(4)
    for i in range(7):   # leaves: five blades round a point, wrapped sideways
        cx,cy,r0,t0=(i*.31+.1)%1,.12+.70*((i*.37)%1),.10+.03*rng.rand(),rng.rand()*6; dx=(x-cx+.5)%1-.5; dy=y-cy; r=np.hypot(dx,dy); t=np.arctan2(dy,dx)+t0; m=r<r0*(.35+.65*np.abs(np.cos(t*2.5))**.6); col[m]=[.97,.93,.84]
    col[y>.90]=[.97,.93,.84]; col[(y>.935)&(y<.965)]=[.10,.30,.42]; col[y<.035]=[.97,.93,.84]
    im[...,:3]=col*(.93+.07*rng.rand(n,n,1)); t=o.data.materials[0].node_tree.nodes; img=[q for q in t if q.type=="TEX_IMAGE"][0].image; img.scale(n,n); img.pixels[:]=im.ravel().tolist(); img.save()
def shut_lips(o):
    import bmesh
    bm=bmesh.new(); bm.from_mesh(o.data); e=[e for e in bm.edges if e.is_boundary and all(1.44<v.co.z<1.4525 and v.co.y<-.12 and abs(v.co.x)<.03 for v in e.verts)]; n=bmesh.ops.holes_fill(bm,edges=e,sides=0)["faces"]; bmesh.ops.triangulate(bm,faces=n); print("LIPS closed with",len(n),"faces from",len(e),"edges"); bm.to_mesh(o.data); bm.free()
def make(name,objp,fitp,texp,size,ratio,hide=None,alpha=False,face=False):
    v,vt,f,_=obj(objp); pos,ws,dele,vs=fit(fitp)
    if hide: f=[q for q in f if not all(any(i in hide for i in vs[a-1][0]) for a,_ in q)]
    me=bpy.data.meshes.new(name); me.from_pydata([co(p) for p in pos],[],[[a-1 for a,_ in q] for q in f])
    uv=me.uv_layers.new(name="UVMap"); k=0
    for q in f:
        for _,t in q: uv.data[k].uv=vt[t-1] if t else (0,0); k+=1
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    for i,d in enumerate(ws):
        t=sum(d.values()) or 1
        for n,w in sorted(d.items(),key=lambda x:-x[1])[:4]:
            (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i],w/t,"REPLACE")
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes["Principled BSDF"]
    t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=tex(texp,name,size); m.node_tree.links.new(t.outputs[0],bs.inputs[0]); me.materials.append(m)
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o
    if name=="clothes" and TINT: tint(t.image)
    if name=="clothes" and KIND not in ("sweater","mandi"):
        nn=[v.normal.copy() for v in me.vertices]
        for v,q in zip(me.vertices,nn): v.co+=q*.004 # keeps skin from poking through
    if name=="body": shut_lips(o)
    if name=="clothes" and KIND=="sweater": knit(o)
    if name=="clothes" and KIND=="mandi": shorts(o); ratio=1
    if ratio<1:
        d=o.modifiers.new("d","DECIMATE"); d.ratio=ratio
        if name=="body": # the hands keep all their polygons: they have to close around things
            g=o.vertex_groups.new(name="keep"); H={q.index for q in o.vertex_groups if q.name.split(".")[0] in("hand","fingA","fingB","thumb")}; g.add([v.index for v in me.vertices if not any(w.group in H for w in v.groups)],1,"REPLACE"); d.vertex_group="keep"
        bpy.ops.object.modifier_apply(modifier="d")
        if name=="body": o.vertex_groups.remove(o.vertex_groups["keep"])
    for q in o.data.polygons: q.use_smooth=True
    if face: # front of the head -> second material with cylindrical UVs into the photo atlas (tools/faces.py)
        import math
        fm=bpy.data.materials.get("face") or bpy.data.materials.new("face"); fm.use_nodes=True
        if not fm.node_tree.nodes.get("ft"):
            n=fm.node_tree.nodes.new("ShaderNodeTexImage"); n.name="ft"; n.image=bpy.data.images.load(OUT+"/face_neutral.png"); fm.node_tree.links.new(n.outputs[0],fm.node_tree.nodes["Principled BSDF"].inputs[0])
        if name=="eyes": o.data.materials.clear()
        o.data.materials.append(fm); L=o.data.uv_layers[0].data
        ang=lambda c: math.degrees(math.atan2(c.x,-c.y-0.03))
        for p in o.data.polygons:
            cs=[o.data.vertices[i].co for i in p.vertices]
            if name=="eyes" or all(c.z>1.395 and abs(ang(c))<88 for c in cs):
                p.material_index=0 if name=="eyes" else 1
                for li,c in zip(p.loop_indices,cs): L[li].uv=((ang(c)/110+1)/2,(c.z-1.38)/0.26)
    o.parent=ao; a=o.modifiers.new("a","ARMATURE"); a.object=ao
    print("PART",name,len(o.data.vertices),"verts",sum(len(p.vertices)-2 for p in o.data.polygons),"tris"); return dele
C=PK+"/clothes/"
d1=make("clothes",f"{C}{GARMENT}/{GARMENT}.obj",f"{C}{GARMENT}/{GARMENT}.mhclo",f"{C}{GARMENT}/{GARMENT}_diffuse.png",256,0.34)
if KIND=="mandi": d1={i for i,p in enumerate(base[:13380]) if .655<(p[1]-feet)*S<.915 and abs(p[0])*S<.23}; d2=set()   # the skin under the shorts
else: d2=make("shoes",C+"shoes02/shoes02.obj",C+"shoes02/shoes02.mhclo",C+"shoes02/shoes02_diffuse.png",64,0.3)
make("body",PK+"/proxymeshes/male1591/male1591.obj",PK+"/proxymeshes/male1591/male1591.proxy",OUT+"/body.png",512,.9 if KIND=="mandi" else 0.6,hide=d1|d2,face=True)
H=HAIR or "short01"; import glob; HT=(glob.glob(f"{PK}/hair/{H}/*diffuse*.png")+glob.glob(f"{PK}/hair/{H}/*.png"))[0]; make("hair",f"{PK}/hair/{H}/{H}.obj",f"{PK}/hair/{H}/{H}.mhclo",HT,256 if HAIR else 512,.8 if HAIR else .4)
E=MH+"/eyes/low-poly/low-poly"
if os.path.exists(E+".obj"): make("eyes",E+".obj",E+".mhclo",MH+"/eyes/materials/brown_eye.png",64,1,face=True)
# the head gets the width of his face on the photos (the bare MakeHuman head is 35-45 % wider) and is a little less deep. Eyes stay where they are, the picture was fixed to the points before
import numpy as np
ZT=[1.39,1.42,1.44,1.46,1.48,1.50,1.52,1.55,1.58,1.61,1.65]; MW=[.052,.052,.0525,.066,.0775,.078,.078,.076,.072,.068,.050]; TW=[.052,.047,.0485,.0550,.0595,.0615,.0620,.0620,.0605,.0575,.044]
for o in [q for q in bpy.data.objects if q.type=="MESH" and q.name.split(".")[0] in("body","hair")]:
    for v in o.data.vertices:
        x,y,z=v.co; k=min(1,max(0,(z-1.398)/.03)); k=k*k*(3-2*k)
        if k<=0 or abs(x)>.12: continue
        M=np.interp(z,ZT,MW); T=np.interp(z,ZT,TW); fr=min(1,max(0,(-.045-y)/.035)); fr=fr*fr*(3-2*fr); T=T*(1-fr)+fr*np.interp(z,[1.39,1.405,1.42,1.44,1.46,1.48],[.030,.034,.0385,.0470,.0535,.0590]) if z<1.48 else T; c=.032+.0125*float(np.exp(-((z-1.52)/.022)**4))-.012*min(1,max(0,(1.455-z)/.025)); a=abs(x); n=a if a<c else (c+(a-c)*(T-c)/(M-c) if a<M else T+(a-M)*.75); a=a+(n-a)*k; v.co.x=a if x>0 else -a
        if y>-.09: v.co.y=y+((-.09+(y+.09)*.87)-y)*k
bpy.ops.export_scene.gltf(filepath=f"{PUB}/man_{NAME}.glb",export_format="GLB",export_animations=False,export_yup=True)
os.makedirs(HERE+"/out",exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=HERE+f"/out/man_{NAME}.blend")
print("HEIGHT",(max(p[1] for p in base[:13380])-feet)*S)
