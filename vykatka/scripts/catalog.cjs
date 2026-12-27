const fs=require('fs'),vm=require('vm'),{createCanvas}=require('@napi-rs/canvas');
global.document={createElement:()=>createCanvas(8,8)};global.THREE=require('../dist/assets/three.min.js');
for(let file of ['data/flight','model/parts','model/finish','model/stores','model/cpu'])vm.runInThisContext(fs.readFileSync('dist/'+file+'.js','utf8'),{filename:file})
const dst=createCanvas(576,23*156),dc=dst.getContext('2d');
for(let i=0;i<23;i++){
 let temp=factory();temp.mounts=[temp.part('pylon','weapons')];temp.mounts[0].userData.slot=0;
 loadStores(temp,[i]);let o=temp.mounts[0].children[0];o.updateMatrixWorld();let bounds=new T.Box3().setFromObject(o),aim=bounds.getCenter(V());
 let s=bounds.getSize(V()).x*1.03,sy=s*156/576;
 const cam=new T.OrthographicCamera(-s/2,s/2,sy/2,-sy/2,.01,100);
 cam.position.set(-11,6,36).add(aim);cam.lookAt(aim);
 const canvas=createCanvas(1152,312);renderCPU(canvas.getContext('2d'),o,cam,0,null,'',0,false,false);
 dc.drawImage(canvas,0,156*i,576,156)
}
fs.writeFileSync('dist/assets/catalog.webp',dst.toBuffer('image/webp',94));
