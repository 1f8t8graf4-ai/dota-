const fs=require('fs'),vm=require('vm'),{createCanvas}=require('@napi-rs/canvas');
global.document={createElement:()=>createCanvas(8,8)};global.THREE=require('../dist/assets/three.min.js');
for(let file of ['data/flight','model/parts','model/finish','model/aircraft','model/stores','model/cpu'])vm.runInThisContext(fs.readFileSync('dist/'+file+'.js','utf8'),{filename:file})
const f=aircraft();
loadStores(f,sets[0][1]);
const W=2000,H=1040,s=+process.argv[2]||18,a=+process.argv[3]||-.76,b=+process.argv[4]||.307;
let cam=new T.OrthographicCamera(-s/2,s/2,H/W*s/2,-H/W*s/2,.01,100);
cam.position.set(33*Math.sin(a)*Math.cos(b),33*Math.sin(b),33*Math.cos(a)*Math.cos(b));cam.lookAt(0,0,0);
const canvas=createCanvas(W,H);renderCPU(canvas.getContext('2d'),f.root,cam,0);
fs.writeFileSync('dist/assets/su25.webp',canvas.toBuffer('image/webp',94));
