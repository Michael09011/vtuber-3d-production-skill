// Embedded in runtime_review.py after loading a VRM 1 and sampling facial poses.
const joints=[...v.springBoneManager.joints].filter(j=>j.bone.name.includes('Hair'));
const probe=new T.Vector3(),stats={joints:joints.length,steps:90,dt:1/60,maxAngle:0,checks:0,residual:0,depth:0,tailRms:0};
const origin=joints.map(j=>j.bone.quaternion.clone());
for(let frame=0;frame<stats.steps;frame++){
 head.rotation.y=frame<60?.64*Math.sin(frame*Math.PI/10):0;
 v.update(stats.dt);
 joints.forEach((j,i)=>{
  const a=j.bone.quaternion.angleTo(origin[i]);
  stats.maxAngle=Math.max(stats.maxAngle,a);stats.tailRms+=a*a;
  const tail=j._currentTail.clone().applyMatrix4(j._getMatrixCenterToWorld());
  for(const group of j.colliderGroups)for(const collider of group.colliders){
   const dist=collider.shape.calculateCollision(collider.colliderMatrix,tail,j.settings.hitRadius,probe);
   stats.checks++;
   if(dist<-.0001){stats.residual++;stats.depth=Math.max(stats.depth,-dist)}
  }
 });
}
stats.tailRms=Math.sqrt(stats.tailRms/(stats.steps*stats.joints))
