const T=THREE, V=(...a)=>new T.Vector3(...a), pi=Math.PI;
function factory(){
 const mats={},root=new T.Group,parts=[],actuators=[],rotors=[];
 function metal(c,gloss=28){
   if(typeof c==='object')return c;
   return mats[c]??=new T.MeshPhongMaterial({color:c,side:T.DoubleSide,shininess:gloss,specular:gloss>40?0x858585:0x252525})
 }
 function group(parent,xyz=[0,0,0]){let g=new T.Group; g.position.set(...xyz);parent.add(g);return g}
 function part(id,system,delta=[0,0,0],skin=false,parent=root,offset=[0,0,0]){
   let g=group(parent,offset);g.name=id;g.userData={id,system,delta:V(...delta),skin,base:g.position.clone()};parts.push(g);return g
 }
 function add(parent,geo,m,pos=[0,0,0],rot=[0,0,0]){
   let o=new T.Mesh(geo,metal(m));o.position.set(...pos);o.rotation.set(...rot);o.castShadow=o.receiveShadow=true;parent.add(o);return o
 }
 function box(p,m,dim,pos,rot){return add(p,new T.BoxGeometry(...dim),m,pos,rot)}
 function ball(p,m,dim,pos,rot){let o=add(p,new T.SphereGeometry(1,24,14),m,pos,rot);o.scale.set(...dim);return o}
 function rod(p,m,a,b,r,r2=r,n=16,open=false){
   let u=V(...a),v=V(...b),dir=v.clone().sub(u);
   let o=add(p,new T.CylinderGeometry(r2,r,dir.length(),n,1,open),m,u.lerp(v,.5).toArray());
   o.quaternion.setFromUnitVectors(V(0,1,0),dir.normalize());return o
 }
 function tube(p,m,pts,r){return add(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>V(...a))),Math.max(8,pts.length*2),r,6,false),m)}
 function sheet(p,m,f,nu,nv,flip=false){
   let geo=new T.BufferGeometry,vert=[],uv=[],idx=[];
   for(let j=0;j<=nu;j++)for(let k=0;k<=nv;k++){
     let u=j/nu,v=k/nv;vert.push(...f(u,v));uv.push(u,v);
     if(j<nu&&k<nv){let a=j*(nv+1)+k,b=a+nv+1;idx.push(...(flip?[a,a+1,b,b,a+1,b+1]:[a,b,a+1,b,b+1,a+1]))}
   }
   geo.setAttribute('position',new T.Float32BufferAttribute(vert,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
   return add(p,geo,m)
 }
 // Horizontal cross sections [x, half breadth, vertical radius, height, lateral offset]
 function loft(p,m,rows,exp=.88,n=36){
   let v0=rows[0][0],len=rows.at(-1)[0]-v0;
   let smooth=t=>Math.sign(t)*Math.abs(t)**exp;
   let o=sheet(p,m,(u,v)=>{
     let [x,w,h,y=0,z=0]=rows[Math.round(u*(rows.length-1))],a=(v-.25)*2*pi;
     return [x,y+h*smooth(Math.sin(a)),z+w*smooth(Math.cos(a))]
   },rows.length-1,n,false);
   const uv=o.geometry.attributes.uv;
   rows.forEach(([x],j)=>{for(let k=0;k<=n;k++)uv.setX(j*(n+1)+k,(x-v0)/len)});
   return o
 }
 function foil(p,m,s,rows,fin=false){
   // [span, leading edge, trailing edge, camber centre, thickness]
   return sheet(p,m,(u,v)=>{
     let [z,a,b,y,h]=rows[Math.round(u*(rows.length-1))],t=(v-.5)*pi*2,
     q=(1-Math.cos(t))*.5,x=a+(b-a)*q,dy=h*Math.sin(t)*(1-.68*q);
     return fin?[x,z,y+dy]:[x,y+dy,z*s]
   },rows.length-1,36,fin?s>0:s<0)
 }
 function star(p,pos,r,rot){
   for(let [t,col] of [[1.12,0xb22316],[1.065,0xfff3d9],[.97,0xcd231f]]){
    let sh=new T.Shape;
    for(let k=0;k<=10;k++){let a=k*pi/5,rad=r*t*(k%2?.405:1);sh[k?'lineTo':'moveTo'](Math.sin(a)*rad,Math.cos(a)*rad)}
    let o=add(p,new T.ShapeGeometry(sh),col,pos,rot);o.translateZ(.012*(2-t)*10-.077)
   }
 }
 function hinge(p,name,xyz,axis,max){
   let g=group(p,xyz);actuators.push({name,g,axis,max});return g
 }
 return {root,part,parts,group,add,metal,ball,box,rod,tube,sheet,loft,foil,star,hinge,actuators,rotors}
}
