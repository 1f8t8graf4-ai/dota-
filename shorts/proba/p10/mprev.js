/* Просмотр присланных 3D-моделей (01.12): style=room|city|club. Модели — в P10A (/a/…), в git не кладём.
   node render.mjs mprev room <папка> shots 0,1,2,3  — 4 ракурса вокруг модели */
(function(){'use strict';
const T3=THREE,WW=1080,HH=1920;let R,GL,SC,CAM,OBJ,BOX;
const SRC={room:['gltf','/a/room/scene.gltf'],club:['gltf','/a/club/source/Nightclub1.glb'],city:['obj','/a/city/src/','model']};
CLIP.init=async()=>{
  GL=document.createElement('canvas');GL.width=WW;GL.height=HH;
  R=new T3.WebGLRenderer({canvas:GL,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(WW,HH,false);
  R.outputEncoding=T3.sRGBEncoding;R.toneMapping=T3.ACESFilmicToneMapping;R.physicallyCorrectLights=true;
  SC=new T3.Scene();SC.background=new T3.Color('#20222a');
  SC.add(new T3.HemisphereLight(0xffffff,0x444455,1.6));const d=new T3.DirectionalLight(0xffffff,2.2);d.position.set(3,6,4);SC.add(d);
  CAM=new T3.PerspectiveCamera(50,WW/HH,.01,5000);
  const ST=Q.get('style')||'room',IN=ST.endsWith('in'),s=SRC[ST.replace(/in$/,'')]||SRC.room;window.__IN=IN;
  if(s[0]==='gltf'){const g=await new Promise((ok,no)=>new T3.GLTFLoader().load(s[1],ok,undefined,no));OBJ=g.scene;}
  else{const mt=await new Promise((ok,no)=>{const l=new T3.MTLLoader();l.setPath(s[1]);l.load(s[2]+'.mtl',ok,undefined,no);});mt.preload();
    OBJ=await new Promise((ok,no)=>{const l=new T3.OBJLoader();l.setMaterials(mt);l.setPath(s[1]);l.load(s[2]+'.obj',ok,undefined,no);});}
  SC.add(OBJ);BOX=new T3.Box3().setFromObject(OBJ);
  const sz=BOX.getSize(new T3.Vector3());console.log('size',sz.x.toFixed(2),sz.y.toFixed(2),sz.z.toFixed(2));};
CLIP.draw=(c,t,i)=>{if(window.__IN){const ctr=BOX.getCenter(new T3.Vector3()),sz=BOX.getSize(new T3.Vector3()),k2=Math.round(t*30)%4,a=k2*Math.PI/2+.4,y=BOX.min.y+Math.min(1.5,sz.y*.45);CAM.fov=40;CAM.updateProjectionMatrix();CAM.position.set(ctr.x-Math.cos(a)*sz.x*.32,y,ctr.z-Math.sin(a)*sz.z*.32);CAM.lookAt(ctr.x+Math.cos(a)*sz.x,y-.1,ctr.z+Math.sin(a)*sz.z);R.render(SC,CAM);c.drawImage(GL,0,0);return;}const k=Math.round(t*30)%4,ctr=BOX.getCenter(new T3.Vector3()),sz=BOX.getSize(new T3.Vector3()),r=Math.max(sz.x,sz.z)*.9;
  const a=k*Math.PI/2+.6,h=k<2?sz.y*.6:sz.y*.15;
  if(k===3){CAM.position.set(ctr.x,ctr.y-sz.y*.3,ctr.z);CAM.lookAt(ctr.x+1,ctr.y-sz.y*.3,ctr.z+.3);}
  else{CAM.position.set(ctr.x+Math.cos(a)*r,ctr.y+h,ctr.z+Math.sin(a)*r);CAM.lookAt(ctr);}
  R.render(SC,CAM);c.drawImage(GL,0,0);};
})();
