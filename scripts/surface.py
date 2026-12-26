import bpy as b,os,json
from math import *
from mathutils import Vector as V
def rgb(h):return tuple(((c/255+.055)/1.055)**2.4 for c in bytes.fromhex(h))+(1,)
def mat(name,col,shade=None,hair=False):
 m=b.data.materials.new(name);m.diffuse_color=rgb(col);m.use_nodes=True
 t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
 e=N('ShaderNodeEmission');o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);e.location=(300,0);o.location=(520,0);e.inputs[0].default_value=rgb(col)
 if shade:
  g=N('ShaderNodeNewGeometry');g.location=(-900,0)
  def dot(a,d,y):
   n=N('ShaderNodeVectorMath');n.operation='DOT_PRODUCT';n.location=(-650,y);L(a,n.inputs[0])
   if isinstance(d,tuple):n.inputs[1].default_value=d
   else:L(d,n.inputs[1])
   return n.outputs[1]
  def ramp(src,pts,y):
   r=N('ShaderNodeValToRGB');r.location=(-400,y);L(src,r.inputs[0]);u=r.color_ramp.elements;u.remove(u[1])
   for i,(p,c) in enumerate(pts):
    a=u.new(p) if i else u[0];a.position=p;a.color=rgb(c)
   return r.outputs[0]
  n=g.outputs['Normal'];a=ramp(dot(n,(-.32,-.83,.46),0),[(0,shade),(.32,col),(.65,col),(.84,'494560'),(.87,'54506a'),(.92,'49455f'),(.99,'383650')] if hair else [(0,shade),(.19,col),(.85,col)],0)
  if hair:
   h=ramp(dot(n,g.outputs['Incoming'],-290),[(0,'766eb5'),(.26,'252858'),(.47,'05050a')],-290)
   k=N('ShaderNodeMixRGB');k.blend_type='ADD';k.inputs[0].default_value=.64;L(a,k.inputs[1]);L(h,k.inputs[2]);a=k.outputs[0]
   # Strand direction is perpendicular to UV U
   tang=N('ShaderNodeTangent');tang.direction_type='UV_MAP';tang.location=(-1340,480)
   v=N('ShaderNodeVectorMath');v.operation='CROSS_PRODUCT';v.location=(-1080,460);L(n,v.inputs[0]);L(tang.outputs[0],v.inputs[1])
   half=N('ShaderNodeVectorMath');half.operation='ADD';half.location=(-950,690);L(g.outputs['Incoming'],half.inputs[0]);half.inputs[1].default_value=(-.27,-.82,.52)
   q=N('ShaderNodeMath');q.operation='ABSOLUTE';q.location=(-485,600);L(dot(v.outputs[0],half.outputs[0],440),q.inputs[0])
   sheen=ramp(q.outputs[0],[(0,'635479'),(.105,'504569'),(.129,'302953'),(.31,'010101')],410)
   f=N('ShaderNodeMixRGB');f.blend_type='ADD';f.inputs[0].default_value=.47;f.location=(46,390);L(a,f.inputs[1]);L(sheen,f.inputs[2]);a=f.outputs[0]
  L(a,e.inputs[0])
 return m
def mesh(name,v,f,m):
 a=b.data.meshes.new(name);a.from_pydata(v,[],f);a.update();o=b.data.objects.new(name,a);s.collection.objects.link(o);a.materials.append(m)
 a.polygons.foreach_set('use_smooth',[True]*len(f));return o
def grid(name,m,r,c,fn,close=True):
 v=[fn(i/r,j/c) for i in range(r+1) for j in range(c+int(not close))]
 w=c+int(not close);f=[]
 for i in range(r):
  for j in range(c):
   a=i*w+j;d=i*w+(j+1)%w;f.append((a,d,d+w,a+w))
 o=mesh(name,v,f,m);uv=o.data.uv_layers.new()
 for k,p in enumerate(o.data.polygons):
  i,j=divmod(k,c)
  for l,(x,y) in zip(p.loop_indices,[(0,0),(1,0),(1,1),(0,1)]):uv.data[l].uv=((j+x)/c,(i+y)/r)
 return o
def ball(name,m,p,sz):
 return grid(name,m,18,32,lambda t,u:(p[0]+sz[0]*cos(tau*u)*sin(pi*t),p[1]+sz[1]*sin(tau*u)*sin(pi*t),p[2]-sz[2]*cos(pi*t)))
def spline(P,t):
 a=min(len(P)-2,int(t*(len(P)-1)));q=t*(len(P)-1)-a
 A,B,C,D=[V(P[max(0,min(i,len(P)-1))]) for i in range(a-1,a+3)]
 return B+.5*q*(C-A+q*(2*A-5*B+4*C-D+q*(3*(B-C)+D-A)))
def lock(name,m,P,w,axis=(0,-1,0),depth=.36):
 r=32 if w>.05 else 18
 def ring(i):
  t=i/r;p=spline(P,t);d=(spline(P,t+.0001)-spline(P,t-.0001)).normalized();x=d.cross(V(axis)).normalized();y=d.cross(x)
  a=w*(.001+sin(pi*t**(.665 if w>.05 else .89))**(1.22 if w>.05 else .89))
  return p,x*a,y*a*depth
 R=list(map(ring,range(r+1)))
 def pt(t,u):
  p,x,y=R[round(t*r)];return p+x*cos(tau*u)+y*sin(tau*u)
 return grid(name,m,r,14 if w>.05 else 8,pt)
