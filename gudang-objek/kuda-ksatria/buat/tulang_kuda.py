import bpy,numpy as np,mathutils,json
V=mathutils.Vector; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath="glb/98c3f1c4.glb"); S=bpy.context.scene
M=[o for o in bpy.data.objects if o.type=="MESH"]
for o in M: mw=o.matrix_world.copy(); o.parent=None; o.data.transform(mw); o.matrix_world=mathutils.Matrix()
for o in list(bpy.data.objects):
    if o.type!="MESH": bpy.data.objects.remove(o)
B=[o for o in M if o.name.endswith("008")][0]; Q=np.array([v.co for v in B.data.vertices])
def cx(y0,y1,z0,z1): m=(Q[:,0]>0)&(Q[:,1]>y0)&(Q[:,1]<y1)&(Q[:,2]>z0)&(Q[:,2]<z1); return float((Q[m,0].min()+Q[m,0].max())/2)
fx=cx(-.4,0,-.6,-.4); hx=cx(.8,1.2,-.7,-.5); print("INFO x kaki",fx,hx)
jo={"pinggul":(0,.95,.28),"badan":(0,.55,.28),"dada":(0,.05,.25),"leher1":(0,-.33,.33),"leher2":(0,-.58,.58),"kepala":(0,-.84,.80)}; en={"pinggul":(0,.55,.28),"badan":(0,.05,.25),"dada":(0,-.33,.33),"leher1":(0,-.58,.58),"leher2":(0,-.84,.80),"kepala":(0,-1.08,.48)}
par={"badan":"pinggul","dada":"badan","leher1":"dada","leher2":"leher1","kepala":"leher2"}
A=bpy.data.armatures.new("kuda"); R=bpy.data.objects.new("kuda",A); S.collection.objects.link(R); bpy.context.view_layer.objects.active=R; bpy.ops.object.mode_set(mode="EDIT")
def b(n,h,t,p=None):
    e=A.edit_bones.new(n); e.head,e.tail=V(h),V(t); e.parent=A.edit_bones[p] if p else None
for n in jo: b(n,jo[n],en[n],par.get(n))
for sd,s in(("L",1),("R",-1)):
    f=[(.10,-.36,.16),(.13,-.21,-.09),(fx,-.19,-.52),(fx,-.2,-.84),(fx,-.32,-1.0)]; h=[(.12,.86,.22),(.16,.70,-.02),(hx,1.02,-.43),(hx,1.0,-.83),(hx,.85,-1.0)]
    for k in range(4):
        g=lambda p:(p[0]*s,p[1],p[2]); b(f"F{sd}{k}",g(f[k]),g(f[k+1]),"dada" if k==0 else f"F{sd}{k-1}"); b(f"H{sd}{k}",g(h[k]),g(h[k+1]),"pinggul" if k==0 else f"H{sd}{k-1}")
bpy.ops.object.mode_set(mode="OBJECT")
# welded copy -> heat weights -> back by nearest vertex
C=B.copy(); C.data=B.data.copy(); S.collection.objects.link(C); bpy.ops.object.select_all(action="DESELECT"); C.select_set(True); bpy.context.view_layer.objects.active=C; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.object.mode_set(mode="OBJECT")
R.select_set(True); bpy.context.view_layer.objects.active=R; bpy.ops.object.parent_set(type="ARMATURE_AUTO"); nb=[x.name for x in A.bones]; W=np.zeros((len(C.data.vertices),len(nb)))
gi={g.index:nb.index(g.name) for g in C.vertex_groups if g.name in nb}
for v in C.data.vertices:
    for g in v.groups: W[v.index,gi[g.group]]=g.weight
print("INFO tanpa bobot",(W.sum(1)<.01).sum(),"dari",len(W)); P=np.array([v.co for v in C.data.vertices]); W/=np.maximum(W.sum(1,keepdims=True),1e-6)
kd=mathutils.kdtree.KDTree(len(P)); [kd.insert(p,i) for i,p in enumerate(P)]; kd.balance()
rigidb={}; 
for o in M:
    ns=8 if o is not B else 1; q=np.array([v.co for v in o.data.vertices]); w=np.zeros((len(q),len(nb)))
    for i,p in enumerate(q):
        for _,j,dd in kd.find_n(p,ns): w[i]+=W[j]/(dd+.01)
    if o.name in("defaultMaterial.001","defaultMaterial.007"):   # saddle, cloth: stiff on the back
        t=np.clip((q[:,1]-.3)/.35,0,1); w[:]=0; w[:,nb.index("badan")]=1
    w/=w.sum(1,keepdims=True); o.vertex_groups.clear()
    for k,n in enumerate(nb):
        if (w[:,k]>.004).any():
            g=o.vertex_groups.new(name=n)
            for i in np.where(w[:,k]>.004)[0]: g.add([int(i)],float(w[i,k]),"REPLACE")
    o.parent=R; m=o.modifiers.new("a","ARMATURE"); m.object=R
bpy.data.objects.remove(C)
for o in M: print("INFO",o.name,o.data.materials[0].name)
for m in bpy.data.materials: print("INFO mat",m.name,[ (l.from_node.image.name if l.from_node.type=="TEX_IMAGE" else l.from_node.type, l.to_socket.name) for l in m.node_tree.links][:8])
bpy.ops.export_scene.gltf(filepath="/home/user/agnes/semi/pub/kuda.glb",export_format="GLB",export_animations=False,export_yup=True,export_image_format="JPEG")
