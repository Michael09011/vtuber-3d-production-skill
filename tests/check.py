import bpy,math,collections
objects=[o for o in bpy.context.scene.objects if o.type=='MESH']
assert objects
issues=collections.Counter()
for o in objects:
 m=o.data
 assert m.materials and m.uv_layers and m.polygons
 assert all(math.isfinite(x) for v in m.vertices for x in v.co)
 issues[o.name.split('.')[0]]+=sum(p.area<1e-10 for p in m.polygons)
print('Small faces',dict(+issues))
print('Armatures',len(bpy.data.armatures),'shape key sets',len(bpy.data.shape_keys))
