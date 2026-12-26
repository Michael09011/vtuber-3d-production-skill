# Find the smallest smooth offset removing intersections, anchored at root.
def clear_strand(obj,face,surface,center,rows,cols):
 if not face.overlap(surface(obj)):return 0
 from mathutils import Vector

 coords=[v.co.copy() for v in obj.data.vertices]
 side=1 if center.x>0 else -1
 directions=[Vector((side*x,y,z)).normalized() for x,y,z in [(1,0,0),(.45,-1,0),(1,-.65,0),(.8,.6,0),(0,-1,0),(.2,1,0),(1,-.4,.6),(1,0,-.4)]]
 weights=[min(1,(i//cols)/(rows*.65))**1.7 for i in range(len(coords))]
 for mm in range(2,27,2):
  for d in directions:
   arr=[co+d*(mm*.001*k) for co,k in zip(coords,weights)]
   tree=type(face).FromPolygons(arr,[p.vertices[:] for p in obj.data.polygons])
   if not face.overlap(tree):
    for v,co in zip(obj.data.vertices,arr):v.co=co
    obj.data.update()
    return mm
 return None
