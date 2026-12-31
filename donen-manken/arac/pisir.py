import bpy,sys,os
f=os.path.abspath(sys.argv[-1]);bpy.ops.wm.open_mainfile(filepath=f);dg=bpy.context.evaluated_depsgraph_get()
for n in ('sac','shoe','head','body','pants','hoodie'):
    o=bpy.data.objects.get(n)
    if not o or (o.type=='MESH' and not o.modifiers): continue
    m=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);m.name=n+'_p'
    if o.type=='CURVE':
        q=bpy.data.objects.new(n+'_m',m);bpy.context.scene.collection.objects.link(q);q.parent=o.parent;bpy.data.objects.remove(o)
        if not m.materials: m.materials.append(bpy.data.materials['sac'])
        m.shade_smooth()
    else: o.modifiers.clear();o.data=m
    print(n,len(m.vertices),len(m.uv_layers),len(m.materials))
bpy.ops.wm.save_as_mainfile(filepath=f.replace('.blend','_p.blend'))
