// Rasterize the same indexed meshes when there is no hardware WebGL.
// The depth buffer keeps the exterior, cutaway and transparent layers separate.
const pixels=new WeakMap;
function renderCPU(ctx,root,cam,mode,highlight=null,filter='',cut=1,moving=false,showBase=true){
 let W=ctx.canvas.width,H=ctx.canvas.height,size=W*H;
 root.updateMatrixWorld();cam.updateMatrixWorld();
 const vp=new T.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
 const view=cam.getWorldDirection(new T.Vector3()).negate(), L=V(-.49,.825,.31).normalize(),half=L.clone().add(view).normalize();
 function screen(x,y,z){let a=V(x,y,z).applyMatrix4(vp);return [(a.x+1)*W/2,(1-a.y)*H/2]}
 let [cx,cy]=screen(0,-1.964,0),px=W/(cam.right-cam.left),sine=view.y;
 ctx.clearRect(0,0,W,H);
 if(showBase&&sine>.04){
  ctx.save();ctx.translate(cx,cy);ctx.scale(px,px*sine);
  const disk=(r,c,dy=0,line=0)=>{
    ctx.beginPath();ctx.arc(0,dy,r,0,Math.PI*2);
    if(line){ctx.lineWidth=line;ctx.strokeStyle=c;ctx.stroke()}
    else {ctx.fillStyle=c;ctx.fill()}
  }
  ctx.globalAlpha=Math.min(1,(sine-.04)*9);
  let fill=ctx.createLinearGradient(-7,1,7,1);
  ['#c5c6c3','#f9f9f7','#d6d7d4','#a3a6a6'].forEach((c,j)=>fill.addColorStop(j/3,c));
  ctx.shadowColor='#25211b40';ctx.shadowBlur=22;ctx.shadowOffsetY=12;
  disk(7.86,'#aaaead',.168/sine);ctx.shadowColor='transparent';
  disk(7.92,fill,.13/sine);disk(7.919,'#fafaf9',.045/sine);
  let top=ctx.createLinearGradient(0,-8,0,8);
  top.addColorStop(0,'#e1e3df');top.addColorStop(1,'#fafbf9');
  disk(7.91,top);disk(7.306,'#bfc4c1',0,.013);
  ctx.save();ctx.rotate(Math.atan2(view.x,view.z));
  for(let i=0;i<180;i++){
    ctx.fillStyle=i%45===0?'#ec5a20':'#777e7c';ctx.fillRect(-.01,7.49,i%45===0?.092:.016,i%5?.092:.194);ctx.rotate(pi/90)
  }ctx.restore();
  let shadow=ctx.createRadialGradient(0,0,0,0,0,6.6);
  shadow.addColorStop(0,'#1717107a');shadow.addColorStop(.66,'#232a241a');shadow.addColorStop(1,'#232a2400');disk(6.6,shadow);
  ctx.rotate(Math.atan2(view.x,view.z));for(let [x,z,r] of [[-4.15,0,.32],[.2,1.21,.41],[.2,-1.21,.41]]){ctx.save();ctx.translate(x,z);ctx.scale(1.7,1);let a=ctx.createRadialGradient(0,0,0,0,0,r);a.addColorStop(0,'#000000d6');a.addColorStop(1,'#00000000');disk(r,a);ctx.restore()}
  ctx.restore()
 }
 let ids=mode===1?new Uint16Array(size):null,serial=0;
 let img=ctx.createImageData(W,H),rgba=img.data,zbuf=new Float32Array(size).fill(Infinity);
 const meshes=[];
 root.traverseVisible(o=>{if(o.isMesh&&!o.userData.skipCPU)meshes.push(o)});
 function info(o){while(o&&!o.userData.id)o=o.parent;return o}
 function glass(o){
   let p=info(o);
   return mode===3&&(p.userData.skin||(filter&&p.userData.system!==filter))||o.material.transparent
 }
 meshes.sort((a,b)=>Number(!!glass(a))-Number(!!glass(b)));
 const mvp=new T.Matrix4(),nm=new T.Matrix3(),pt=new T.Vector3(),normal=new T.Vector3();
 for(let o of meshes){
   serial++;let p=info(o),{skin,system}=p.userData,m=o.material,act=highlight===p, data=o.geometry.attributes,idx=o.geometry.index?.array;
   let pos=data.position.array,norm=data.normal.array,uv=data.uv?.array,n=data.position.count,texture=m.map?.image,tex;
   if(texture){if(!pixels.has(texture))pixels.set(texture,texture.getContext('2d').getImageData(0,0,texture.width,texture.height).data);tex=pixels.get(texture)}
   let col=act?0xff802f:mode===3?colors[system]:mode===1?0xe8f2f5:m.color.getHex(),
   r=col>>16,g=(col>>8)&255,b=col&255,alpha=act?1:mode===3&&glass(o)?.132:m.transparent?.71:1;
   let P=new Float32Array(n*6);
   mvp.multiplyMatrices(vp,o.matrixWorld);nm.getNormalMatrix(o.matrixWorld);
   for(let j=0;j<n;j++){
     let off=j*6;
     pt.fromArray(pos,j*3).applyMatrix4(mvp);
     P[off]=(pt.x+1)*W/2;P[off+1]=(1-pt.y)*H/2;P[off+2]=pt.z;
     normal.fromArray(norm,j*3).applyMatrix3(nm).normalize();
     let s=normal.dot(half);
     P[off+3]=mode===1?1:.535+.078*normal.y+.50*Math.max(0,normal.dot(L))+.18*Math.max(0,-normal.z);
     P[off+4]=mode===1?0:(m.transparent?111:tex?19:31)*Math.max(0,s)**20+21*(1-Math.abs(normal.dot(view)))**4;
     if(mode===2&&skin)P[off+5]=pt.fromArray(pos,j*3).applyMatrix4(o.matrixWorld).z
   }
   for(let j=0;j<(idx?.length||n);j+=3){
     let a=6*(idx?idx[j]:j),bb=6*(idx?idx[j+1]:j+1),c=6*(idx?idx[j+2]:j+2),X=P[a],Y=P[a+1],A=P[bb]-X,B=P[bb+1]-Y,C=P[c]-X,D=P[c+1]-Y,det=A*D-B*C;
     if(Math.abs(det)<.01)continue;
     let x0=Math.max(0,Math.floor(Math.min(X,P[bb],P[c]))),x1=Math.min(W-1,Math.ceil(Math.max(X,P[bb],P[c]))),y0=Math.max(0,Math.floor(Math.min(Y,P[bb+1],P[c+1]))),y1=Math.min(H-1,Math.ceil(Math.max(Y,P[bb+1],P[c+1])));
     for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
       let i=y*W+x,u=((x-X)*D-(y-Y)*C)/det,v=(A*(y-Y)-B*(x-X))/det,w=1-u-v;
       if(u<0||v<0||w<0)continue;
       let d=P[a+2]*w+P[bb+2]*u+P[c+2]*v;
       if(d>=zbuf[i]||mode===2&&skin&&P[a+5]*w+P[bb+5]*u+P[c+5]*v>cut)continue;
       zbuf[i]=d;let off=i*4;
       let l=P[a+3]*w+P[bb+3]*u+P[c+3]*v,h=P[a+4]*w+P[bb+4]*u+P[c+4]*v;
       if(tex&&mode!==3&&mode!==1&&!act){
         let tx=Math.floor((uv[a/3]*w+uv[bb/3]*u+uv[c/3]*v)*(texture.width-1)),ty=Math.floor((1-uv[a/3+1]*w-uv[bb/3+1]*u-uv[c/3+1]*v)*(texture.height-1));
         let k=4*(ty*texture.width+tx);r=tex[k];g=tex[k+1];b=tex[k+2]
       }
       if(mode===1&&!act){ids[i]=serial;r=217;g=235;b=241}
       let base=(1-alpha)*rgba[off+3]/255,F=base+alpha;
       rgba[off]=(rgba[off]*base+(r*l+h)*alpha)/F;rgba[off+1]=(rgba[off+1]*base+(g*l+h)*alpha)/F;rgba[off+2]=(rgba[off+2]*base+(b*l+h)*alpha)/F;rgba[off+3]=F*255
     }
   }
 }
 if(mode===1){
  for(let i=W+1;i<size-W-1;i++){
   if(!ids[i])continue;
   if(ids[i]!=ids[i-1]||ids[i]!=ids[i-W]||!ids[i+1]||!ids[i+W]||Math.abs(zbuf[i]-zbuf[i-1])>.0035||Math.abs(zbuf[i]-zbuf[i-W])>.0035){
    rgba[4*i]=38;rgba[4*i+1]=81;rgba[4*i+2]=109;
   }
  }
 }
 let c=makeCanvas(W,H);c.getContext('2d').putImageData(img,0,0);ctx.drawImage(c,0,0);c.width=1
}
