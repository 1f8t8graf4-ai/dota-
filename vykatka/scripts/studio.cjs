// Use the very same geometry and paint in the studio stills and the interactive models.
const fs=require('fs'),vm=require('vm'),gzip=require('zlib').gzipSync,{createCanvas}=require('@napi-rs/canvas');
global.document={createElement:()=>createCanvas(8,8)};global.THREE=require('../dist/assets/three.min.js');
for(const file of ['data/flight','model/parts','model/finish','model/aircraft','model/stores','model/cpu','model/studio','model/jet','model/armor','model/helicopter']){
 let p='dist/'+file+'.js'; if(fs.existsSync(p))vm.runInThisContext(fs.readFileSync(p,'utf8'),{filename:file})
}
const [id,path,pose]=process.argv.slice(2);
let f=id==='mig'?interceptor():id==='su'?aircraft():id==='engine'?turbine(factory(),true):id==='ka'?rotorcraft():armor(id);
if(id==='su')loadStores(f,sets[0][1]);
if(pose==='flight')for(let p of f.parts)if(p.userData.system==='gear')p.visible=false;
if(pose==='apart')for(let p of f.parts)p.position.addScaledVector(p.userData.delta,.73);
if(pose==='open')for(let p of f.parts)if(p.name==='cover')p.visible=false;
f.root.updateMatrixWorld();
const pack={},num=x=>Math.round(x*1e5)/1e5;
f.root.traverseVisible(o=>{
 if(!o.isMesh)return;
 const m=o.material,g=o.geometry,geo=g.clone().applyMatrix4(o.matrixWorld);
 const bin=pack[m.uuid]??={c:m.color.getHexString(),map:m.map?.image.toBuffer('image/png').toString('base64'),spec:m.shininess,v:[],n:[],uv:[],i:[]};
 let offset=bin.v.length;
 const {position:p,normal:n,uv}=geo.attributes;
 for(let i=0;i<p.count;i++){
   bin.v.push([num(p.getX(i)),num(-p.getZ(i)),num(p.getY(i))]);
   bin.n.push([num(n.getX(i)),num(-n.getZ(i)),num(n.getY(i))]);
   bin.uv.push(uv?[num(uv.getX(i)),num(uv.getY(i))]:[0,0])
 }
 for(let i=0;i<(geo.index?.count||p.count);i+=3)bin.i.push([0,1,2].map(j=>(geo.index?geo.index.getX(i+j):i+j)+offset))
});
fs.writeFileSync(path,gzip(JSON.stringify(Object.values(pack))));
