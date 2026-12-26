b.ops.object.camera_add();c=s.camera=b.context.object;c.data.type='ORTHO'
def shot(name,a=0,size=480,scale=4,z=0,top=False):
 c.data.ortho_scale=scale;c.location=(0,0,9) if top else (9*sin(radians(a)),-9*cos(radians(a)),z);c.rotation_euler=(0,0,0) if top else (pi/2,0,radians(a))
 s.render.resolution_x=s.render.resolution_y=size;s.render.filepath=os.path.abspath(name+'.png')
 b.ops.render.render(write_still=True)
mode=os.getenv('MODE','test')
output=os.path.abspath(os.environ['OUTPUT_DIR'])
os.makedirs(output,exist_ok=True)
if os.listdir(output):raise RuntimeError('OUTPUT_DIR must be a new or empty directory')
def dest(name):return os.path.join(output,name)
if mode=='movie':
 s.cycles.samples=2
 for i in range(72):shot(dest('frame-%03d'%i),i*5,480)
elif mode=='test':
 for a in [0,45,90,180]:shot(dest('preview-'+str(a)),a,400)
else:
 for a in [0,45,-45,90,-90,180]:
  shot(dest('view'+str(a)),a,1024)
  if not a:b.ops.wm.save_as_mainfile(filepath=dest('avatar-study.blend'))
 shot(dest('top'),top=True,size=1024);shot(dest('portrait'),size=1200,scale=2.54,z=-.083);shot(dest('fringe'),size=1200,scale=2.62,z=.71)
