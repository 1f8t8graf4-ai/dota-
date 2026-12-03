/* «Александр» — проба 3D-скелета (03.12): конь и всадник — модели со скелетом (Quaternius, CC0, r3d/),
   рисуются плоско в 2–3 тона (three.js, MeshToon), кадр — наш 2D-мир из alx7 (небо, свет, HUD, субтитры).
   Сцены: 0:15.7 «садишься на коня» (дыбы) и 0:22 «проезжаешь вдоль строя».
   Поза всадника — направлениями костей в осях коня (вперёд f, вверх u, вбок s), как в нашем 2D-скелете,
   а длины и пропорции — из модели. Кадр: node render.mjs r3d - <папка> shots 16.5,23 ; лист проверки — QX='&dbg=1'. */
const R3={};
(function(){
const T=THREE,V3=()=>new T.Vector3(),Q4=()=>new T.Quaternion();
let GL,RN,SC,CAM,HEMI,KEY,RIM,horse,man,hm,mm,HB={},MB={},extra=[];
R3.ready=false;
function smooth(g){// сглаженные нормали: низкополигональные грани не видны, тон ложится мягко
  const p=g.attributes.position,n=g.attributes.normal,acc=new Map(),k=i=>Math.round(p.getX(i)*2)+'_'+Math.round(p.getY(i)*2)+'_'+Math.round(p.getZ(i)*2);
  for(let i=0;i<p.count;i++){const kk=k(i),a=acc.get(kk)||[0,0,0];a[0]+=n.getX(i);a[1]+=n.getY(i);a[2]+=n.getZ(i);acc.set(kk,a);}
  for(let i=0;i<p.count;i++){const a=acc.get(k(i)),l=Math.hypot(a[0],a[1],a[2])||1;n.setXYZ(i,a[0]/l,a[1]/l,a[2]/l);}n.needsUpdate=true;}
const GRAD=(()=>{const d=new Uint8Array([120,120,120,255,178,178,178,255,255,255,255,255]);const t=new T.DataTexture(d,3,1);t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true;return t;})();
const toon=(col,o)=>new T.MeshToonMaterial(Object.assign({color:new T.Color(col).convertSRGBToLinear(),gradientMap:GRAD,side:T.DoubleSide},o||{}));
function bindPos(sk,name){const i=sk.bones.findIndex(b=>b.name===name);const m=new T.Matrix4().copy(sk.boneInverses[i]).invert();return V3().setFromMatrixPosition(m);}
// человек: цвет по кости и высоте в позе привязки — кожа, белый хитон, бронзовый пояс, красные птеруги, сандалии
function paintMan(mesh){const g=mesh.geometry,sk=mesh.skeleton,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,p=g.attributes.position,col=new Float32Array(p.count*3);
  const BS=mesh.bindMatrix.elements[5],knee=bindPos(sk,'LeftLeg').y,hip=bindPos(sk,'LeftUpLeg').y,el=bindPos(sk,'LeftForeArm').y,neck=bindPos(sk,'Neck').y;
  const C={skin:[.92,.66,.45],tun:[.95,.92,.86],belt:[.78,.55,.22],skirt:[.95,.92,.86],shoe:[.36,.2,.12],hair:[.86,.66,.32]};
  for(let i=0;i<p.count;i++){let b=0,w=-1;for(let j=0;j<4;j++){const ww=sw.array[i*4+j];if(ww>w){w=ww;b=si.array[i*4+j];}}
    const nm=sk.bones[b].name,y=p.getY(i)*BS;let c=C.tun;
    if(/Head|Neck/.test(nm))c=y<neck-2?C.tun:C.skin;
    else if(/Hand|ForeArm/.test(nm))c=C.skin;
    else if(/Arm$|Shoulder/.test(nm))c=y<el+40?C.skin:C.tun;
    else if(/UpLeg/.test(nm))c=y>knee+(hip-knee)*.45?C.skirt:C.skin;
    else if(/Leg$/.test(nm))c=y<knee-70?C.shoe:C.skin;
    else if(/Foot|Toe/.test(nm))c=C.shoe;
    else if(nm==='Hips')c=y>hip+14?C.belt:C.skirt;
    col[i*3]=Math.pow(c[0],2.2);col[i*3+1]=Math.pow(c[1],2.2);col[i*3+2]=Math.pow(c[2],2.2);}
  g.setAttribute('color',new T.BufferAttribute(col,3));mesh.material=toon('#ffffff',{vertexColors:true});}
// жёсткая вещь на кости: геометрия в координатах позы привязки, каждый кадр — bone.matrixWorld × boneInverse
function rigid(mesh,sk,bone,geo,mat){const i=sk.bones.findIndex(b=>b.name===bone),m=new T.Mesh(geo,mat);m.matrixAutoUpdate=false;m.frustumCulled=false;SC.add(m);
  extra.push(()=>{m.matrix.multiplyMatrices(sk.bones[i].matrixWorld,sk.boneInverses[i]);});return m;}
R3.init=async()=>{GL=document.createElement('canvas');GL.width=1080;GL.height=1920;
  RN=new T.WebGLRenderer({canvas:GL,alpha:true,antialias:true,preserveDrawingBuffer:true});RN.setSize(1080,1920,false);RN.outputEncoding=T.sRGBEncoding;RN.setClearColor(0,0);
  SC=new T.Scene();HEMI=new T.HemisphereLight(0xffe2c4,0x3a2440,.62);SC.add(HEMI);KEY=new T.DirectionalLight(0xffd8b0,1.05);SC.add(KEY);RIM=new T.DirectionalLight(0xffb070,.0);SC.add(RIM);
  CAM=new T.PerspectiveCamera(20,1080/1920,10,20000);
  const L=new T.FBXLoader();horse=await L.loadAsync('r3d/horse.fbx');man=await L.loadAsync('r3d/human.fbx');SC.add(horse);SC.add(man);
  horse.traverse(n=>{if(n.isBone)HB[n.name]=n;if(n.isMesh){smooth(n.geometry);n.frustumCulled=false;const ms=n.material;
    n.material=ms.map(m=>/006/.test(m.name)?toon('#0b0a0e'):toon('#1d1a24'));R3.hmesh=n;}});
  man.traverse(n=>{if(n.isBone)MB[n.name]=n;if(n.isMesh){smooth(n.geometry);n.frustumCulled=false;paintMan(n);R3.mmesh=n;}});
  hm=new T.AnimationMixer(horse);mm=new T.AnimationMixer(man);
  // голова как у них: светлые кудри шапкой и два белых пера; оси позы привязки: вперёд — от пятки к носку
  const hs=R3.mmesh.skeleton,hd=bindPos(hs,'Head'),ht=bindPos(hs,'HeadTop_End'),up=V3().subVectors(ht,hd).normalize(),cen=V3().copy(hd).lerp(ht,.5);
  const fw=V3().subVectors(bindPos(hs,'LeftToeBase'),bindPos(hs,'LeftFoot'));fw.addScaledVector(up,-fw.dot(up)).normalize();const sd=V3().crossVectors(up,fw).normalize();
  const B=new T.Matrix4().makeBasis(fw,up,sd);const put=(g,x,y,z)=>{g.applyMatrix4(B);g.translate(cen.x+fw.x*x+up.x*y+sd.x*z,cen.y+fw.y*x+up.y*y+sd.y*z,cen.z+fw.z*x+up.z*y+sd.z*z);return g;};
  const hair=new T.SphereGeometry(46,22,14,0,Math.PI*2,0,Math.PI*.62);hair.scale(1.12,.9,1.04);rigid(R3.mmesh,hs,'Head',put(hair,-7,4,0),toon('#e6b85a'));
  for(let k=0;k<7;k++){const cu=new T.SphereGeometry(14,10,8);const a=-Math.PI*.5+k*Math.PI/6;rigid(R3.mmesh,hs,'Head',put(cu,-22-Math.cos(a)*26,-22+Math.cos(a)*6,Math.sin(a)*40),toon('#e6b85a'));}
  for(const sx of [-1,1]){const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(30,30,10,100,-30,150);sh.bezierCurveTo(-16,90,-30,40,-18,0);sh.lineTo(0,0);const fg=new T.ShapeGeometry(sh,10);
    fg.scale(.8,.8,.8);fg.rotateZ(.55);fg.rotateX(sx*.32);rigid(R3.mmesh,hs,'Head',put(fg,-10,28,sx*18),toon('#fbf6ec'));}
  // меч на поясе, щита нет (у них нет)
  // плащ, чепрак, поводья — пересобираются каждый кадр
  R3.cape=new T.Mesh(new T.PlaneGeometry(1,1,6,12),toon('#b8222c'));R3.cape.frustumCulled=false;SC.add(R3.cape);
  R3.cloth=new T.Mesh(new T.PlaneGeometry(1,1,6,6),toon('#c42a30'));R3.cloth.frustumCulled=false;SC.add(R3.cloth);
  R3.reinM=toon('#a8181e');R3.reins=[];R3.ready=true;};
function play(mx,obj,name,t){mx.stopAllAction();const a=obj.animations.find(a=>a.name.endsWith('|'+name));mx.clipAction(a).play();mx.setTime(((t%a.duration)+a.duration)%a.duration);obj.updateMatrixWorld(true);}
const _a=V3(),_b=V3(),_q=Q4(),_pq=Q4(),_wq=Q4();
function aim(bone,child,dir){bone.updateMatrixWorld(true);bone.getWorldPosition(_a);child.getWorldPosition(_b);const cur=_b.sub(_a).normalize();
  _q.setFromUnitVectors(cur,V3().copy(dir).normalize());bone.getWorldQuaternion(_wq);_wq.premultiply(_q);bone.parent.getWorldQuaternion(_pq);bone.quaternion.copy(_pq.invert().multiply(_wq));bone.updateMatrixWorld(true);}
const wp=(b)=>b.getWorldPosition(V3());
// рама коня: вперёд — от крупа к холке, вверх — перпендикуляр
function hframe(){const f=V3().subVectors(wp(HB.Shoulders),wp(HB.Hips)).normalize();const s=V3().crossVectors(new T.Vector3(0,1,0),f).normalize();const u=V3().crossVectors(f,s).normalize();return {f,u,s};}
const D=(F,a,b,c)=>V3().addScaledVector(F.f,a).addScaledVector(F.u,b).addScaledVector(F.s,c);
// поза коня. mode: 'gal' (галоп, ph 0..1), 'rear' (k — насколько поднялся), 'walk'
R3.horsePose=(mode,ph,k)=>{horse.position.set(0,0,0);horse.rotation.set(0,0,0);
  if(mode==='gal')play(hm,horse,'Run',ph*.8333);else if(mode==='walk')play(hm,horse,'Walk',ph*2.667);
  else{play(hm,horse,'Idle',.3);if(k<=0.001){horse.updateMatrixWorld(true);return;}const a=k*.7;// встаёт на задние: поворот вокруг задних копыт
    const piv=new T.Vector3(0,10,-260);horse.position.copy(piv);horse.rotation.x=-a;horse.position.add(V3().copy(piv).negate().applyEuler(horse.rotation));horse.updateMatrixWorld(true);
    const F={f:new T.Vector3(0,0,1).applyEuler(horse.rotation),u:new T.Vector3(0,1,0).applyEuler(horse.rotation),s:new T.Vector3(1,0,0)};
    const W=(x,y,z)=>V3(0,0,0).set(x,y,z);
    for(const sd of ['L','R']){const sg=sd==='L'?1:-1,kick=Math.sin(ph*Math.PI*2+(sd==='L'?0:1.2));
      // передние поджаты: плечо вперёд-вниз, пясть назад
      aim(HB['FrontUpLeg'+sd],HB['FrontLowLeg'+sd],D(F,.55+.15*kick,-.75,0));aim(HB['FrontLowLeg'+sd],HB['FrontLowLeg'+sd+'_end'],D(F,-.15-.25*kick,-.95,0));
      // задние под корпус, почти вертикально в мире
      aim(HB['BackUpLeg'+sd],HB['BackLowLeg'+sd],W(0,-1,.35*k+.1));aim(HB['BackLowLeg'+sd],HB['BackLowLeg'+sd+'_end'],W(0,-1,-.25));}
    for(const sd of ['L','R']){for(const [ft,lg] of [['BackFoot','BackLowLeg'],['FrontFoot','FrontLowLeg']]){const fb=HB[ft+sd],e=wp(HB[lg+sd+'_end']);fb.position.copy(fb.parent.worldToLocal(e));if(ft==='BackFoot'){fb.parent.getWorldQuaternion(_pq);fb.quaternion.copy(_pq.invert());}else{HB[lg+sd].getWorldQuaternion(_wq);fb.parent.getWorldQuaternion(_pq);fb.quaternion.copy(_pq.invert().multiply(_wq));}fb.updateMatrixWorld(true);}}
    aim(HB.Neck,HB.Head,D(F,.35,1,0).lerp(W(0,1,.9),.5));aim(HB.Head,HB.Head_end,W(0,-.2,1).add(W(0,.4,0).multiplyScalar(Math.sin(ph*6.3)*.3)));
    aim(HB.Tail1,HB.Tail2,W(0,-.6,-1));aim(HB.Tail2,HB.Tail3,W(0,-1,-.6));}
  horse.updateMatrixWorld(true);};
// всадник: сидит глубоко за холкой, спина прямая, бёдра по бокам, пятка под бедром, руки низко у холки
R3.riderPose=(o)=>{o=o||{};play(mm,man,'Idle',0);const F=hframe(),lean=o.lean||0,arm=o.arm||0;
  // разворот человека по осям коня (у модели лицо в +Z, верх +Y)
  const m=new T.Matrix4().makeBasis(V3().copy(F.s),V3().copy(F.u),V3().copy(F.f));man.quaternion.setFromRotationMatrix(m);man.position.set(0,0,0);man.updateMatrixWorld(true);
  const seat=wp(HB.Torso).lerp(wp(HB.Shoulders),.32).addScaledVector(F.u,o.seatU==null?96:o.seatU),hp=wp(MB.Hips);man.position.add(seat.sub(hp));man.updateMatrixWorld(true);
  const up=(a)=>D(F,Math.sin(a),Math.cos(a),0),bob=o.bob||0;
  aim(MB.Spine,MB.Spine1,up(lean+bob*.4));aim(MB.Spine1,MB.Spine2,up(lean+bob*.6));aim(MB.Spine2,MB.Neck,up(lean+bob));aim(MB.Neck,MB.Head,up(lean*.4));aim(MB.Head,MB.HeadTop_End,up(lean*.2+(o.head||0)));
  for(const sd of ['Left','Right']){const sg=sd==='Left'?1:-1;
    aim(MB[sd+'UpLeg'],MB[sd+'Leg'],D(F,.5,-.55,sg*.78));aim(MB[sd+'Leg'],MB[sd+'Foot'],D(F,-.12,-1,sg*.08));aim(MB[sd+'Foot'],MB[sd+'ToeBase'],D(F,1,-.35,sg*.1));
    const raise=sd==='Right'?arm:0;
    aim(MB[sd+'Arm'],MB[sd+'ForeArm'],D(F,.35+raise*.2,-.8+raise*1.9,sg*.32));
    aim(MB[sd+'ForeArm'],MB[sd+'Hand'],raise>.5?D(F,.3,1,sg*.1):D(F,1,-.05,-sg*.22));aim(MB[sd+'Hand'],MB[sd+'HandIndex1'],raise>.5?D(F,.2,1,0):D(F,1,-.15,-sg*.15));}
  man.updateMatrixWorld(true);
  // поводья: от кистей к удилам
  for(const r of R3.reins)SC.remove(r);R3.reins.length=0;const bit=wp(HB.Head).lerp(wp(HB.Head_end),.78);
  for(const sd of ['Left','Right']){const h=wp(MB[sd+'Hand']).addScaledVector(F.f,8),mid=V3().addVectors(h,bit).multiplyScalar(.5).addScaledVector(F.u,-14);
    const tb=new T.Mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(h,mid,V3().copy(bit).addScaledVector(F.s,sd==='Left'?16:-16)),12,2.2,5,false),R3.reinM);tb.frustumCulled=false;SC.add(tb);R3.reins.push(tb);}
  // плащ от плеч, назад по ветру
  const shL=wp(MB.LeftArm).lerp(wp(MB.LeftShoulder),.35).addScaledVector(F.f,-16),shR=wp(MB.RightArm).lerp(wp(MB.RightShoulder),.35).addScaledVector(F.f,-16);
  const g=R3.cape.geometry,p=g.attributes.position,wind=o.wind==null?.6:o.wind,t=o.t||0,len=o.capeL||300,back=V3().copy(F.f).negate(),dn=new T.Vector3(0,-1,0);
  const cc=V3().addVectors(shL,shR).multiplyScalar(.5),hw=shL.distanceTo(shR)/2,cs=o.capeSide==null?1:o.capeSide;
  for(let j=0;j<=12;j++)for(let i=0;i<=6;i++){const u=i/6,v=j/12,ix=j*7+i,ang=(u-.5)*Math.PI*(1.1-v*.3),w=hw*(1+v*.9);
    const base=V3().copy(cc).addScaledVector(F.s,-Math.sin(ang)*w).addScaledVector(back,Math.cos(ang)*w*.55-hw*.2);
    const wv=Math.sin(t*9-v*5+u*1.5)*v*26*(.5+wind),fl=Math.sin(t*6-v*3.5+u*2)*v*18;
    base.addScaledVector(back,len*v*(.25+wind*.75)).addScaledVector(dn,len*v*(1-wind*.75)*.9).addScaledVector(F.u,wv+v*v*wind*40).addScaledVector(F.s,fl+cs*v*len*.12).addScaledVector(dn,len*v*.62*Math.max(0,cs*Math.sin(ang)*-1+.15)*(.4+wind*.6)).addScaledVector(F.s,cs*Math.max(0,-Math.sin(ang))*v*len*.15);
    p.setXYZ(ix,base.x,base.y,base.z);}
  p.needsUpdate=true;g.computeVertexNormals();
  // чепрак — маленький, на спине за холкой
  const cg=R3.cloth.geometry,cp=cg.attributes.position,T0=wp(HB.Torso);
  for(let j=0;j<=6;j++)for(let i=0;i<=6;i++){const u=i/6-.5,v=j/6-.5,ang=u*Math.PI*.95,ix=j*7+i;
    const q=V3().copy(T0).addScaledVector(F.u,40+Math.cos(ang)*30-30).addScaledVector(F.s,Math.sin(ang)*112).addScaledVector(F.f,v*160-14).addScaledVector(F.u,-Math.abs(u)*Math.abs(u)*60);cp.setXYZ(ix,q.x,q.y,q.z);}
  cp.needsUpdate=true;cg.computeVertexNormals();
  for(const f of extra)f();};
// снимок: камера, свет; возвращает холст 1080×1920 с прозрачным фоном
R3.shot=(o)=>{CAM.fov=o.fov||20;CAM.position.copy(o.cam);CAM.up.set(0,1,0);CAM.lookAt(o.tgt);CAM.updateProjectionMatrix();
  KEY.position.copy(o.key||new T.Vector3(-400,600,700));KEY.color.set(o.keyC||'#ffd8b0');KEY.intensity=o.keyI==null?1.05:o.keyI;
  RIM.position.copy(o.rim||new T.Vector3(300,300,-900));RIM.color.set(o.rimC||'#ffb070');RIM.intensity=o.rimI||0;HEMI.intensity=o.hemi==null?.62:o.hemi;
  RN.render(SC,CAM);return GL;};
R3.proj=(v)=>{const p=V3().copy(v).project(CAM);return [(p.x+1)/2*1080,(1-p.y)/2*1920];};
R3.HB=HB;R3.MB=MB;R3.V=(x,y,z)=>new T.Vector3(x,y,z);R3.wp=wp;
})();

/* ---------------- сцены ---------------- */
const CLIPinit7=CLIP.init;
CLIP.init=async()=>{await CLIPinit7();await R3.init();};
const DBG=Q.get('dbg');
if(DBG){CLIP.draw=(c,t,i)=>{c.fillStyle='#e9d6c0';c.fillRect(0,0,1080,1920);const V=R3.V;
  const cells=[['gal',0],['gal',.25],['gal',.5],['gal',.75],['rear',.2],['rear',.6]];
  cells.forEach(([m,ph],k)=>{if(m==='gal')R3.horsePose('gal',ph);else R3.horsePose('rear',ph,1);R3.riderPose({lean:m==='gal'?.22:.55,t:ph,wind:m==='gal'?.8:.3});
    const side=k%2===1&&m==='rear',ce=R3.wp(R3.HB.Torso);const cam=side?V(2600,ce.y+300,1800).add(V(ce.x,0,ce.z)):V(4200,ce.y+200,ce.z);const g=R3.shot({cam,tgt:ce,fov:22,rimI:.3});
    const cx=(k%2)*540,cy=Math.floor(k/2)*640;c.drawImage(g,0,320,1080,1280,cx,cy,540,640);c.fillStyle='#000';c.font='22px sans-serif';c.fillText(m+' '+ph,cx+10,cy+620);});};}

/* 3D вместо 2D-коня в сценах alx7: horseF рисует коня со всадником, riderF молчит */
let R3S=null,R3C={};
function horse3(c,P,x,y,s,dir,t){const S=R3S||{mode:'gal',ph:(t*2.3)%1};const g0=hRig(P).ground,gy=y+g0*s,wpx=1.42*s*67*(S.size||1);
  const key=[t,S.mode,dir].join('|');let o=R3C[key];
  if(!o){R3.horsePose(S.mode,S.ph,S.k||0);R3.riderPose({lean:S.lean||0,t,wind:S.wind==null?.7:S.wind,capeSide:-dir,bob:S.bob||0,head:S.head||0,capeL:S.capeL});
    const V=R3.V,cam=V(-dir*4300,430,-60),tg=V(0,430,-60),lx=LT.x||0;
    const gl=R3.shot({cam,tgt:tg,fov:26,key:V(-dir*900,1100,-lx*dir*700+300),keyC:LT.col||'#ffd8b0',keyI:1.1,rim:V(dir*900,500,lx*dir*900),rimC:'#ffb27a',rimI:.55,hemi:.55});
    const a=R3.proj(V(0,0,S.mode==='rear'?-230*(S.k||0):0)),b0=R3.proj(V(0,0,0)),b=R3.proj(V(0,411,0));o={a,ppu:b0[1]-b[1]};R3C={};R3C[key]=o;
    o.img=document.createElement('canvas');o.img.width=1080;o.img.height=1920;o.img.getContext('2d').drawImage(gl,0,0);}
  const sc=wpx/o.ppu;c.drawImage(o.img,x-o.a[0]*sc,gy-o.a[1]*sc,1080*sc,1920*sc);
  return {_x:x,_gy:gy,_k:s*67,saddle:null};}
function with3(fn){const hf=horseF,rf=riderF;horseF=horse3;riderF=()=>{};try{fn();}finally{horseF=hf;riderF=rf;R3S=null;}}
if(!DBG){
  D4.rear=(c,t,lt,k)=>{const l2=lt-1.15,kr=cl(l2/.55);R3S={mode:kr>0?'rear':'walk',ph:kr>0?(t*1.25)%1:0,k:kr>0?E.outB(kr,1.12):0,lean:kr>0?.15+.5*kr:.08,wind:.25+.2*kr,size:.74};
    if(kr<=0){R3S.mode='rear';R3S.k=0;}
    with3(()=>D3rear6(c,t,lt,k));if(lt>1.3)tag3(c,'БУЦЕФАЛ · «БЫЧЬЯ ГОЛОВА»',540,420,{s:22,a:cl((lt-1.3)/.3)});};
  D4.ride=(c,t,lt,k)=>{const cl1=lt>=1.0&&lt<1.85;R3S={mode:'gal',ph:(t*(cl1?2.7:2.3))%1,lean:cl1?.34:.22,wind:cl1?1:.85,bob:.06*Math.sin(TAU*((t*2.3)%1)),size:cl1?1:1.6};
    with3(()=>D3.ride(c,t,lt,k));};
}
