import bpy,numpy as np,mathutils
V=mathutils.Vector; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath="glb/b7bba7ed.glb"); S=bpy.context.scene
A=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]
if A.animation_data: A.animation_data_clear()
for pb in A.pose.bones: pb.matrix_basis=mathutils.Matrix()
for b in A.data.bones: b.name=b.name.rsplit("_",1)[0].replace(" ","")
for o in list(bpy.data.objects):
    if o.type=="MESH" and (o.name.startswith("Icos") or any(m and "Spear" in m.name for m in o.data.materials)): bpy.data.objects.remove(o)
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
G=[o for o in bpy.data.objects if o.type=="MESH" and len(o.data.vertices)>5000][0]; D=[o for o in bpy.data.objects if o.type=="MESH" and o is not G][0]
print("INFO dark", [tuple(round(x,2) for x in (D.matrix_world@v.co)) for v in D.data.vertices][:3], [g.name for g in D.vertex_groups][:5], [g.name for g in G.vertex_groups][:6])
# own helmet = all faces held by the head bone
hi=[g.index for g in G.vertex_groups if g.name.startswith("Head")][0]; sel=[any(g.group==hi and g.weight>.6 for g in v.groups) for v in G.data.vertices]
bpy.context.view_layer.objects.active=G; bpy.ops.object.select_all(action="DESELECT"); G.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.object.mode_set(mode="OBJECT")
for p in G.data.polygons: p.select=all(sel[i] for i in p.vertices)
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="SELECTED"); bpy.ops.object.mode_set(mode="OBJECT")
H=[o for o in bpy.context.selected_objects if o is not G][0]; G.name="badan"; H.name="helm_lawan"; D.name="gelap"
def box(o): q=np.array([o.matrix_world@v.co for v in o.data.vertices]); return q.min(0).round(3),q.max(0).round(3)
print("INFO badan",box(G),"helm",len(H.data.vertices),box(H),"gelap",box(D))
# jousting helmet
old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath="glb/a4eea31d.glb"); N=[o for o in bpy.data.objects if o not in old]; ms=[o for o in N if o.type=="MESH"]
for o in ms: mw=o.matrix_world.copy(); o.parent=None; o.data.transform(mw); o.matrix_world=mathutils.Matrix()
bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in ms]; bpy.context.view_layer.objects.active=ms[0]; bpy.ops.object.join(); K=bpy.context.object
for o in N:
    try:
        if o.type!="MESH": bpy.data.objects.remove(o)
    except ReferenceError: pass
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0003); bpy.ops.object.mode_set(mode="OBJECT")
m=K.modifiers.new("d","DECIMATE"); m.ratio=.06; bpy.ops.object.modifier_apply(modifier="d"); K.name="helm_dia"; print("INFO helm_dia",len(K.data.vertices),box(K))
h0,h1=box(H); k0,k1=box(K); s=(h1[2]-h0[2])*1.12/(k1[2]-k0[2]); s=.33/(k1[2]-k0[2])
K.data.transform(mathutils.Matrix.Translation(V(((h0[0]+h1[0])/2,(h0[1]+h1[1])/2,h1[2]+.01)))@mathutils.Matrix.Rotation(3.14159265,4,"Z")@mathutils.Matrix.Scale(s,4)@mathutils.Matrix.Translation(-V(((k0[0]+k1[0])/2,(k0[1]+k1[1])/2,k1[2]))))
g=K.vertex_groups.new(name=[b.name for b in A.data.bones if b.name.startswith("Head")][0]); g.add(list(range(len(K.data.vertices))),1,"REPLACE"); K.parent=A; K.matrix_parent_inverse=A.matrix_world.inverted(); mo=K.modifiers.new("a","ARMATURE"); mo.object=A
print("INFO helm_dia baru",box(K),"grup",g.name,[x.name for x in G.vertex_groups if x.name.startswith("Head")])
for i in bpy.data.images: print("INFO img",i.name,tuple(i.size))
bpy.ops.export_scene.gltf(filepath="/home/user/agnes/semi/pub/ksatria.glb",export_format="GLB",export_animations=False,export_yup=True,export_image_format="JPEG")
# close look
S.render.engine="CYCLES"; S.cycles.samples=16; S.render.resolution_x=620; S.render.resolution_y=760; w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.6,.65,.7,1); l=bpy.data.objects.new("s",bpy.data.lights.new("s","SUN")); l.data.energy=3; l.rotation_euler=(.8,.3,.6); S.collection.objects.link(l)
cm=bpy.data.objects.new("c",bpy.data.cameras.new("c")); S.collection.objects.link(cm); S.camera=cm
H.hide_render=True; H.location.x=0
for n,az in(("a",.5),("b",3.6)):
    if n=="b": H.hide_render=False; K.hide_render=True
    az=.5 if n=="a" else -.5
    d=V((__import__("math").sin(az),-__import__("math").cos(az),.1)).normalized()
    if h0[1]+h1[1] is None: pass
    c=V((0,0,2.75)); cm.location=c+d*2.9; cm.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); S.render.filepath=f"/home/user/bahan/k_{n}.png"; bpy.ops.render.render(write_still=True)
