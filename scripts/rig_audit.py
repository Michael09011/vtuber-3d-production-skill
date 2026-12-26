"""Run with the Blender VRM addon enabled in a trusted, isolated scene."""
import bpy as b,json,hashlib,collections,math
def digest(seq):return hashlib.sha256(repr(seq).encode()).hexdigest()
def audit():
 s=b.context.scene
 a=next(x for x in s.objects if x.type=='ARMATURE')
 out={'bones':len(a.data.bones),'bone_names':digest(sorted(a.data.bones.keys())),'meshes':{},'hair_bones':collections.Counter()}
 for o in s.objects:
  if o.type!='MESH':continue
  m=o.data
  names={g.index:g.name for g in o.vertex_groups}
  weights=[sorted((names[g.group],round(g.weight,6)) for g in v.groups if g.weight>0) for v in m.vertices]
  if o.name not in ('Body','Face'):
   out['hair_bones'].update(set(k for row in weights for k,w in row))
  r={'vertices':len(m.vertices),'triangles':sum(len(p.vertices)-2 for p in m.polygons),'topology':digest([tuple(p.vertices) for p in m.polygons]),'uv':[digest([tuple(u.uv) for u in layer.data]) for layer in m.uv_layers],'weights':digest(weights),'unweighted':sum(not row for row in weights),'nonunit':sum(abs(sum(w for k,w in row)-1)>.001 for row in weights),'missing_bones':sorted({k for row in weights for k,w in row if k not in a.data.bones}),'keys':list(m.shape_keys.key_blocks.keys()) if m.shape_keys else []}
  out['meshes'][o.name]=r
 return out
