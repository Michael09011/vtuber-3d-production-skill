import bmesh
for o in s.objects:
 if o.type!='MESH' or not o.name.startswith(('Iris','Pupil')):continue
 m=o.data;bm=bmesh.new();bm.from_mesh(m)
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
 bm.to_mesh(m);bm.free();m.update()
