def warp_all(obj,field):
 import numpy as np
 mesh=obj.data;keys=mesh.shape_keys.key_blocks if mesh.shape_keys else []
 for layer in [mesh.vertices]+[key.data for key in keys]:
  xyz=np.empty(len(layer)*3,dtype='f')
  layer.foreach_get('co',xyz)
  field(*xyz.reshape((-1,3)).T)
  assert np.isfinite(xyz).all()
  layer.foreach_set('co',xyz)
 mesh.update()
def weighted_strand(o,arm,root,head,delay=.35):
 chain=[head,root]+[i.name for i in arm.data.bones[root].children_recursive]
 groups=[o.vertex_groups.new(name=k) for k in chain]
 for i in range(33):
  q=max(0,(i/32-delay)/(1-delay))*(len(chain)-1)
  a=min(int(q),len(chain)-2)
  for k,w in [(a,1-q+a),(a+1,q-a)]:
   if w>0:groups[k].add(list(range(14*i,14*(i+1))),w,'REPLACE')
 o.parent=arm;o.modifiers.new('Skin','ARMATURE').object=arm
