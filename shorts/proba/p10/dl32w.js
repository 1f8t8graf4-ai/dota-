"use strict";
/* dl32w — движок объёмного «Духless» (04.12; Андрей: «объёмные, как архив v15, Александр, почти любая лока — тут лес, Тверская»).
   Места — сцены three.js, построенные кодом: дымка, один главный свет, тени, глубина резкости, свечение, частицы.
   Люди — два варианта Gemini (выбрал Андрей: «первое и третье»):
     A — «картонки»: принятый Макс другого Claude (duh8, вид cel) нарисован в текстуру и стоит плоской карточкой внутри объёмного места,
         свет сцены его красит, на полу — тень от силуэта (как пацан в лесу у референса);
     B — «манекены»: безликие низкополигональные люди в костюмах из простых тел, свет и тени — настоящие 3D (как SUPERHOT).
   Всё общее для dl32.js. */
THREE.ColorManagement.legacyMode=false;// цвета #rrggbb — как в sRGB (иначе костюмы светлеют)
const T3=THREE,WW=1080,HH=1920,D32={sets:{},style:(Q.get('style')||'A').toUpperCase()};
let R3,GLC,COMP,RP,BOKEH,BLOOM,CAM;
const hs3=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
const sm3=k=>k<=0?0:k>=1?1:k*k*(3-2*k);

/* ---------- рендер ---------- */
function d32gl(){GLC=document.createElement('canvas');GLC.width=WW;GLC.height=HH;
  R3=new T3.WebGLRenderer({canvas:GLC,antialias:true,preserveDrawingBuffer:true});R3.setPixelRatio(1);R3.setSize(WW,HH,false);
  R3.outputEncoding=T3.sRGBEncoding;R3.toneMapping=T3.ACESFilmicToneMapping;R3.toneMappingExposure=1.1;R3.shadowMap.enabled=true;R3.shadowMap.type=T3.PCFSoftShadowMap;R3.physicallyCorrectLights=true;
  CAM=new T3.PerspectiveCamera(40,WW/HH,.05,600);
  COMP=new T3.EffectComposer(R3);COMP.setPixelRatio(1);COMP.setSize(WW,HH);RP=new T3.RenderPass(new T3.Scene(),CAM);COMP.addPass(RP);
  BOKEH=new T3.BokehPass(RP.scene,CAM,{focus:5,aperture:.01,maxblur:.012,width:WW,height:HH});COMP.addPass(BOKEH);
  BLOOM=new T3.UnrealBloomPass(new T3.Vector2(WW/2,HH/2),.6,.5,.85);COMP.addPass(BLOOM);}
// v: {p:[x,y,z], l:[x,y,z], fov, roll, f:фокус (м), ap:диафрагма, mb:макс. размытие, bl:свечение, ex:экспозиция}
function d32render(set,v){RP.scene=set.S;BOKEH.scene=set.S;BOKEH.camera=CAM;
  CAM.fov=v.fov||40;CAM.near=v.near||.05;CAM.far=v.far||600;CAM.updateProjectionMatrix();CAM.position.set(...v.p);CAM.up.set(0,1,0);CAM.lookAt(...v.l);if(v.roll)CAM.rotateZ(v.roll);CAM.updateMatrixWorld();
  BOKEH.uniforms.focus.value=v.f||CAM.position.distanceTo(new T3.Vector3(...v.l));BOKEH.uniforms.aperture.value=v.ap===undefined?.004:v.ap;BOKEH.uniforms.maxblur.value=v.mb===undefined?.008:v.mb;
  BLOOM.strength=v.bl===undefined?.55:v.bl;R3.toneMappingExposure=v.ex||set.ex||1.1;
  if(set.upd)set.upd(set.t,v);for(const p of set.people||[])p.upd(set.t,CAM);
  COMP.render();return GLC;}

/* ---------- кирпичики ---------- */
function M3(c,o={}){return new T3.MeshStandardMaterial(Object.assign({color:c,roughness:.8,metalness:0},o));}
function MB(c,o={}){return new T3.MeshBasicMaterial(Object.assign({color:c},o));}
function add3(par,geo,m,x=0,y=0,z=0,o={}){const me=new T3.Mesh(geo,m);me.position.set(x,y,z);if(o.ry)me.rotation.y=o.ry;if(o.rx)me.rotation.x=o.rx;if(o.rz)me.rotation.z=o.rz;
  me.castShadow=o.cs!==false;me.receiveShadow=o.rs!==false;par.add(me);return me;}
const bx=(par,w,h,d,m,x,y,z,o)=>add3(par,new T3.BoxGeometry(w,h,d),m,x,y,z,o);
const cy3=(par,r1,r2,h,m,x,y,z,o={})=>add3(par,new T3.CylinderGeometry(r1,r2,h,o.seg||10),m,x,y,z,o);
function ctex(w,h,fn,o={}){const cv=document.createElement('canvas');cv.width=w;cv.height=h;const g=cv.getContext('2d');fn(g,w,h);const t=new T3.CanvasTexture(cv);t.encoding=T3.sRGBEncoding;t.anisotropy=8;
  if(o.rep){t.wrapS=t.wrapT=T3.RepeatWrapping;t.repeat.set(o.rep[0],o.rep[1]);}t.cv=cv;t.g=g;return t;}
// мягкий световой «шар» (лампа, окно, фары)
let GLOWT=null;function glowTex(){if(GLOWT)return GLOWT;GLOWT=ctex(128,128,(g)=>{const r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.2,'rgba(255,255,255,.55)');r.addColorStop(.55,'rgba(255,255,255,.12)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128);});return GLOWT;}
function glow3(par,x,y,z,s,col,a=1){const sp=new T3.Sprite(new T3.SpriteMaterial({map:glowTex(),color:col,transparent:true,opacity:a,blending:T3.AdditiveBlending,depthWrite:false,fog:false}));sp.position.set(x,y,z);sp.scale.set(s,s,1);par.add(sp);return sp;}
// луч света — открытый конус, ярче у источника
let BEAMT=null;function beamTex(){if(BEAMT)return BEAMT;BEAMT=ctex(8,256,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'rgba(255,255,255,.0)');l.addColorStop(.04,'rgba(255,255,255,.9)');l.addColorStop(.4,'rgba(255,255,255,.35)');l.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=l;g.fillRect(0,0,w,h);});return BEAMT;}
function beam3(par,len,r0,r1,col,a){const ge=new T3.CylinderGeometry(r0,r1,len,24,1,true);ge.translate(0,-len/2,0);
  const me=new T3.Mesh(ge,new T3.MeshBasicMaterial({map:beamTex(),color:col,transparent:true,opacity:a,blending:T3.AdditiveBlending,depthWrite:false,side:T3.DoubleSide,fog:false}));par.add(me);return me;}
// пятно-тень под ногами
let SHT=null;function shTex(){if(SHT)return SHT;SHT=ctex(128,128,(g)=>{const r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(0,0,0,.75)');r.addColorStop(.6,'rgba(0,0,0,.3)');r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,128,128);});return SHT;}
function blob3(par,x,z,w,d,a=.7,y=.004){const me=new T3.Mesh(new T3.PlaneGeometry(w,d),new T3.MeshBasicMaterial({map:shTex(),transparent:true,opacity:a,depthWrite:false}));me.rotation.x=-Math.PI/2;me.position.set(x,y,z);par.add(me);return me;}
// частицы (пыль в свете, дождь, снег): box [x0,x1,y0,y1,z0,z1]
function dust3(par,n,box,col,size,a=.6){const ge=new T3.BufferGeometry();const P=new Float32Array(n*3);ge.setAttribute('position',new T3.BufferAttribute(P,3));
  const pt=new T3.Points(ge,new T3.PointsMaterial({color:col,size,transparent:true,opacity:a,blending:T3.AdditiveBlending,depthWrite:false,map:glowTex(),sizeAttenuation:true}));pt.frustumCulled=false;par.add(pt);
  pt.userData={n,box,move(t,vy=-.05,sw=.15){const [x0,x1,y0,y1,z0,z1]=box,H=y1-y0;for(let i=0;i<n;i++){P[i*3]=x0+hs3(i)*(x1-x0)+Math.sin(t*.7+i)*sw;P[i*3+1]=y0+(((hs3(i*3)*H+t*vy*(.5+hs3(i*5)))%H)+H)%H;P[i*3+2]=z0+hs3(i*7)*(z1-z0)+Math.cos(t*.5+i)*sw;}ge.attributes.position.needsUpdate=true;}};return pt;}
// окна дома: текстура фасада с горящими окнами
function facadeTex(w,h,o={}){return ctex(w,h,(g)=>{g.fillStyle=o.wall||'#2a2a30';g.fillRect(0,0,w,h);
  const cw=o.cw||32,ch=o.ch||44,ww=o.ww||16,wh=o.wh||24;for(let y=o.top||20;y<h-ch*.6;y+=ch)for(let x=(o.left||10);x<w-ww;x+=cw){const k=hs3(x*7.1+y*3.3+(o.seed||0));
    g.fillStyle=k>(o.lit||.62)?(k>.93?'#ffe7b0':k>.8?'#ffc87a':'#9ab8e8'):'#121418';g.fillRect(x,y,ww,wh);if(o.frame){g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x+ww/2-1,y,2,wh);}}
  if(o.post)o.post(g,w,h);});}
function skyTex(stops){return ctex(16,512,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);for(const s of stops)l.addColorStop(s[0],s[1]);g.fillStyle=l;g.fillRect(0,0,w,h);});}
function newSet(name,o={}){const S=new T3.Scene();S.background=new T3.Color(o.bg||'#0a0a10');if(o.fog)S.fog=new T3.FogExp2(o.fog,o.fd||.03);const set={name,S,people:[],t:0,ex:o.ex};D32.sets[name]=set;return set;}

/* ---------- люди: цвета героев ---------- */
const HERO={max:{h:1.80},boss:{h:1.80,w:1.16},misha:{h:1.80},vadim:{h:1.82},col1:{h:1.76},col2:{h:1.78},col3:{h:1.74}};
function heroCol(name){const C0=DUH32.C0,p=(typeof P31!=='undefined'&&P31[name])||{},o={};for(const k in C0)o[k]=C0[k];for(const k in p)o[k]=p[k];if(PFIX[name])Object.assign(o,PFIX[name]);return o;}
// правки разбора: у Миши белый костюм без чёрного треугольника (брюки белые), рубашка тёмная — отделяется от пиджака
const PFIX={misha:{pants:['#ece8e0','#c8c2b6'],shirt:['#2a2c33','#1a1b20'],tie:['#2a2c33','#1a1b20']}};

/* ---------- A: принятый Макс — карточкой ---------- */
// своя копия duh8 без нарисованной тени-эллипса (тень даёт сам 3D-мир)
const DUH32={f:null,fb:null,C0:null};
DUH32.ready=(async()=>{const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  const body=s=>{let b=s.slice(s.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));return b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'').replace("ell(0, -.02, .95, .1, 'rgba(0,0,0,.35)');",'');};
  const RET=';return {standFront,walker,sitSide,headFront,headSide,halfBody,C,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m}};';
  let b=body(src);DUH32.f=new Function('W','H','let G;'+b+RET)(W,H);DUH32.C0=JSON.parse(JSON.stringify(DUH32.f.C));
  const i0=b.indexOf('    // волосы — шапка на всём черепе'),i1=b.indexOf('  function sideNeck(');
  const BALD=`    const SK=[[.355,.53,true],[.40,.66],[.418,.82],[.38,.97],[.22,1.06],[0,1.08],[-.22,1.06],[-.38,.97],[-.418,.82],[-.40,.66],[-.355,.53,true],[-.34,.62],[-.2,.66],[0,.67],[.2,.66],[.34,.62]];
    RIMOK = { x0: .3, y1: 1.2 }; cel(SK, C.skin, .04, .02); RIMOK = false;
    fill([[-.2,.98],[-.06,1.045],[.05,1.04],[-.13,.95]], 'rgba(255,255,255,.22)');
  }
`;if(i0>0&&i1>0){const bb=b.slice(0,i0)+BALD+b.slice(i1);DUH32.fb=new Function('W','H','let G;'+bb+RET)(W,H);}})();
// рисует героя в холст: ноги в (x,y), рост h пикселей
function duhDraw(g,name,x,y,h,pose){const p=(typeof P31!=='undefined'&&P31[name])||{},bald=p.bald&&DUH32.fb,D=bald?DUH32.fb:DUH32.f;D.setG(g);D.mode('cel');
  const C=D.C,C0=DUH32.C0,hc=heroCol(name);for(const k in C0)C[k]=JSON.parse(JSON.stringify(hc[k]!==undefined?hc[k]:C0[k]));
  const S=h/7.5;g.save();g.translate(x,y);g.scale(p.w||1,1);g.translate(-x,-y);D.pos(x,y,S);if(pose==='sit'&&D.sitSide)D.sitSide();else D.standFront();g.restore();}
const CARDS={};
// свои PNG (например, из Gemini): dl32png/<герой>.png — человек во весь рост на прозрачном фоне, ноги у нижнего края; заменяет картонку из duh8
D32.png={};async function d32png(){for(const n of Object.keys(HERO)){try{const r=await fetch('dl32png/'+n+'.png',{method:'HEAD'});if(r.ok)D32.png[n]=await loadImg('dl32png/'+n+'.png');}catch(e){}}}
function cardTex(name,pose='stand'){const k=name+'|'+pose;if(CARDS[k])return CARDS[k];const cw=720,ch=1200,feet=1150,hp=1040;
  const im=D32.png[name];if(im&&pose==='stand'){const s=Math.min(cw/im.width,(feet-20)/im.height),w=im.width*s,h=im.height*s;const t=ctex(cw,ch,(g)=>g.drawImage(im,(cw-w)/2,feet-h,w,h));CARDS[k]={t,cw,ch,feet,hp:h};return CARDS[k];}
  const t=ctex(cw,ch,(g)=>duhDraw(g,name,cw/2,feet,hp,pose));t.encoding=T3.sRGBEncoding;CARDS[k]={t,cw,ch,feet,hp};return CARDS[k];}
function personA(par,name,o={}){const c=cardTex(name,o.pose),hm=(HERO[name]||{h:1.8}).h,k=hm/c.hp,w=c.cw*k,h=c.ch*k;
  const ge=new T3.PlaneGeometry(w,h);ge.translate(0,(c.ch/2-(c.ch-c.feet))*k,0);
  const m=new T3.MeshStandardMaterial({map:c.t,alphaTest:.5,side:T3.DoubleSide,roughness:.95,metalness:0,emissive:'#ffffff',emissiveMap:c.t,emissiveIntensity:o.em===undefined?.22:o.em});
  const me=new T3.Mesh(ge,m);me.castShadow=true;me.receiveShadow=false;
  me.customDepthMaterial=new T3.MeshDepthMaterial({depthPacking:T3.RGBADepthPacking,map:c.t,alphaTest:.5});
  const G=new T3.Group();G.add(me);G.position.set(o.x||0,o.y||0,o.z||0);par.add(G);if(o.blob!==false&&o.ba!==0)blob3(par,o.x||0,o.z||0,.9,.55,o.ba===undefined?.55:o.ba,(o.y||0)+.004);
  const P={G,me,name,o,upd(t,cam){const ph=hs3((o.x||0)*13+(o.z||0)*7)*6;me.scale.set(o.flip?-1:1,1+.006*Math.sin(t*2.1+ph),1);
    if(o.face!==false){const dx=cam.position.x-G.position.x,dz=cam.position.z-G.position.z;G.rotation.y=Math.atan2(dx,dz)+(o.yaw||0);}else if(o.ry!==undefined)G.rotation.y=o.ry;
    if(o.anim)o.anim(P,t);}};return P;}

/* ---------- B: безликий низкополигональный человек ---------- */
function lpMat(c,o={}){return new T3.MeshStandardMaterial(Object.assign({color:c,roughness:.72,metalness:.02,flatShading:true},o));}
function segG(r1,r2,len,n=6,sz=1){const g=new T3.CylinderGeometry(r1,r2,len,n,1);g.translate(0,-len/2,0);g.scale(1,1,sz);return g;}
function lpHead(hc,bald){// голова: яйцо из граней, подбородок уже, волосы — гранями той же формы (стрижка без «шапки»)
  const g=new T3.IcosahedronGeometry(.12,2);const P=g.attributes.position;
  for(let i=0;i<P.count;i++){let x=P.getX(i),y=P.getY(i),z=P.getZ(i);const k=y<0?1+y*2.2:1;x*=.8*k;z*=.92*(y<0?1+y*.9:1);if(z>0&&y<.02)z*=1.04;P.setXYZ(i,x,y*1.02,z);}
  const C=[],sk=new T3.Color(hc.skin[0]),hr=new T3.Color(hc.hair[0]);
  for(let i=0;i<P.count;i+=3){const cx=(P.getX(i)+P.getX(i+1)+P.getX(i+2))/3,cy=(P.getY(i)+P.getY(i+1)+P.getY(i+2))/3,cz=(P.getZ(i)+P.getZ(i+1)+P.getZ(i+2))/3;
    const hair=!bald&&(cy>.075||(cy>.035&&cz<.055)||(cy>-.02&&cz<-.04)||(cy>-.045&&cz<-.075&&Math.abs(cx)<.07));
    const eye=cz>.06&&cy>-.012&&cy<.032&&Math.abs(cx)>.012&&Math.abs(cx)<.062,mouth=cz>.075&&cy>-.068&&cy<-.045&&Math.abs(cx)<.032,brow=cz>.07&&cy>=.032&&cy<.05&&Math.abs(cx)<.07;
    let c=hair?hr:sk;if(!hair&&(eye||mouth))c=sk.clone().multiplyScalar(eye?.55:.68);else if(!hair&&brow&&!bald)c=hr.clone().lerp(sk,.35);for(let j=0;j<3;j++)C.push(c.r,c.g,c.b);}
  g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.computeVertexNormals();return g;}
function lathe(prof,n=10){return new T3.LatheGeometry(prof.map(([r,y])=>new T3.Vector2(r,y)),n);}
function personB(par,name,o={}){const hc=heroCol(name),H=(HERO[name]||{h:1.8}).h,sc=H/1.8,wd=(HERO[name]||{}).w||1;
  const suit=lpMat(hc.suit[0]),pants=lpMat(hc.pants[0]),shirt=lpMat(hc.shirt[0]),tie=lpMat(hc.tie[0]),skin=lpMat(hc.skin[0],{roughness:.55}),shoe=lpMat('#141110',{roughness:.35});
  const bald=(typeof P31!=='undefined'&&P31[name]&&P31[name].bald);
  const root=new T3.Group(),J={};root.position.set(o.x||0,o.y||0,o.z||0);root.scale.set(sc*wd,sc,sc*(wd>1?1.1:1));par.add(root);
  const mesh=(p,geo,m,x=0,y=0,z=0)=>{const me=new T3.Mesh(geo,m);me.position.set(x,y,z);me.castShadow=true;me.receiveShadow=true;p.add(me);return me;};
  const grp=(p,x,y,z,n)=>{const g=new T3.Group();g.position.set(x,y,z);p.add(g);if(n)J[n]=g;return g;};
  const hip=grp(root,0,.95,0,'hip'),spine=grp(hip,0,0,0,'spine');
  // пиджак: силуэт по профилю (пояс уже, грудь и плечи шире), сечение — эллипс
  const tor=lathe([[.0,-.2],[.19,-.2],[.182,-.06],[.168,.06],[.18,.2],[.2,.34],[.212,.44],[.205,.5],[.15,.545],[.07,.56],[0,.56]],12);tor.scale(1,1,.6);mesh(spine,tor,suit);
  const vee=new T3.BufferGeometry();vee.setAttribute('position',new T3.Float32BufferAttribute([-.075,.54,0,.075,.54,0,0,.27,0],3));vee.computeVertexNormals();mesh(spine,vee,shirt,0,0,.118);
  if(!o.notie)mesh(spine,new T3.BoxGeometry(.034,.22,.01),tie,0,.395,.121);
  const lap=new T3.BufferGeometry();lap.setAttribute('position',new T3.Float32BufferAttribute([-.075,.54,0,-.12,.5,0,-.008,.255,0, .075,.54,0,.008,.255,0,.12,.5,0],3));lap.computeVertexNormals();mesh(spine,lap,lpMat(hc.lapel?hc.lapel[0]:hc.suit[0]),0,0,.12);
  mesh(spine,new T3.BoxGeometry(.012,.012,.006),lpMat('#0d0d10'),0,.23,.121);
  const neck=grp(spine,0,.54,0,'neck');mesh(neck,new T3.CylinderGeometry(.052,.058,.09,8).translate(0,.04,0),skin);mesh(neck,new T3.CylinderGeometry(.064,.07,.05,10,1,true).translate(0,.015,0),shirt);
  const head=grp(neck,0,.065,0,'head');const hm=new T3.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.6});mesh(head,lpHead(hc,bald),hm,0,.115,.01);
  const nose=new T3.ConeGeometry(.017,.05,4);nose.rotateX(Math.PI/2);nose.scale(1,1.15,1);mesh(head,nose,skin,0,.112,.128);
  const ear=new T3.IcosahedronGeometry(.022,0);ear.scale(.5,1,.8);mesh(head,ear,skin,-.098,.105,-.005);mesh(head,ear,skin,.098,.105,-.005);
  const arm=s=>{const sh=grp(spine,s*.19,.485,0,'sh'+s);mesh(sh,new T3.IcosahedronGeometry(.062,1).scale(1,.9,.85),suit);
    const ua=grp(sh,0,0,0,'ua'+s);mesh(ua,segG(.062,.05,.31,8),suit);const el=grp(ua,0,-.31,0,'fa'+s);mesh(el,new T3.IcosahedronGeometry(.05,1),suit);mesh(el,segG(.05,.042,.26,8),suit);
    mesh(el,segG(.044,.044,.022,8).translate(0,-.255,0),shirt);const ha=grp(el,0,-.27,0,'ha'+s);
    const hb=lathe([[.0,0],[.03,-.005],[.04,-.04],[.04,-.11],[.03,-.16],[0,-.17]],6);hb.scale(1,1,.48);mesh(ha,hb,skin);
    const th=new T3.IcosahedronGeometry(.017,0);th.scale(1,1.6,1);mesh(ha,th,skin,-s*.032,-.06,.015);};
  arm(-1);arm(1);
  const leg=s=>{const th=grp(hip,s*.093,-.02,0,'th'+s);mesh(th,segG(.088,.066,.46,8),pants);const kn=grp(th,0,-.46,0,'kn'+s);mesh(kn,new T3.IcosahedronGeometry(.064,1),pants);mesh(kn,segG(.064,.054,.44,8),pants);
    const ft=grp(kn,0,-.44,0,'ft'+s);const fb=lathe([[0,0],[.045,-.005],[.05,-.04],[.048,-.07],[0,-.07]],8);fb.scale(1,1,2.6);fb.translate(0,0,.055);mesh(ft,fb,shoe);};
  leg(-1);leg(1);
  if(o.prop==='glass'){const gl=new T3.Mesh(new T3.CylinderGeometry(.036,.031,.095,12),new T3.MeshStandardMaterial({color:'#cfe0f0',roughness:.05,metalness:.1,transparent:true,opacity:.5}));gl.position.set(.01,-.13,.045);J['ha1'].add(gl);
    const wh=new T3.Mesh(new T3.CylinderGeometry(.032,.028,.04,12),M3('#c0701e',{roughness:.2,emissive:'#5a2a08'}));wh.position.set(.01,-.155,.045);J['ha1'].add(wh);}
  if(o.ba!==0)blob3(par,o.x||0,o.z||0,.95,.6,o.ba===undefined?.5:o.ba,(o.y||0)+.004);
  const P={G:root,J,name,o,upd(t,cam){pose3(P,o.pose||'stand',t);
    if(o.face!==false){const dx=cam.position.x-root.position.x,dz=cam.position.z-root.position.z;const a=Math.atan2(dx,dz);root.rotation.y=o.ry!==undefined?o.ry:a*(o.turn===undefined?1:o.turn);
      J.head.rotation.y=Math.max(-.5,Math.min(.5,(a-root.rotation.y)));}else root.rotation.y=o.ry||0;
    if(o.anim)o.anim(P,t);}};return P;}
// позы: stand · pockets (руки в карманах) · crossed (скрестил) · call (зовёт ладонью) · glass (держит стакан) · sit
function pose3(P,name,t){const J=P.J,ph=hs3((P.o.x||0)*9+(P.o.z||0)*5)*6,br=Math.sin(t*2.1+ph);
  const set=(n,x=0,y=0,z=0)=>{if(J[n])J[n].rotation.set(x,y,z);};
  for(const n in J)J[n].rotation.set(0,0,0);
  J.spine.rotation.x=-.02+.012*br;J.neck.rotation.x=.04;J.head.rotation.x=-.03+.01*Math.sin(t*1.3+ph);
  set('th-1',0,0,.035);set('th1',0,0,-.035);set('kn-1',.02);set('kn1',.02);set('ft-1',0,-.12,-.035);set('ft1',0,.12,.035);
  if(name==='stand'){set('ua-1',.05,0,-.12-.01*br);set('ua1',.05,0,.12+.01*br);set('fa-1',-.22);set('fa1',-.22);set('ha-1',0,.3);set('ha1',0,-.3);}
  if(name==='pockets'){set('ua-1',.32,0,-.3);set('ua1',.32,0,.3);set('fa-1',-.95,.2,.32);set('fa1',-.95,-.2,-.32);set('ha-1',-.2);set('ha1',-.2);}
  if(name==='crossed'){set('ua-1',-.42,0,-.2);set('ua1',-.46,0,.22);set('fa-1',-1.65,-.9,.25);set('fa1',-1.55,.95,-.25);set('ha-1',0,0,-.4);set('ha1',0,0,.4);J.spine.rotation.x=-.06;}
  if(name==='call'){const k=Math.max(0,Math.sin(t*6.5));set('ua-1',.05,0,-.12);set('fa-1',-.22);set('ua1',-.95,.15,.16);set('fa1',-.55-k*.35,0,0);set('ha1',-.35-k*.5,0,0);J.spine.rotation.y=-.08;J.spine.rotation.x=-.06;}
  if(name==='glass'){set('ua-1',.05,0,-.12);set('fa-1',-.25);set('ua1',-.18,.0,.22);set('fa1',-1.75,.35,0);set('ha1',.3,.2,0);}
  if(name==='desk'){set('ua-1',-.55,0,-.14);set('ua1',-.55,0,.14);set('fa-1',-.75);set('fa1',-.75);set('ha-1',.9);set('ha1',.9);J.spine.rotation.x=.32;J.neck.rotation.x=-.25;}
  if(name==='sit'){J.hip.position.y=.56;set('th-1',-1.5,0,.05);set('th1',-1.5,0,-.05);set('kn-1',1.5);set('kn1',1.5);set('ua-1',-.3,0,-.1);set('ua1',-.3,0,.1);set('fa-1',-.9);set('fa1',-.9);}
  else J.hip.position.y=.95;}
function person(par,name,o){return D32.style==='B'?personB(par,name,o):personA(par,name,o);}
