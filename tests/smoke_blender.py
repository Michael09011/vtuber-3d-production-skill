"""Asset-free smoke verification of the existing production helpers."""
from pathlib import Path
import bpy as b
import tempfile, runpy, os
from math import *
root=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
ns={'s':s}
exec(compile((root/'scripts/surface.py').read_text(),'surface.py','exec'),ns)
m=ns['mat']('FixtureMaterial','151624','12131a',hair=True)
panel=ns['grid']('FixturePanel',m,3,4,lambda t,u:(t,u,0),False)
strand=ns['lock']('FixtureStrand',m,[(0,0,0),(.1,0,.35),(.4,0,.8)],.08)
assert len(panel.data.polygons)==12 and strand.data.uv_layers
# A separate armature and synthetic weights exercise the rig auditor.
b.ops.object.armature_add()
arm=b.context.object
bone=arm.data.bones[0].name
g=panel.vertex_groups.new(name=bone);g.add(list(range(len(panel.data.vertices))),1,'REPLACE')
panel.shape_key_add(name='Basis');k=panel.shape_key_add(name='FixtureExpression')
k.data[0].co.z+=.05
before=panel.data.shape_keys.key_blocks[1].data[0].co.copy()
warp=runpy.run_path(str(root/'scripts/warp.py'))['warp_all']
def translate(x,y,z): x+=.1
warp(panel,translate)
after=panel.data.shape_keys.key_blocks[1].data[0].co
assert abs(after.x-before.x-.1)<1e-5
a=runpy.run_path(str(root/'scripts/rig_audit.py'))['audit']()
assert a['meshes']['FixturePanel']['unweighted']==0 and a['meshes']['FixturePanel']['nonunit']==0
runpy.run_path(str(root/'tests/check.py'))
# A geometry-only smoke test is not a visual design review.
print('3D_PRODUCTION_SMOKE_PASS: grid, strand, UV, material, shape key warp and rig audit')
