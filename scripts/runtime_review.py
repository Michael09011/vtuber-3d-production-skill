from pathlib import Path
import sys,os,json
from playwright.sync_api import sync_playwright
root=Path(os.environ['MODULES']).resolve()
outdir=Path(os.environ['OUTPUT_DIR']).resolve()
outdir.mkdir(parents=True,exist_ok=True)
if any(outdir.iterdir()):raise RuntimeError('OUTPUT_DIR must be empty')
config={'headY':float(os.getenv('HEAD_Y','1.6')),'halfExtent':float(os.getenv('HEAD_HALF_EXTENT','.185')),'joint':os.getenv('HAIR_JOINT','')}

assets={'/model':Path(sys.argv[1]),'/vrm.js':root/'@pixiv/three-vrm/lib/three-vrm.module.js','/load.js':root/'three/examples/jsm/loaders/GLTFLoader.js','/utils/BufferGeometryUtils.js':root/'three/examples/jsm/utils/BufferGeometryUtils.js'}
for n in ['three.core.js','three.module.js']:assets['/'+n]=root/'three/build'/n
html="""<script type=importmap>{"imports":{"three":"/three.module.js"}}</script>"""
js="""async (config) => {
const T=await import('three'), {GLTFLoader}=await import('/load.js'),{VRMLoaderPlugin}=await import('/vrm.js');
const loader=new GLTFLoader();loader.register(p=>new VRMLoaderPlugin(p));
const {userData:{vrm:v}}=await loader.loadAsync('/model');
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(640,640);
let errors=[];r.debug.onShaderError=()=>errors.push('Shader compilation error');
const s=new T.Scene(),c=new T.OrthographicCamera(-config.halfExtent,config.halfExtent,config.halfExtent,-config.halfExtent,.01,10);c.position.set(0,config.headY,2);s.background=new T.Color(.75,.8,.92);
s.add(v.scene,new T.HemisphereLight(0xffffff,0xeeeeff,.53),new T.DirectionalLight(0xffffff,2.36));
s.children.at(-1).position.set(-.34,.44,.83);
window.pose=(key,a=0)=>{
 v.expressionManager.resetValues();
 v.humanoid.getNormalizedBoneNode('head').rotation.set(0,0,0);if(v.lookAt)v.lookAt.reset();
 if(key&&!['turn','gaze'].includes(key))v.expressionManager.setValue(key,1);
 if(key==='gaze'&&v.lookAt){v.lookAt.yaw=35;v.lookAt.pitch=12}if(key==='turn')v.humanoid.getNormalizedBoneNode('head').rotation.y=.36;v.update(.016);c.position.set(2*Math.sin(a),config.headY,2*Math.cos(a));c.lookAt(0,config.headY,0);r.render(s,c);
 return r.domElement.toDataURL().split(',')[1]};
const deformation={},morph={},mats=new Set(),meshes=[];
v.scene.traverse(o=>{if(o.isMesh){meshes.push(o);for(const m of [o.material].flat())mats.add(m)}});
const captured=meshes.filter(o=>o.morphTargetInfluences?.length);
function sample(){
 return captured.flatMap(o=>{let arr=[];o.skeleton?.update();
 for(let i=0;i<o.geometry.attributes.position.count;i+=9)arr.push(o.getVertexPosition(i,new T.Vector3()).applyMatrix4(o.matrixWorld));return arr})}
v.update(.016);v.scene.updateMatrixWorld(true);const rest=sample();
function difference(){v.scene.updateMatrixWorld(true);return rest.length?Math.max(...sample().map((p,i)=>p.distanceTo(rest[i]))):null}
for(const key of ['blink','blinkLeft','blinkRight','aa','ih','ou','ee','oh','happy','angry','sad','surprised','relaxed']){
 v.expressionManager.setValue(key,1);v.update(.016);
 deformation[key]=difference();morph[key]=meshes.reduce((a,o)=>a+(o.morphTargetInfluences||[]).filter(t=>t>0).length,0);
 v.expressionManager.resetValues();v.update(.016)
}
const head=v.humanoid.getNormalizedBoneNode('head'), eye=v.humanoid.getRawBoneNode('leftEye');
const gaze0=eye?.quaternion.clone();
if(v.lookAt){v.lookAt.yaw=25;v.lookAt.pitch=8;v.update(1/60)}
const gaze=gaze0?gaze0.angleTo(eye.quaternion):null;if(v.lookAt)v.lookAt.reset();
const joint=config.joint?v.scene.getObjectByName(config.joint):[...(v.springBoneManager?.joints??[])][0]?.bone,start=joint?.quaternion.clone();
const trace=[];let headShift=0;
for(let i=0;i<26;i++){head.rotation.y=.32*Math.sin(i*.25);v.update(1/60);if(joint)trace.push(joint.quaternion.angleTo(start));if(i===6)headShift=difference()}
head.rotation.y=0;for(let i=0;i<32;i++)v.update(1/60);r.render(s,c);
return {deformation,headShift,gaze,trace,sampledJoint:joint?.name??null,version:v.meta.metaVersion,materials:mats.size,mtoon:[...mats].filter(m=>m.isMToonMaterial).length,morph,head:v.humanoid.getRawBoneNode('head').quaternion.toArray(),errors,gl:r.getContext().getError()}
}"""
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_BIN','/usr/bin/chromium'),args=['--enable-unsafe-swiftshader','--disable-background-networking'])
 t=b.new_page()
 def serve(r):
  url=r.request.url.removeprefix('http://render.local')
  if url=='/':r.fulfill(body=html,content_type='text/html')
  elif url in assets:r.fulfill(path=assets[url],content_type='application/javascript' if url.endswith('.js') else 'application/octet-stream')
  else:r.abort()
 t.route('**/*',serve);t.goto('http://render.local/');print(json.dumps(t.evaluate(js,config),indent=2));import base64
 for k,a in [('front',0),('quarter',.785398),('side',1.570796),('back',3.14159)]+[(k,0) for k in ['blink','blinkLeft','blinkRight','aa','ih','ou','ee','oh','happy','sad','angry','surprised','relaxed','turn','gaze']]:
  out=t.evaluate('([key,a])=>pose(key,a)',[k if k not in ['front','quarter','side','back'] else '',a])
  (outdir/('rt-'+k+'.png')).write_bytes(base64.b64decode(out))
 b.close()
