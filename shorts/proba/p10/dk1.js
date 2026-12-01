/* «Духless» в 3D под Династию (01.12, ночь). Андрей: «Александр рисуется кодом 100%, что дать, чтобы ты сделал нормально».
   Не рисунок по точкам, а сцена three.js: объёмные люди с анимациями (Quaternius «Ultimate Animated Character Pack», CC0 — m3d/License.txt),
   один свет на кадр, тени, дымка, размытие ближнего и дальнего плана (BokehPass), свечение ламп, пыль и искры.
   Сверху — HUD и субтитры Династии (из nap1.js).
   Кадр: node render.mjs dk1 - <папка> shots 1,3,5 ; ролик: N=… node render.mjs dk1 - out.mp4 */
(function(){'use strict';
const T3=THREE,WW=1080,HH=1920;
CLIP.fonts=['700 96px Osw','700 170px Osw','600 24px JBM','600 20px JBM','600 40px JBM','800 60px Osw'];
let R,GL,SC,CAM,COMP,BOKEH,BLOOM;
const MOD={},ACT=[],LAMPS=[],SPARK=[],DUST=[];
const sfont=(w,s,f)=>`${w} ${s}px ${f}`;
const hs=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
const smo=k=>k<=0?0:k>=1?1:k*k*(3-2*k);
const inv=(a,b,t)=>Math.max(0,Math.min(1,(t-a)/(b-a)));

/* ---------- люди ---------- */
async function loadM(n){if(MOD[n])return MOD[n];const L=new T3.GLTFLoader();MOD[n]=await new Promise((ok,no)=>L.load('m3d/'+n+'.gltf',ok,undefined,no));return MOD[n];}
// cl: цвета по имени материала; anim: имя анимации; off: сдвиг времени анимации
function person(g,o){const root=T3.SkeletonUtils.clone(g.scene);
  root.traverse(m=>{if(!m.isMesh)return;m.castShadow=true;m.receiveShadow=true;
    const mats=Array.isArray(m.material)?m.material:[m.material];
    m.material=mats.map(x=>{const n=x.clone();const c=(o.cl||{})[x.name];if(c)n.color=new T3.Color(c);n.roughness=.78;n.metalness=0;return n;});
    if(m.material.length===1)m.material=m.material[0];});
  root.scale.setScalar(o.s||.58);root.position.set(o.x||0,0,o.z||0);root.rotation.y=o.ry||0;SC.add(root);
  const mx=new T3.AnimationMixer(root),bones={};root.traverse(b=>{if(b.isBone){bones[b.name]=b;bones[b.name.replace(/(Arm|Leg|Fist|Shoulder|Foot)([LR])$/,'$1.$2')]=b;}});
  const P={root,mx,bones,o,acts:{}};for(const a of g.animations){P.acts[a.name]=mx.clipAction(a);}
  ACT.push(P);return P;}
function poseAt(P,t){const o=P.o,seq=o.seq||[[0,o.anim||'Idle']];// [[с какой секунды, анимация], …]
  let cur=seq[0];for(const s of seq)if(t>=s[0])cur=s;
  for(const k in P.acts)P.acts[k].stop();
  const A=P.acts[cur[1]];if(!A)return;A.reset();A.play();A.setLoop(cur[2]==='once'?T3.LoopOnce:T3.LoopRepeat);A.clampWhenFinished=true;
  P.mx.setTime(Math.max(0,(t-cur[0])*(o.speed||1)+(o.off||0)));
  if(o.walk){const d=o.walk;P.root.position.x=d.x0+(d.x1-d.x0)*inv(d.t0,d.t1,t);P.root.position.z=d.z0+(d.z1-d.z0)*inv(d.t0,d.t1,t);}
  if(o.post)o.post(P,t);}
const SKIN='#e3a888',SKIN2='#d49a7a',EYE='#2b1a14';

/* ---------- стройка клуба ---------- */
function std(c,o={}){return new T3.MeshStandardMaterial(Object.assign({color:c,roughness:.85,metalness:0},o));}
function box(w,h,d,m,x,y,z,ry=0){const b=new T3.Mesh(new T3.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.rotation.y=ry;b.castShadow=true;b.receiveShadow=true;SC.add(b);return b;}
function cyl(r,h,m,x,y,z,rx=0,rz=0){const b=new T3.Mesh(new T3.CylinderGeometry(r,r,h,8),m);b.position.set(x,y,z);b.rotation.x=rx;b.rotation.z=rz;b.castShadow=true;b.receiveShadow=true;SC.add(b);return b;}
function canvasTex(w,h,fn){const cv=document.createElement('canvas');cv.width=w;cv.height=h;fn(cv.getContext('2d'),w,h);const t=new T3.CanvasTexture(cv);t.encoding=T3.sRGBEncoding;t.anisotropy=8;return t;}
function concreteTex(){return canvasTex(512,512,(g,w,h)=>{g.fillStyle='#8a8580';g.fillRect(0,0,w,h);
  for(let i=0;i<5000;i++){const v=110+hs(i)*60|0;g.fillStyle=`rgba(${v},${v-4},${v-8},${.06+hs(i*3)*.1})`;g.fillRect(hs(i*7)*w,hs(i*11)*h,1+hs(i*13)*3,1+hs(i*17)*3);}
  g.strokeStyle='rgba(60,56,52,.10)';g.lineWidth=2;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*w/4,0);g.lineTo(i*w/4,h);g.stroke();g.beginPath();g.moveTo(0,i*h/4);g.lineTo(w,i*h/4);g.stroke();}
  for(let i=0;i<14;i++){g.fillStyle=`rgba(40,36,32,${.05+hs(i)*.08})`;g.beginPath();g.ellipse(hs(i*5)*w,hs(i*9)*h,20+hs(i)*60,10+hs(i*2)*40,hs(i)*3,0,7);g.fill();}});}
function cityTex(){return canvasTex(1024,1024,(g,w,h)=>{g.clearRect(0,0,w,h);
  const T=[[90,520,120],[250,300,150],[420,140,130],[560,260,110],[700,380,140],[860,470,120]];// x, верх, ширина
  T.forEach(([x,y,bw],i)=>{const gr=g.createLinearGradient(0,y,0,h);gr.addColorStop(0,i===2?'#3a4a6a':'#2a3048');gr.addColorStop(1,'#141826');g.fillStyle=gr;
    g.beginPath();if(i===2){g.moveTo(x,h);g.lineTo(x,y+60);g.lineTo(x+bw/2,y);g.lineTo(x+bw,y+60);g.lineTo(x+bw,h);}else{g.rect(x,y,bw,h-y);}g.fill();
    for(let yy=y+30;yy<h;yy+=14)for(let xx=x+8;xx<x+bw-8;xx+=11){const k=hs(xx*3+yy*7+i);if(k>.55){g.fillStyle=k>.9?'rgba(255,214,150,.95)':'rgba(150,190,255,.55)';g.fillRect(xx,yy,6,7);}}
    g.fillStyle='rgba(255,60,60,.9)';g.beginPath();g.arc(x+bw/2,y-6,4,0,7);g.fill();});});}
function signTex(on){return canvasTex(1024,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.font='800 170px Osw';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  g.lineWidth=12;g.strokeStyle=on?'rgba(255,70,170,1)':'rgba(120,70,100,.9)';g.strokeText('MISHA CLUB',w/2,h/2+8);
  g.lineWidth=4;g.strokeStyle=on?'#ffd6f0':'rgba(170,130,150,.9)';g.strokeText('MISHA CLUB',w/2,h/2+8);});}
function buildClub(){
  const ct=concreteTex();ct.wrapS=ct.wrapT=T3.RepeatWrapping;ct.repeat.set(6,6);
  const floor=new T3.Mesh(new T3.PlaneGeometry(40,40),std('#6a645e',{map:ct,roughness:.55}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;SC.add(floor);
  const wallM=std('#6e6862',{map:ct});const darkM=std('#3a3634');
  // задняя стена с огромным проёмом — за ним ночной город
  const city=new T3.Mesh(new T3.PlaneGeometry(36,36),new T3.MeshBasicMaterial({map:cityTex(),transparent:true,fog:false}));city.position.set(2,9,-70);city.scale.setScalar(1.6);SC.add(city);
  const sky=new T3.Mesh(new T3.PlaneGeometry(120,60),new T3.MeshBasicMaterial({map:canvasTex(16,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#0b0d1e');gr.addColorStop(.55,'#2a2448');gr.addColorStop(.8,'#6a3e5a');gr.addColorStop(1,'#c86a52');g.fillStyle=gr;g.fillRect(0,0,w,h);}),fog:false}));sky.position.set(0,12,-60);SC.add(sky);
  // проём: вырезаем — две стены по бокам и перемычка сверху вместо цельной
  box(12,12,.4,wallM,-14,6,-14);box(12,12,.4,wallM,14,6,-14);box(16,3.2,.4,wallM,0,10.4,-14);
  // плёнка в проёме (полупрозрачная)
  const film=new T3.Mesh(new T3.PlaneGeometry(16,8.8,24,12),new T3.MeshStandardMaterial({color:'#cfd8e6',transparent:true,opacity:.18,roughness:.3,side:T3.DoubleSide,depthWrite:false}));film.position.set(0,4.4,-13.7);SC.add(film);LAMPS.film=film;
  // колонны рядами
  for(let i=0;i<4;i++){box(.7,12,.7,darkM,-5.5,6,-11+i*4.2);box(.7,12,.7,darkM,5.5,6,-11+i*4.2);}
  // потолок и балки
  const ceil=new T3.Mesh(new T3.PlaneGeometry(40,40),std('#2a2826'));ceil.rotation.x=Math.PI/2;ceil.position.y=7.2;SC.add(ceil);
  for(let i=0;i<6;i++)box(14,.5,.4,darkM,0,6.9,-12+i*3.2);
  // леса слева
  const pipe=std('#8a7a60',{roughness:.5,metalness:.3}),plank=std('#a07a50');
  for(let lv=0;lv<3;lv++){for(const z of [-9,-6.5,-4]){cyl(.04,2.2,pipe,-4.2,lv*2.2+1.1,z);cyl(.04,2.2,pipe,-3.2,lv*2.2+1.1,z);}
    box(1.2,.06,5.4,plank,-3.7,lv*2.2+2.2,-6.5);cyl(.03,5.2,pipe,-3.2,lv*2.2+1.2,-6.5,Math.PI/2);}
  // будущая барная стойка — под плёнкой, ящики, мешки
  box(5,1.1,1,std('#4a3a30'),2.6,.55,-8);const wrap=new T3.Mesh(new T3.BoxGeometry(5.1,1.15,1.1),new T3.MeshStandardMaterial({color:'#dfe6ee',transparent:true,opacity:.22,roughness:.2,depthWrite:false}));wrap.position.set(2.6,.58,-8);SC.add(wrap);
  for(let i=0;i<5;i++)box(.6,.5,.6,std(['#7a6a50','#5a5048','#8a7a62'][i%3]),3.6+(i%2)*.7,.25+(i>2?.5:0),-4.6-(i%3)*.7,hs(i)*.6);
  box(1.6,.06,3.2,plank,-1.8,.03,-3.6,.3);
  // вывеска клуба на стене — не горит
  const sg=new T3.Mesh(new T3.PlaneGeometry(6,1.5),new T3.MeshStandardMaterial({map:signTex(false),transparent:true,emissive:'#ff3aa0',emissiveIntensity:0,emissiveMap:signTex(true)}));sg.position.set(0,5.4,-13.75);SC.add(sg);LAMPS.sign=sg;
  // переноски на проводах: лампа + свет, качаются
  const wireM=new T3.LineBasicMaterial({color:'#111'});
  [[-1.6,-2.2,3.2,0],[2.4,-5.4,3.6,1.3],[-.6,-9,3.4,2.1],[4.6,-11,3.8,.7]].forEach(([x,z,len,ph],i)=>{
    const g=new T3.Group();g.position.set(x,7.1,z);SC.add(g);
    const wire=new T3.Line(new T3.BufferGeometry().setFromPoints([new T3.Vector3(0,0,0),new T3.Vector3(0,-len,0)]),wireM);g.add(wire);
    const cage=new T3.Mesh(new T3.CylinderGeometry(.09,.12,.22,8,1,true),new T3.MeshStandardMaterial({color:'#222',wireframe:true}));cage.position.y=-len-.1;g.add(cage);
    const bulb=new T3.Mesh(new T3.SphereGeometry(.08,12,8),new T3.MeshBasicMaterial({color:'#ffd9a0'}));bulb.position.y=-len-.12;g.add(bulb);
    const L=i===0?new T3.SpotLight(0xffb86a,70,16,1.1,.6,2):new T3.PointLight(0xffa860,i===1?9:6,11,2);
    L.position.y=-len-.12;g.add(L);if(i===0){L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0005;L.shadow.normalBias=.03;L.target.position.set(x+.2,0,z+.6);SC.add(L.target);}
    LAMPS.push({g,ph,len});});
  // синий отсвет сварки в глубине и холодный свет из проёма
  const weld=new T3.PointLight(0x7ab8ff,0,9,2);weld.position.set(-3.6,1.2,-10.5);SC.add(weld);LAMPS.weld=weld;
  const moon=new T3.DirectionalLight(0x6a7cff,.55);moon.position.set(-4,8,-20);moon.target.position.set(0,0,0);SC.add(moon,moon.target);
  SC.add(new T3.HemisphereLight(0x7a76b0,0x2a1810,.5));
  // искры сварки
  const sg2=new T3.BufferGeometry();const N=90;sg2.setAttribute('position',new T3.BufferAttribute(new Float32Array(N*3),3));
  const sp=new T3.Points(sg2,new T3.PointsMaterial({color:'#ffd27a',size:.07,transparent:true,blending:T3.AdditiveBlending,depthWrite:false}));SC.add(sp);SPARK.push(sp);
  // пыль в свете
  const dg=new T3.BufferGeometry(),DN=420;dg.setAttribute('position',new T3.BufferAttribute(new Float32Array(DN*3),3));
  const dp=new T3.Points(dg,new T3.PointsMaterial({color:'#ffe2b8',size:.025,transparent:true,opacity:.55,blending:T3.AdditiveBlending,depthWrite:false}));SC.add(dp);DUST.push(dp);}
function animClub(t){
  LAMPS.forEach(({g,ph},i)=>{g.rotation.z=Math.sin(t*1.1+ph)*(.07+.03*i);g.rotation.x=Math.sin(t*.8+ph*2)*.04;});
  const fl=Math.max(0,Math.sin(t*37)+Math.sin(t*23.7)*.6+Math.sin(t*61)*.4);const burst=(Math.sin(t*1.3)>-.2)?1:0;
  LAMPS.weld.intensity=burst*fl*7;
  const pa=SPARK[0].geometry.attributes.position;for(let i=0;i<pa.count;i++){const life=(t*1.4+hs(i))%1,vx=(hs(i*3)-.5)*2.4,vz=(hs(i*5)-.5)*1.2,vy=1.6+hs(i*7)*1.6;
    const tt=life*.9;let y=1.2+vy*tt-4.9*tt*tt;if(y<0)y=Math.abs(y)*.3;pa.setXYZ(i,-3.6+vx*tt,burst?y:-5,-10.5+vz*tt);}pa.needsUpdate=true;
  SPARK[0].material.opacity=.9;
  const da=DUST[0].geometry.attributes.position;for(let i=0;i<da.count;i++){const x=-4+hs(i)*9+Math.sin(t*.3+i)*.3,y=((hs(i*3)*5+t*.06*(.4+hs(i*5)))%5)+.2,z=-12+hs(i*7)*12;da.setXYZ(i,x,y,z);}da.needsUpdate=true;
  const fp=LAMPS.film.geometry.attributes.position;if(!LAMPS.film.userData.z0){LAMPS.film.userData.z0=Float32Array.from(fp.array);}
  const z0=LAMPS.film.userData.z0;for(let i=0;i<fp.count;i++){const x=z0[i*3],y=z0[i*3+1];fp.setZ(i,Math.sin(x*.9+t*1.7)*.12*Math.sin(y*.5+t)+Math.sin(x*2.1-t*2.3)*.05);}fp.needsUpdate=true;}

/* ---------- кадр 1: Миша на стройке ---------- */
// жест «давай»: правая рука вперёд ладонью вверх, кисть зовёт
function mishaPost(P,t){const B=P.bones,k=smo(inv(1.0,1.5,t))*(1-smo(inv(5.6,6.2,t)));if(!B['UpperArm.R'])return;
  const call=Math.max(0,Math.sin((t-1.5)*7.5))*inv(1.5,1.7,t)*(1-inv(3.4,3.6,t));
  B['UpperArm.R'].rotation.x+=-.9*k;B['UpperArm.R'].rotation.z+=.35*k;B['LowerArm.R'].rotation.x+=-.7*k-call*.45;
  B['Head'].rotation.y+=.35*k;B['Head'].rotation.x+=-.06*Math.sin(t*5)*k;B['Torso'].rotation.y+=.12*k;}
const SH=[
  {d:6.4,cam:t=>{const u=smo(t/6.4);const p=[lerp(-.35,-.05,u),lerp(1.15,1.25,u),lerp(2.6,1.5,u)],l=[lerp(.05,.25,u),lerp(1.15,1.2,u),-4.2];return {p,l,f:Math.hypot(p[0]-.35,p[1]-1.1,p[2]+4.2)};},
   words:[[0.25,'ДРУГ'],[0.62,'МИША'],[1.0,'ХОЧЕТ'],[1.4,'ТВОИ'],[1.75,'ДЕНЬГИ:',1],[2.9,'ДО'],[3.1,'ОТКРЫТИЯ'],[3.6,'ЕГО'],[3.85,'КЛУБА'],[4.3,'МЕСЯЦ.',1]],
   hud:'23:40 · СТРОЙКА КЛУБА'}];
function lerp(a,b,k){return a+(b-a)*k;}

/* ---------- запуск ---------- */
CLIP.init=async()=>{
  GL=document.createElement('canvas');GL.width=WW;GL.height=HH;
  R=new T3.WebGLRenderer({canvas:GL,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(WW,HH,false);
  R.outputEncoding=T3.sRGBEncoding;R.toneMapping=T3.ACESFilmicToneMapping;R.toneMappingExposure=1.15;R.shadowMap.enabled=true;R.shadowMap.type=T3.PCFSoftShadowMap;R.physicallyCorrectLights=true;
  SC=new T3.Scene();SC.background=new T3.Color('#0c0b14');SC.fog=new T3.FogExp2(0x1a1420,.045);
  CAM=new T3.PerspectiveCamera(38,WW/HH,.05,200);
  buildClub();
  const [bald,suit,work,cas2]=await Promise.all(['Casual_Bald','Suit_Male','Worker_Male','Casual2_Male'].map(loadM));
  // Миша: лысый, чёрная кожанка, тёмные брюки
  person(bald,{x:.35,z:-4.2,ry:-.25,cl:{Skin:SKIN,Face:EYE,Shirt:'#1c1a1e',Pants:'#2a2a30',Belt:'#111'},anim:'Idle',off:.4,post:mishaPost});
  // ты (Макс) — со спины на переднем плане, в размытии
  person(suit,{x:-.62,z:.55,ry:Math.PI-.15,cl:{Skin:SKIN2,Face:EYE,Black:'#1a1d26',Shirt:'#e8e8ec',Hair:'#3a2616'},anim:'Idle',off:1.1});
  // рабочие в глубине: несут, сварщик, идёт
  person(work,{x:-3.6,z:-10.1,ry:Math.PI*.5,cl:{Skin:SKIN2,Face:EYE},anim:'PickUp',off:.3,speed:.6});
  person(work,{x:3.2,z:-9.6,ry:-Math.PI/2,cl:{Skin:SKIN,Face:EYE},anim:'Walk_Carry',walk:{x0:5.5,x1:-.5,z0:-9.6,z1:-9.6,t0:0,t1:7}});
  person(cas2,{x:2.4,z:-9.0,ry:-.6,cl:{Skin:SKIN2,Face:EYE},anim:'Idle',off:2.2});
  if(Q.get('style')==='dbg'){ACT.length=0;SC.children.filter(o=>o.type==='Group'&&o.children.some(c=>c.type==='Bone'||c.isSkinnedMesh||c.type==='Object3D')).forEach(o=>{});
    for(let k=0;k<6;k++)person(bald,{x:-2.5+k,z:-2,ry:0,cl:{Skin:SKIN,Face:EYE},anim:'Idle',post:(P)=>{const B=P.bones;const ax=['x','y','z'][k%3],sg=k<3?1:-1;B['UpperArm.R'].rotation[ax]+=sg*1.0;}});}
  COMP=new T3.EffectComposer(R);COMP.setPixelRatio(1);COMP.setSize(WW,HH);COMP.addPass(new T3.RenderPass(SC,CAM));
  BOKEH=new T3.BokehPass(SC,CAM,{focus:4.5,aperture:.012,maxblur:.02,width:WW,height:HH});COMP.addPass(BOKEH);
  BLOOM=new T3.UnrealBloomPass(new T3.Vector2(WW/2,HH/2),.75,.6,.82);COMP.addPass(BLOOM);
  window.DK1={N:Math.round(SH.reduce((a,s)=>a+s.d,0)*30)};};

function shotAt(t){let a=0;for(const s of SH){if(t<a+s.d)return [s,t-a];a+=s.d;}return [SH[SH.length-1],SH[SH.length-1].d];}
CLIP.draw=(c,t,i)=>{if(Q.get('style')==='dbg'){for(const P of ACT)poseAt(P,1);CAM.position.set(0,1.2,3.5);CAM.fov=60;CAM.updateProjectionMatrix();CAM.lookAt(0,1,-2);R.render(SC,CAM);c.drawImage(GL,0,0);return;}const [s,u]=shotAt(t);
  animClub(u);for(const P of ACT)poseAt(P,u);
  const cm=s.cam(u);CAM.position.set(...cm.p);CAM.lookAt(...cm.l);CAM.updateMatrixWorld();
  BOKEH.uniforms.focus.value=cm.f;
  COMP.render();c.drawImage(R.domElement,0,0);
  dyVig(c,.75,.85);
  // бирка «до открытия»
  const kb=smo(inv(4.3,4.7,u));if(kb>0)plate(c,'ДО ОТКРЫТИЯ','30 ДНЕЙ',540,560,kb);
  dyHud(c,t,s.hud,'2012','01 / 07 · ВСЕ ХОТЯТ',t/60,'00:00:'+String(Math.floor(t)).padStart(2,'0'));
  const ws=s.words.filter(w=>u>=w[0]-.05||true);const line=u<2.8?ws.slice(0,5):ws.slice(5);
  dySub(c,line.map(w=>({t:w[1],a:w[0],acc:!!w[2]})),u);
  grain(c,i,.045);};
function plate(c,cap,num,x,y,k){c.save();reset(c);c.globalAlpha=k;c.translate(x,y);c.scale(.9+.1*k,.9+.1*k);c.textAlign='center';c.textBaseline='middle';
  c.font=sfont(600,26,'JBM');c.letterSpacing='6px';const w=c.measureText(cap).width+60;c.fillStyle='rgba(10,8,12,.72)';c.fillRect(-w/2,-110,w,46);c.fillStyle='rgba(255,220,170,.9)';c.fillText(cap,0,-87);
  c.letterSpacing='2px';c.font=sfont(700,170,'Osw');c.shadowColor='rgba(255,150,40,.7)';c.shadowBlur=40;c.fillStyle=lg(c,0,-60,0,80,[[0,'#fff2c0'],[.55,'#ffc23a'],[1,'#e0841a']]);c.fillText(num,0,10);c.restore();}

/* ---------- HUD и субтитры Династии (из nap1.js) ---------- */
function dyVig(c,top,bot){c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,`rgba(4,4,8,${top})`],[.12,`rgba(4,4,8,${top*.35})`],[.28,'rgba(4,4,8,0)'],[.68,'rgba(4,4,8,0)'],[.86,`rgba(4,4,8,${bot*.55})`],[1,`rgba(4,4,8,${bot})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,0,W,0,[[0,'rgba(4,4,8,.45)'],[.14,'rgba(4,4,8,0)'],[.86,'rgba(4,4,8,0)'],[1,'rgba(4,4,8,.45)']]);c.fillRect(0,0,W,H);c.restore();}
function dyHud(c,t,left,right,ch,k,clock){c.save();reset(c);c.shadowColor='rgba(0,0,0,.85)';c.shadowBlur=10;
  const [l1,l2]=String(left).split(' · ');c.fillStyle='#ff5a36';c.beginPath();c.arc(66,128,5,0,TAU);c.fill();
  c.font=sfont(600,20,'JBM');c.letterSpacing='3px';c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='rgba(235,235,235,.82)';c.fillText(l1,82,135);
  if(l2){const w=c.measureText(l1+' · ').width;c.fillStyle='rgba(235,235,235,.5)';c.fillText(' · ',82+c.measureText(l1).width,135);c.fillStyle='#ffa040';c.fillText(l2,82+w,135);}
  c.textAlign='right';c.font=sfont(600,40,'JBM');c.fillStyle='rgba(245,245,245,.95)';c.fillText(right,W-66,140);
  const y=1760;c.font=sfont(600,17,'JBM');c.textAlign='left';c.fillStyle='rgba(235,235,235,.7)';c.fillText(ch,80,y);c.textAlign='right';c.fillStyle='rgba(235,235,235,.45)';c.fillText(clock,W-80,y);
  c.shadowBlur=0;c.strokeStyle='rgba(255,255,255,.22)';c.lineWidth=2;c.beginPath();c.moveTo(80,y+30);c.lineTo(W-80,y+30);c.stroke();
  for(let i=0;i<=24;i++){const x=lerp(80,W-80,i/24);c.beginPath();c.moveTo(x,y+30);c.lineTo(x,y+(i%4?24:20));c.stroke();}
  const px=lerp(80,W-80,Math.max(0,Math.min(1,k)));c.strokeStyle='#ff9a2e';c.lineWidth=3;c.beginPath();c.moveTo(80,y+30);c.lineTo(px,y+30);c.stroke();c.fillStyle='#ff9a2e';c.save();c.translate(px,y+30);c.rotate(Math.PI/4);c.fillRect(-6,-6,12,12);c.restore();
  c.strokeStyle='rgba(255,255,255,.28)';c.lineWidth=2;const m=36,L2=26;for(const [x,yy,dx,dy] of [[m,m+40,1,1],[W-m,m+40,-1,1],[m,H-m,1,-1],[W-m,H-m,-1,-1]]){c.beginPath();c.moveTo(x,yy+dy*L2);c.lineTo(x,yy);c.lineTo(x+dx*L2,yy);c.stroke();}
  c.restore();}
function dySub(c,ws,t){if(!ws.length)return;c.save();reset(c);c.font=sfont(700,96,'Osw');const sp=c.measureText(' ').width*.9;const m=ws.map(w=>c.measureText(w.t).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc2=Math.min(1,940/tot);
  c.translate(540,1230);c.scale(sc2,sc2);let x=-tot/2;c.textAlign='left';c.textBaseline='middle';
  for(let i=0;i<ws.length;i++){const w=ws[i],on=t>=w.a;c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=24;c.shadowOffsetY=4;
    if(!on){c.fillStyle='rgba(150,150,150,.4)';c.fillText(w.t,x,0);}
    else if(w.acc){c.fillStyle='#ff8a1e';c.shadowColor='rgba(255,60,0,.65)';c.shadowBlur=30;c.fillText(w.t,x,0);c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=6;c.fillStyle=lg(c,0,-40,0,40,[[0,'#ffd27a'],[1,'#ff7a12']]);c.fillText(w.t,x,0);}
    else{c.fillStyle='#ffffff';c.fillText(w.t,x,0);}x+=m[i]+sp;}c.restore();}
})();
