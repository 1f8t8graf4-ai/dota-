"use strict";
/* dl32s — места dl32, каждое — своя сцена three.js. Метры, y — вверх.
   meet — переговорная в башне Сити (утро) · boss — кабинет шефа (вечер) · village — посёлок «Рай миллионеров» (закат, пролёт)
   club — стройка клуба Миши (ночь) · vip — VIP и бар клуба · stage — три луча «все хотят» · tver — Тверская ночью */
function floor3(S,w,d,col,o={}){const mo=Object.assign({roughness:.4},o);delete mo.x;delete mo.y;delete mo.z;const m=add3(S,new T3.PlaneGeometry(w,d),M3(col,mo),o.x||0,o.y||0,o.z||0,{rx:-Math.PI/2,cs:false});return m;}
// башни Сити за окном: настоящие объёмы с фасадами
function cityTowers(S,o){const g=new T3.Group();S.add(g);const day=o.day,fg=o.fog!==false;
  const T=[[-40,-60,9,9,150,'flat'],[-22,-48,8,8,120,'spire'],[-6,-75,10,10,190,'twist'],[10,-55,8,12,165,'flat'],[26,-66,9,9,205,'tri'],[42,-50,7,7,110,'flat'],[60,-80,12,12,240,'two'],[-62,-85,10,10,175,'gold'],[80,-70,9,9,130,'flat'],[-82,-60,8,8,95,'flat']];
  T.forEach(([x,z,w,d,h,k],i)=>{const tex=facadeTex(256,1024,{wall:day?'#5a7090':'#151a26',lit:day?.97:.55,cw:16,ch:22,ww:12,wh:16,top:8,left:4,seed:i*31,post:day?(gg,ww,hh)=>{const l=gg.createLinearGradient(0,0,ww,0);l.addColorStop(0,'rgba(220,235,255,.35)');l.addColorStop(.5,'rgba(120,150,190,0)');l.addColorStop(1,'rgba(40,60,90,.3)');gg.fillStyle=l;gg.fillRect(0,0,ww,hh);}:null});
    tex.wrapS=tex.wrapT=T3.RepeatWrapping;tex.repeat.set(w/8,h/50);
    const mat=new T3.MeshStandardMaterial({map:tex,emissive:'#ffffff',emissiveMap:tex,emissiveIntensity:day?.12:.9,roughness:day?.25:.6,metalness:day?.5:.1,color:k==='gold'?'#d8b878':'#ffffff',fog:fg});
    const b=new T3.Mesh(new T3.BoxGeometry(w,h,d),mat);b.position.set(x,h/2-60,z);if(k==='twist')b.rotation.y=.35;g.add(b);
    if(k==='spire'){const s=new T3.Mesh(new T3.ConeGeometry(2,30,4),mat);s.position.set(x,h-60+15,z);g.add(s);}
    if(k==='tri'){const s=new T3.Mesh(new T3.ConeGeometry(w*.75,40,3),mat);s.position.set(x,h-60+20,z);g.add(s);glow3(g,x,h-60+40,z,6,'#ff3030',.9);}
    if(k==='two'){const s=new T3.Mesh(new T3.BoxGeometry(w*.8,h*.8,d*.8),mat);s.position.set(x+w*1.2,h*.4-60,z+4);g.add(s);}
    if(!day)glow3(g,x,h-58,z,3,'#ff3030',.8);});
  return g;}
function windowWall(S,z,x0,x1,y1,col){for(let x=x0;x<=x1+.01;x+=1.25)bx(S,.06,y1,.1,M3(col,{roughness:.4,metalness:.5}),x,y1/2,z,{rs:false});bx(S,x1-x0,.08,.12,M3(col,{metalness:.5,roughness:.4}),(x0+x1)/2,y1,z);bx(S,x1-x0,.08,.12,M3(col,{metalness:.5,roughness:.4}),(x0+x1)/2,.04,z);
  const gl=new T3.Mesh(new T3.PlaneGeometry(x1-x0,y1),new T3.MeshStandardMaterial({color:'#9fb8d0',transparent:true,opacity:.07,roughness:.05,metalness:.9,depthWrite:false}));gl.position.set((x0+x1)/2,y1/2,z);S.add(gl);}
function chair3(S,x,z,ry,col){const g=new T3.Group();g.position.set(x,0,z);g.rotation.y=ry;S.add(g);const m=M3(col,{roughness:.55}),k=M3('#202226',{metalness:.6,roughness:.35});
  const add=(geo,mm,px,py,pz,rx=0)=>{const me=new T3.Mesh(geo,mm);me.position.set(px,py,pz);me.rotation.x=rx;me.castShadow=true;me.receiveShadow=true;g.add(me);};
  add(new T3.RoundedBoxGeometry(.5,.08,.48,2,.03),m,0,.48,0);add(new T3.RoundedBoxGeometry(.48,.56,.07,2,.03),m,0,.82,-.22,-.12);add(new T3.CylinderGeometry(.03,.03,.4,8),k,0,.25,0);
  for(let i=0;i<5;i++){const a=i/5*TAU;add(new T3.BoxGeometry(.04,.03,.3),k,Math.sin(a)*.14,.04,Math.cos(a)*.14);g.children[g.children.length-1].rotation.y=a;}return g;}

/* ---------- переговорная (утро) ---------- */
function buildMeet(){const set=newSet('meet',{bg:'#c8d6e6',fog:'#b8c8dc',fd:.006,ex:1.0});const S=set.S;
  const sky=new T3.Mesh(new T3.SphereGeometry(300,24,12),new T3.MeshBasicMaterial({map:skyTex([[0,'#5a88c0'],[.38,'#a8c4e0'],[.5,'#f2dcc0'],[.56,'#c8b8b0'],[1,'#6a6a70']]),side:T3.BackSide,fog:false}));S.add(sky);
  cityTowers(S,{day:1});
  floor3(S,7.2,12,'#57524c',{z:-1.5,roughness:.35});
  const wall=M3('#6a6e76',{roughness:.7});bx(S,.15,3.2,12,wall,-3.6,1.6,-1.5);bx(S,.15,3.2,12,wall,3.6,1.6,-1.5);bx(S,7.2,3.2,.15,wall,0,1.6,4.5);
  bx(S,7.4,.12,12,M3('#c8ccd4'),0,3.26,-1.5,{cs:false});
  for(const x of [-1.2,1.2]){const s=add3(S,new T3.BoxGeometry(.12,.03,6),MB('#f4f6ff'),x,3.18,-1.5,{cs:false});glow3(S,x,3.1,-1.5,1.2,'#e8f0ff',.25);}
  windowWall(S,-7.5,-3.6,3.6,3.2,'#34383f');
  // стол
  const top=M3('#5a3a26',{roughness:.5,metalness:.02});bx(S,1.4,.05,5.2,top,0,.75,-.9);for(const [x,z] of [[-.55,1.4],[.55,1.4],[-.55,-3.2],[.55,-3.2]])bx(S,.06,.73,.06,M3('#202226',{metalness:.6,roughness:.3}),x,.365,z);
  for(let i=0;i<5;i++){chair3(S,-1.05,1.0-i*1.0,Math.PI/2+.08,'#3a3e48');chair3(S,1.05,1.0-i*1.0,-Math.PI/2-.08,'#3a3e48');}
  // ноутбуки и бумаги на столе
  const lapM=M3('#9ca2ac',{metalness:.7,roughness:.3});[[-.38,-1.6,.25],[.36,-2.4,-.2]].forEach(([x,z,r])=>{const g=new T3.Group();g.position.set(x,.775,z);g.rotation.y=r+Math.PI;S.add(g);
    const b=new T3.Mesh(new T3.BoxGeometry(.32,.015,.22),lapM);b.castShadow=true;g.add(b);const sc=new T3.Mesh(new T3.BoxGeometry(.32,.21,.01),lapM);sc.position.set(0,.105,-.11);sc.rotation.x=-.25;sc.castShadow=true;g.add(sc);
    const sp=new T3.Mesh(new T3.PlaneGeometry(.29,.18),MB('#6a9ae0',{toneMapped:false}));sp.position.set(0,.105,-.104);sp.rotation.x=-.25;g.add(sp);});
  const pap=new T3.MeshStandardMaterial({map:contractTex(),roughness:.9});[[.2,-.4,.3],[-.3,-1.0,-.4],[.1,-2.9,.1]].forEach(([x,z,r])=>{const p=add3(S,new T3.PlaneGeometry(.21,.297),pap,x,.777,z,{rx:-Math.PI/2,cs:false});p.rotation.z=r;});
  // солнце из окна справа: длинные тени рам и стульев по столу
  const sun=new T3.DirectionalLight(0xffe2b8,3.2);sun.position.set(-6,7,-14);sun.target.position.set(0,0,0);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);const sc=sun.shadow.camera;sc.left=-7;sc.right=7;sc.top=7;sc.bottom=-7;sc.near=1;sc.far=40;sun.shadow.bias=-.0003;sun.shadow.normalBias=.02;S.add(sun,sun.target);
  S.add(new T3.HemisphereLight(0xbcd0ec,0x5a4838,2.6));const fill=new T3.PointLight(0xdfe8ff,30,12,2);fill.position.set(-1.6,3.0,3.4);S.add(fill);const f2=new T3.PointLight(0xffe8d0,18,9,2);f2.position.set(0,2.8,-2.5);S.add(f2);
  const bm=new T3.Group();bm.position.set(-2.2,3.2,-7.4);bm.rotation.set(-1.0,.0,.42);S.add(bm);[0,1.3,2.6,3.9].forEach((x,i)=>{const b=beam3(bm,9,.4,1.4,'#ffe6c0',.05);b.position.x=x;});
  set.dust=dust3(S,500,[-3,3,0,3,-6,3],'#fff2dc',.02,.5);
  // люди: «все вокруг» — двое у стола, один у окна (против света)
  set.people.push(person(S,'col1',{x:.98,z:-1.0,pose:'pockets'}),person(S,'col2',{x:-.98,z:-2.0,pose:'crossed'}),person(S,'col3',{x:.3,z:-4.1,pose:'stand'}));
  set.upd=(t)=>{set.dust.userData.move(t,-.03,.2);};return set;}

/* ---------- кабинет шефа (вечер) ---------- */
function buildBoss(){const set=newSet('boss',{bg:'#1a1424',fog:'#2a1e30',fd:.008,ex:1.05});const S=set.S;
  const sky=new T3.Mesh(new T3.SphereGeometry(300,24,12),new T3.MeshBasicMaterial({map:skyTex([[0,'#0e1230'],[.35,'#2a2a58'],[.47,'#8a4a68'],[.52,'#f08a4a'],[.56,'#4a3040'],[1,'#120c14']]),side:T3.BackSide,fog:false}));S.add(sky);
  cityTowers(S,{day:0});
  floor3(S,7,8,'#1e1a17',{z:-.5,roughness:.3});const wall=M3('#2a2420',{roughness:.6});bx(S,.15,3.2,8,wall,-3.5,1.6,-.5);bx(S,7,3.2,.15,wall,0,1.6,3.4);bx(S,7.2,.12,8,M3('#191614'),0,3.26,-.5,{cs:false});
  windowWall(S,-4.5,-3.5,3.5,3.2,'#2a2c32');
  // стол, лампа, кресло
  const wood=M3('#3a2416',{roughness:.35});bx(S,2.2,.06,1.0,wood,0,.76,-1.5);bx(S,.08,.73,.9,wood,-1.0,.365,-1.5);bx(S,.08,.73,.9,wood,1.0,.365,-1.5);bx(S,2.0,.5,.04,wood,0,.5,-1.95);
  const lea=M3('#2a1812',{roughness:.45});const ch=new T3.Group();ch.position.set(.1,0,-2.45);S.add(ch);[[.62,.12,.6,0,.5,0],[.64,.95,.14,0,1.05,-.28],[.1,.3,.55,-.34,.66,0],[.1,.3,.55,.34,.66,0]].forEach(([w,h,d,x,y,z])=>{const m=new T3.Mesh(new T3.RoundedBoxGeometry(w,h,d,3,.04),lea);m.position.set(x,y,z);m.castShadow=true;ch.add(m);});
  const lamp=new T3.Group();lamp.position.set(-.8,.79,-1.75);S.add(lamp);const brass=M3('#b08a4a',{metalness:.85,roughness:.3});
  lamp.add(Object.assign(new T3.Mesh(new T3.CylinderGeometry(.08,.09,.02,16),brass),{castShadow:true}));const pole=new T3.Mesh(new T3.CylinderGeometry(.01,.01,.42,8),brass);pole.position.y=.21;lamp.add(pole);
  const shade=new T3.Mesh(new T3.ConeGeometry(.14,.16,20,1,true),M3('#1e4a2a',{side:T3.DoubleSide,roughness:.5}));shade.position.y=.46;lamp.add(shade);glow3(lamp,0,.4,0,.25,'#ffcf8a',.4);
  const L=new T3.SpotLight(0xffc27a,11,6,1.0,.7,2);L.position.set(-.8,1.18,-1.75);L.target.position.set(-.1,.76,-1.25);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0004;L.shadow.camera.near=.05;S.add(L,L.target);
  const dusk=new T3.DirectionalLight(0xff9a6a,1.4);dusk.position.set(4,3,-12);S.add(dusk);const rim=new T3.DirectionalLight(0x7a6aff,1.0);rim.position.set(-5,4,-10);S.add(rim);S.add(new T3.HemisphereLight(0x8a7aaa,0x3a2a1a,1.5));
  const key=new T3.PointLight(0xffd0a0,26,9,2);key.position.set(.8,2.2,1.6);S.add(key);
  // на столе: договор с ручкой, календарь, телефон, стакан
  set.doc=contract3(S,.12,.792,-1.22,.06);set.cal=calendar3(S,.72,.79,-1.5,-.4,[{d:14,w:'суббота'},{d:15,w:'воскресенье'},{d:16,w:'понедельник'},{d:17,w:'вторник'},{d:18,w:'среда'},{d:19,w:'четверг'},{big:1,m:'ДЕНЬ X'}]);
  set.ph=phone3(S,-.42,.795,-1.18,{ry:.25,draw:phoneLock});
  const gls=new T3.Mesh(new T3.CylinderGeometry(.04,.034,.09,16),new T3.MeshStandardMaterial({color:'#d8e4f0',transparent:true,opacity:.45,roughness:.05,metalness:.2}));gls.position.set(-.55,.835,-1.55);S.add(gls);
  const wh=new T3.Mesh(new T3.CylinderGeometry(.036,.031,.035,16),M3('#b8681a',{roughness:.15,emissive:'#4a2006'}));wh.position.set(-.55,.808,-1.55);S.add(wh);
  set.people.push(person(S,'boss',{x:-.15,z:-2.3,pose:'pockets'}));
  set.dust=dust3(S,260,[-2,2,.5,2.6,-3,1],'#ffd8a8',.016,.45);
  set.upd=(t)=>{set.dust.userData.move(t,-.02,.12);};return set;}
// экран телефона: блокировка и уведомления (без «чёлки», без года)
function phoneLock(g,w,h,t){const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'#1a2440');l.addColorStop(1,'#3a1a30');g.fillStyle=l;g.fillRect(0,0,w,h);g.textAlign='center';g.fillStyle='#fff';g.font='300 150px Man';g.fillText(PH_STATE.clock||'09:15',w/2,260);g.font='600 36px Man';g.fillText(PH_STATE.day||'понедельник, 16 апреля',w/2,320);
  const N=PH_STATE.notes||[];N.forEach((n,i)=>{const k=Math.max(0,Math.min(1,(n.k===undefined?1:n.k)));if(k<=0)return;const y=440+i*190+(1-k)*40;g.globalAlpha=k;g.fillStyle='rgba(255,255,255,.88)';rr(g,30,y,w-60,168,34);g.fill();
    g.fillStyle=n.c||'#d8343a';rr(g,58,y+30,64,64,16);g.fill();g.fillStyle='#fff';g.font='800 36px Man';g.fillText(n.a[0],90,y+75);g.textAlign='left';g.fillStyle='#111';g.font='800 36px Man';g.fillText(n.a,146,y+64);
    g.fillStyle='#8a8a90';g.font='600 26px Man';g.textAlign='right';g.fillText(n.when||'сейчас',w-60,y+62);g.textAlign='left';g.fillStyle='#2a2a30';g.font='500 32px Man';g.fillText(n.m,146,y+118);g.textAlign='center';g.globalAlpha=1;});}
const PH_STATE={};

/* ---------- посёлок «Рай миллионеров» (закат, пролёт) ---------- */
const cl3=v=>Math.max(0,Math.min(1,v));
function buildVillage(){const set=newSet('village',{bg:'#e8a070',fog:'#e9a87a',fd:.0021,ex:1.0});const S=set.S;
  const sky=new T3.Mesh(new T3.SphereGeometry(500,32,16),new T3.MeshBasicMaterial({map:skyTex([[0,'#24305a'],[.3,'#5a5a8a'],[.44,'#e88a5a'],[.5,'#ffd08a'],[.53,'#e9a87a'],[1,'#3a2a20']]),side:T3.BackSide,fog:false}));S.add(sky);
  const grass=ctex(512,512,(g,w,h)=>{g.fillStyle='#4a6a2c';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=hs3(i);g.fillStyle=`rgba(${60+v*50|0},${90+v*60|0},${30+v*20|0},.35)`;g.fillRect(hs3(i*3)*w,hs3(i*7)*h,2,2);}},{rep:[40,40]});
  add3(S,new T3.PlaneGeometry(800,800),new T3.MeshStandardMaterial({map:grass,roughness:.95}),0,0,0,{rx:-Math.PI/2,cs:false});
  // озеро — отражает небо
  const wt=ctex(256,256,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'#ffcf8a');l.addColorStop(.5,'#c87a6a');l.addColorStop(1,'#4a4a7a');g.fillStyle=l;g.fillRect(0,0,w,h);for(let i=0;i<60;i++){g.fillStyle='rgba(255,240,210,.25)';g.fillRect(hs3(i)*w,hs3(i*5)*h,10+hs3(i*9)*40,2);}});
  const lake=add3(S,new T3.CircleGeometry(20,48),new T3.MeshStandardMaterial({map:wt,emissive:'#ffffff',emissiveMap:wt,emissiveIntensity:.55,roughness:.1,metalness:.4}),0,.03,0,{rx:-Math.PI/2,cs:false});lake.scale.set(1.3,1,1);
  const sand=add3(S,new T3.RingGeometry(20,22.5,48),M3('#d8c09a'),0,.02,0,{rx:-Math.PI/2,cs:false});sand.scale.set(1.3,1,1);
  // кольцевая дорога и лучи к домам
  const road=M3('#3a3a40',{roughness:.7});const ring=add3(S,new T3.RingGeometry(34,38,64),road,0,.04,0,{rx:-Math.PI/2,cs:false});
  for(let i=0;i<8;i++){const a=i/8*TAU+.2;const r=add3(S,new T3.PlaneGeometry(3,26),road,Math.cos(a)*49,.045,Math.sin(a)*49,{rx:-Math.PI/2,cs:false});r.rotation.z=-a+Math.PI/2;}
  const ent=add3(S,new T3.PlaneGeometry(5,60),road,0,.045,66,{rx:-Math.PI/2,cs:false});
  // виллы: два этажа со сдвигом, плоские крыши с кромкой, большие окна (вечером зажигаются), терраса, бассейн с подсветкой
  set.win=[];const walls=['#efe8dc','#d9cbb4','#f4f0e8','#c9b89c','#e2dccf'];const edge=M3('#2a2624',{roughness:.5}),glassM=()=>new T3.MeshStandardMaterial({color:'#1a2230',roughness:.08,metalness:.6,emissive:'#ffb860',emissiveIntensity:0});
  for(let i=0;i<30;i++){const a=i/30*TAU+(i%2)*.05,r=i%2?47:58,x=Math.cos(a)*r,z=Math.sin(a)*r;if(z>40&&Math.abs(x)<10)continue;
    const g=new T3.Group();g.position.set(x,0,z);g.rotation.y=-a+Math.PI/2+(hs3(i)-.5)*.25;S.add(g);const wm=M3(walls[i%5],{roughness:.75});
    const w1=8+hs3(i*3)*3,d1=6+hs3(i*5)*2,h1=3.1,w2=w1*(.55+hs3(i*9)*.2),d2=d1*.9,sh=(hs3(i*11)-.5)*2;
    const b1=new T3.Mesh(new T3.BoxGeometry(w1,h1,d1),wm);b1.position.y=h1/2;b1.castShadow=b1.receiveShadow=true;g.add(b1);
    const b2=new T3.Mesh(new T3.BoxGeometry(w2,h1*.95,d2),wm);b2.position.set(sh,h1+h1*.475,-.4);b2.castShadow=b2.receiveShadow=true;g.add(b2);
    if(i%4===3){const rf=new T3.Mesh(new T3.ConeGeometry(Math.hypot(w2,d2)/2*1.05,1.8,4),M3('#3a3236'));rf.rotation.y=Math.PI/4;rf.scale.set(w2/Math.hypot(w2,d2)*1.45,1,d2/Math.hypot(w2,d2)*1.45);rf.position.set(sh,h1*1.95+.9,-.4);rf.castShadow=true;g.add(rf);}
    else{const e1=new T3.Mesh(new T3.BoxGeometry(w1+.3,.25,d1+.3),edge);e1.position.y=h1+.12;g.add(e1);const e2=new T3.Mesh(new T3.BoxGeometry(w2+.3,.25,d2+.3),edge);e2.position.set(sh,h1*1.95+.12,-.4);e2.castShadow=true;g.add(e2);}
    // окна: панорамные в первом этаже, ленточные во втором (к дороге и к озеру)
    for(const fz of [d1/2+.02,-d1/2-.02]){const gm=glassM();set.win.push(gm);const gw=new T3.Mesh(new T3.PlaneGeometry(w1*.62,h1*.62),gm);gw.position.set(-w1*.12,h1*.45,fz);if(fz<0)gw.rotation.y=Math.PI;g.add(gw);
      const gm2=glassM();set.win.push(gm2);const gw2=new T3.Mesh(new T3.PlaneGeometry(w2*.7,h1*.42),gm2);gw2.position.set(sh,h1*1.5,fz+(fz>0?-.4+(d1-d2)/2*0:0)-(fz>0?.4-(d1-d2)/2:-.4-(d1-d2)/2)*0);gw2.position.z=fz>0?d2/2-.4+.02:-d2/2-.4-.02;if(fz<0)gw2.rotation.y=Math.PI;g.add(gw2);}
    const pool=new T3.Mesh(new T3.PlaneGeometry(3,6),new T3.MeshStandardMaterial({color:'#2ad0f0',emissive:'#18b8e8',emissiveIntensity:.5,roughness:.05}));pool.rotation.x=-Math.PI/2;pool.position.set(w1/2+2.6,.07,.3);g.add(pool);set.win.push({pool:pool.material});
    const deck=new T3.Mesh(new T3.PlaneGeometry(4.8,7.6),M3('#b89a7a'));deck.rotation.x=-Math.PI/2;deck.position.set(w1/2+2.6,.05,.3);deck.receiveShadow=true;g.add(deck);
    const lawn=new T3.Mesh(new T3.PlaneGeometry(w1+9,d1+8),M3('#5a8a34',{roughness:.95}));lawn.rotation.x=-Math.PI/2;lawn.position.set(1.5,.03,0);lawn.receiveShadow=true;g.add(lawn);}
  // фонари вдоль кольца — зажигаются к концу пролёта
  set.road=[];for(let i=0;i<36;i++){const a=i/36*TAU;for(const r of [33.4,38.6]){const x=Math.cos(a)*r,z=Math.sin(a)*r;cy3(S,.06,.08,4.2,M3('#2a2a2e'),x,2.1,z,{seg:6,cs:false});set.road.push(glow3(S,x,4.3,z,2.2,'#ffcf8a',0));}}
  // деревья (много, одной пачкой)
  const tg=new T3.ConeGeometry(1.4,5,7);tg.translate(0,3.6,0);const trunk=new T3.CylinderGeometry(.18,.22,1.4,6);trunk.translate(0,.7,0);
  const IT=new T3.InstancedMesh(tg,M3('#2a4a26',{roughness:.9,flatShading:true}),340),IK=new T3.InstancedMesh(trunk,M3('#4a3424'),340);IT.castShadow=IK.castShadow=true;IT.receiveShadow=true;
  const mtx=new T3.Matrix4(),q=new T3.Quaternion(),sv=new T3.Vector3();let n=0;
  for(let i=0;n<340&&i<3000;i++){const a=hs3(i)*TAU,r=24+hs3(i*3)*120,x=Math.cos(a)*r,z=Math.sin(a)*r;if(r>32&&r<40)continue;if(Math.abs(x)<5&&z>38)continue;if(r>42&&r<62&&hs3(i*11)<.6)continue;
    const s=.7+hs3(i*7)*.8;sv.set(s,s*(.9+hs3(i*13)*.5),s);mtx.compose(new T3.Vector3(x,0,z),q,sv);IT.setMatrixAt(n,mtx);IK.setMatrixAt(n,mtx);n++;}
  IT.count=IK.count=n;S.add(IT,IK);
  const rg=new T3.IcosahedronGeometry(2.2,0);rg.translate(0,4.2,0);const IR=new T3.InstancedMesh(rg,M3('#3a5a2a',{roughness:.9,flatShading:true}),160),IR2=new T3.InstancedMesh(trunk,M3('#4a3424'),160);IR.castShadow=IR2.castShadow=true;let m2=0;
  for(let i=0;m2<160&&i<2000;i++){const a=hs3(i*17)*TAU,r=40+hs3(i*19)*26,x=Math.cos(a)*r,z=Math.sin(a)*r;if(Math.abs(x)<6&&z>38)continue;if(hs3(i*23)<.5)continue;const s2=.6+hs3(i*29)*.6;sv.set(s2,s2,s2);mtx.compose(new T3.Vector3(x,0,z),q,sv);IR.setMatrixAt(m2,mtx);IR2.setMatrixAt(m2,mtx);m2++;}
  IR.count=IR2.count=m2;S.add(IR,IR2);
  // въездная арка с вывеской
  const arch=new T3.Group();arch.position.set(0,0,62);S.add(arch);const stone=M3('#d8ccb4',{roughness:.6});bx(arch,1.2,7,1.2,stone,-4,3.5,0);bx(arch,1.2,7,1.2,stone,4,3.5,0);bx(arch,9.6,1.4,1.4,stone,0,7.4,0);
  const sg=ctex(1024,160,(g,w,h)=>{g.fillStyle='#1c1a18';g.fillRect(0,0,w,h);g.fillStyle='#e8c070';g.font='800 92px Mont';g.textAlign='center';g.textBaseline='middle';g.fillText('РАЙ МИЛЛИОНЕРОВ',w/2,h/2+4);});
  const sgm=add3(arch,new T3.PlaneGeometry(9,1.3),new T3.MeshStandardMaterial({map:sg,emissive:'#ffffff',emissiveMap:sg,emissiveIntensity:.8}),0,7.4,.72,{cs:false});
  glow3(arch,-4,7.3,.8,3,'#ffcf8a',.7);glow3(arch,4,7.3,.8,3,'#ffcf8a',.7);
  // машины по кольцу — фары
  set.cars=[];for(let i=0;i<5;i++){const c=new T3.Group();S.add(c);const b=new T3.Mesh(new T3.BoxGeometry(1.8,1.1,4.2),M3(['#1a1a20','#e8e8ec','#2a3a5a','#5a1a1a','#1a1a20'][i],{roughness:.3,metalness:.6}));b.position.y=.7;b.castShadow=true;c.add(b);
    const f1=glow3(c,-.6,.7,2.2,1.6,'#fff2d8',.9),f2=glow3(c,.6,.7,2.2,1.6,'#fff2d8',.9);glow3(c,-.6,.7,-2.2,1.1,'#ff3020',.7);glow3(c,.6,.7,-2.2,1.1,'#ff3020',.7);set.cars.push({c,ph:i/5,dir:i%2?1:-1,r:i%2?35:37});}
  // птицы
  set.birds=[];const bg=new T3.BufferGeometry();bg.setAttribute('position',new T3.Float32BufferAttribute([-.8,0,0,0,0,.1,0,0,.1,.8,0,0],3));
  for(let i=0;i<9;i++){const b=new T3.LineSegments(bg.clone(),new T3.LineBasicMaterial({color:'#2a1a1a'}));S.add(b);set.birds.push(b);}
  const sun=new T3.DirectionalLight(0xffb070,3.4);sun.position.set(-120,38,-90);sun.target.position.set(0,0,10);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);const sc=sun.shadow.camera;sc.left=-80;sc.right=80;sc.top=80;sc.bottom=-80;sc.near=10;sc.far=400;sun.shadow.bias=-.0005;sun.shadow.normalBias=.4;S.add(sun,sun.target);
  S.add(new T3.HemisphereLight(0x8a90c8,0x4a3a20,.9));
  glow3(S,-300,90,-230,180,'#ffcf8a',.55);
  set.upd=(t,v)=>{const lit=set.lamps===undefined?.0:set.lamps;set.win.forEach((m,i)=>{const k=sm3(cl3((lit*1.7-hs3(i)*.7)*2));if(m.pool)m.pool.emissiveIntensity=.4+k*1.2;else m.emissiveIntensity=(hs3(i*5)>.2?2.2:.2)*k;});set.road.forEach((g,i)=>g.material.opacity=sm3(cl3((lit-.35-hs3(i)*.2)*3))*.85);
    set.cars.forEach(o=>{const a=(t*.09*o.dir+o.ph)*TAU;o.c.position.set(Math.cos(a)*o.r,0,Math.sin(a)*o.r);o.c.rotation.y=-a+(o.dir>0?0:Math.PI);});
    set.birds.forEach((b,i)=>{const p=b.geometry.attributes.position,f=Math.sin(t*9+i)*.5;p.setY(0,f);p.setY(3,f);p.needsUpdate=true;b.position.set(-30+i*4+t*6,34+Math.sin(i*2.1)*4+Math.sin(t+i)*.6,20+i*3-(i%3)*6);b.scale.setScalar(1.6);});};return set;}

/* ---------- стройка клуба Миши (ночь) — по dk1, без чужих моделей ---------- */
function concreteTex(){return ctex(512,512,(g,w,h)=>{g.fillStyle='#8a8580';g.fillRect(0,0,w,h);
  for(let i=0;i<5000;i++){const v=110+hs3(i)*60|0;g.fillStyle=`rgba(${v},${v-4},${v-8},${.06+hs3(i*3)*.1})`;g.fillRect(hs3(i*7)*w,hs3(i*11)*h,1+hs3(i*13)*3,1+hs3(i*17)*3);}
  g.strokeStyle='rgba(60,56,52,.10)';g.lineWidth=2;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*w/4,0);g.lineTo(i*w/4,h);g.stroke();g.beginPath();g.moveTo(0,i*h/4);g.lineTo(w,i*h/4);g.stroke();}
  for(let i=0;i<14;i++){g.fillStyle=`rgba(40,36,32,${.05+hs3(i)*.08})`;g.beginPath();g.ellipse(hs3(i*5)*w,hs3(i*9)*h,20+hs3(i)*60,10+hs3(i*2)*40,hs3(i)*3,0,7);g.fill();}},{rep:[6,6]});}
function signTex(on){return ctex(1024,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.font='800 170px Osw';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  g.lineWidth=12;g.strokeStyle=on?'rgba(255,70,170,1)':'rgba(120,70,100,.9)';g.strokeText('MISHA CLUB',w/2,h/2+8);g.lineWidth=4;g.strokeStyle=on?'#ffd6f0':'rgba(170,130,150,.9)';g.strokeText('MISHA CLUB',w/2,h/2+8);});}
function buildClub(){const set=newSet('club',{bg:'#0c0b14',fog:'#1a1420',fd:.045,ex:1.15});const S=set.S;const ct=concreteTex();
  floor3(S,40,40,'#6a645e',{map:ct,roughness:.55});const wallM=M3('#6e6862',{map:ct}),darkM=M3('#3a3634');
  const sky=new T3.Mesh(new T3.PlaneGeometry(120,60),new T3.MeshBasicMaterial({map:skyTex([[0,'#0b0d1e'],[.55,'#2a2448'],[.8,'#6a3e5a'],[1,'#c86a52']]),fog:false}));sky.position.set(0,12,-60);S.add(sky);
  {const ct=cityTowers(S,{day:0,fog:false});ct.position.set(0,-52,-70);}
  bx(S,12,12,.4,wallM,-14,6,-14);bx(S,12,12,.4,wallM,14,6,-14);bx(S,16,3.2,.4,wallM,0,10.4,-14);
  const film=new T3.Mesh(new T3.PlaneGeometry(16,8.8,24,12),new T3.MeshStandardMaterial({color:'#cfd8e6',transparent:true,opacity:.18,roughness:.3,side:T3.DoubleSide,depthWrite:false}));film.position.set(0,4.4,-13.7);S.add(film);set.film=film;
  for(let i=0;i<4;i++){bx(S,.7,12,.7,darkM,-5.5,6,-11+i*4.2);bx(S,.7,12,.7,darkM,5.5,6,-11+i*4.2);}
  bx(S,40,.2,40,M3('#2a2826'),0,7.3,0,{cs:false});for(let i=0;i<6;i++)bx(S,14,.5,.4,darkM,0,6.9,-12+i*3.2);
  const pipe=M3('#8a7a60',{roughness:.5,metalness:.3}),plank=M3('#a07a50');
  for(let lv=0;lv<3;lv++){for(const z of [-9,-6.5,-4]){cy3(S,.04,.04,2.2,pipe,-4.2,lv*2.2+1.1,z,{seg:8});cy3(S,.04,.04,2.2,pipe,-3.2,lv*2.2+1.1,z,{seg:8});}bx(S,1.2,.06,5.4,plank,-3.7,lv*2.2+2.2,-6.5);}
  // будущая барная стойка под плёнкой, на ней касса; ящики и мешки
  bx(S,5,1.1,1,M3('#4a3a30'),2.6,.55,-8);const wrap=new T3.Mesh(new T3.BoxGeometry(5.1,1.15,1.1),new T3.MeshStandardMaterial({color:'#dfe6ee',transparent:true,opacity:.2,roughness:.2,depthWrite:false}));wrap.position.set(2.6,.58,-8);S.add(wrap);
  set.reg=register3(S,1.6,1.1,-7.85,0);
  for(let i=0;i<5;i++)bx(S,.6,.5,.6,M3(['#7a6a50','#5a5048','#8a7a62'][i%3]),3.6+(i%2)*.7,.25+(i>2?.5:0),-4.6-(i%3)*.7,{ry:hs3(i)*.6});
  // вывеска — не горит
  const sg=new T3.Mesh(new T3.PlaneGeometry(6,1.5),new T3.MeshStandardMaterial({map:signTex(false),transparent:true,emissive:'#ff3aa0',emissiveIntensity:0,emissiveMap:signTex(true)}));sg.position.set(0,5.4,-13.75);S.add(sg);set.sign=sg;
  // табло «до открытия» на цепях
  set.flapT=flapTex();const brd=new T3.Group();brd.position.set(-.6,3.0,-10.4);S.add(brd);bx(brd,2.16,1.42,.16,M3('#141518',{roughness:.4,metalness:.3}),0,0,0);
  add3(brd,new T3.PlaneGeometry(2.06,1.33),new T3.MeshStandardMaterial({map:set.flapT,roughness:.5,emissive:'#ffffff',emissiveMap:set.flapT,emissiveIntensity:.12}),0,0,.085,{cs:false});
  for(const x of [-.95,.95])cy3(brd,.012,.012,4.2,M3('#222'),x,2.8,0,{seg:6});
  // переноски на проводах
  set.lamps=[];[[-1.6,-2.2,3.2,0],[2.4,-5.4,3.6,1.3],[-.6,-9,3.4,2.1],[2.2,-7.2,2.6,.7]].forEach(([x,z,len,ph],i)=>{const g=new T3.Group();g.position.set(x,7.1,z);S.add(g);
    g.add(new T3.Line(new T3.BufferGeometry().setFromPoints([new T3.Vector3(0,0,0),new T3.Vector3(0,-len,0)]),new T3.LineBasicMaterial({color:'#111'})));
    const bulb=new T3.Mesh(new T3.SphereGeometry(.08,12,8),MB('#ffd9a0'));bulb.position.y=-len-.12;g.add(bulb);glow3(g,0,-len-.12,0,.9,'#ffc880',.6);
    const L=i===0?new T3.SpotLight(0xffb86a,80,16,1.1,.6,2):new T3.PointLight(0xffa860,i===3?14:7,11,2);L.position.y=-len-.12;g.add(L);
    if(i===0){L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0005;L.shadow.normalBias=.03;L.target.position.set(x+.2,0,z+.6);S.add(L.target);}set.lamps.push({g,ph});});
  set.weld=new T3.PointLight(0x7ab8ff,0,9,2);set.weld.position.set(-3.6,1.2,-10.5);S.add(set.weld);
  const moon=new T3.DirectionalLight(0x6a7cff,.55);moon.position.set(-4,8,-20);S.add(moon);S.add(new T3.HemisphereLight(0x7a76b0,0x2a1810,.55));
  set.spark=dust3(S,90,[-4,-3,0,2,-11,-10],'#ffd27a',.06,.9);set.dust=dust3(S,420,[-4,5,.2,5.2,-12,0],'#ffe2b8',.025,.5);
  set.people.push(person(S,'misha',{x:.35,z:-4.2,pose:'call'}));
  set.upd=(t)=>{set.lamps.forEach(({g,ph},i)=>{g.rotation.z=Math.sin(t*1.1+ph)*(.06+.02*i);g.rotation.x=Math.sin(t*.8+ph*2)*.035;});
    const fl=Math.max(0,Math.sin(t*37)+Math.sin(t*23.7)*.6+Math.sin(t*61)*.4),burst=(Math.sin(t*1.3)>-.2)?1:0;set.weld.intensity=burst*fl*7;
    const pa=set.spark.geometry.attributes.position;for(let i=0;i<pa.count;i++){const life=(t*1.4+hs3(i))%1,vx=(hs3(i*3)-.5)*2.4,vz=(hs3(i*5)-.5)*1.2,vy=1.6+hs3(i*7)*1.6,tt=life*.9;let y=1.2+vy*tt-4.9*tt*tt;if(y<0)y=Math.abs(y)*.3;pa.setXYZ(i,-3.6+vx*tt,burst?y:-5,-10.5+vz*tt);}pa.needsUpdate=true;
    set.dust.userData.move(t,.06,.3);set.sign.material.emissiveIntensity=set.neon||0;};return set;}

/* ---------- VIP и бар ---------- */
function buildVip(){const set=newSet('vip',{bg:'#07060a',fog:'#140a14',fd:.05,ex:1.15});const S=set.S;
  const room=new T3.Group();S.add(room);
  floor3(room,12,12,'#120e12',{roughness:.22,metalness:.2,z:.4});const wall=M3('#1a1218',{roughness:.6});bx(room,12,4,.2,wall,0,2,-4.2);bx(room,.2,4,12,wall,-6,2,.4);bx(room,.2,4,12,wall,4.5,2,.4);bx(room,12,.1,12,M3('#0c0a0e'),0,4,.4,{cs:false});
  // передняя стена с зеркалом за баром (дыра под зеркало x -4.3…0.3, y 1.1…2.9)
  const mz=4.8;bx(room,1.7,4,.2,wall,-5.15,2,mz);bx(room,4.2,4,.2,wall,2.4,2,mz);bx(room,4.6,1.1,.2,wall,-2,.55,mz);bx(room,4.6,1.1,.2,wall,-2,3.45,mz);
  [['#ff4ab0',-3.2],['#4aa8ff',-1.2],['#ff4ab0',1.2],['#4aa8ff',3.2]].forEach(([c,x])=>{cy3(room,.025,.025,3.2,MB(c,{toneMapped:false}),x,2.1,-4.08,{cs:false,seg:8});const L=new T3.PointLight(c,9,6,2);L.position.set(x,2.2,-3.7);room.add(L);});
  const lea=M3('#4a0e18',{roughness:.4});[[5.2,.45,.9,0,.25,-3.5],[5.2,.7,.25,0,.75,-3.95],[.9,.45,2.2,-2.6,.25,-2.4],[.9,.45,2.2,2.6,.25,-2.4]].forEach(([w,h,d,x,y,z])=>{const m=new T3.Mesh(new T3.RoundedBoxGeometry(w,h,d,3,.08),lea);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;room.add(m);});
  bx(room,1.8,.06,.9,new T3.MeshStandardMaterial({color:'#1a1a22',roughness:.05,metalness:.6}),0,.42,-2.2);
  const btl=(x,z,c)=>{const g=new T3.Group();g.position.set(x,.45,z);room.add(g);const b=new T3.Mesh(new T3.CylinderGeometry(.045,.045,.24,12),new T3.MeshStandardMaterial({color:c,roughness:.1,metalness:.2,transparent:true,opacity:.85}));b.position.y=.12;b.castShadow=true;g.add(b);
    const n=new T3.Mesh(new T3.CylinderGeometry(.015,.04,.1,10),b.material);n.position.y=.29;g.add(n);};btl(-.4,-2.3,'#1a3a1a');btl(-.25,-2.05,'#e8d8a0');btl(.35,-2.25,'#2a1a10');
  const ice=new T3.Mesh(new T3.CylinderGeometry(.12,.1,.2,16),M3('#c0c4cc',{metalness:.9,roughness:.2}));ice.position.set(.1,.55,-2.4);room.add(ice);
  // бар: стойка, полки с бутылками на подсветке (ниже и выше лиц в зеркале), зеркало
  bx(S,4.4,1.05,.6,M3('#1a1014',{roughness:.3}),-2,.52,2.6);bx(S,4.6,.06,.75,new T3.MeshStandardMaterial({color:'#2a1c1a',roughness:.42,metalness:.2}),-2,1.08,2.6);
  set.term=terminal3(S,-1.55,1.11,2.5,Math.PI+.2);set.card=card3(S);set.card.visible=false;
  const shelf=M3('#2a1e1a',{roughness:.5});[1.12,2.62].forEach((y,i)=>{bx(S,4.4,.04,.25,shelf,-2,y,mz-.2);add3(S,new T3.PlaneGeometry(4.4,.05),MB('#6a4a2a'),-2,y+.03,mz-.33,{cs:false,ry:Math.PI});
    for(let j=0;j<15;j++){const c=['#5a2a10','#1a4a1a','#e8d090','#3a1a3a','#c86a2a'][(j+i)%5];const bm=new T3.MeshStandardMaterial({color:c,roughness:.08,transparent:true,opacity:.9,emissive:c,emissiveIntensity:.3});
      const b=new T3.Mesh(new T3.CylinderGeometry(.035,.035,.24,10),bm);b.position.set(-4.0+j*.285,y+.14,mz-.2);S.add(b);const n=new T3.Mesh(new T3.CylinderGeometry(.012,.03,.08,8),bm);n.position.set(-4.0+j*.285,y+.3,mz-.2);S.add(n);}});
  const mirrorG=new T3.Group();mirrorG.position.set(-2,0,mz);S.add(mirrorG);// за стеклом — комната задом наперёд, в ней «мы»
  floor3(mirrorG,4.8,5,'#120e12',{roughness:.3,z:2.5});bx(mirrorG,4.8,4,.2,M3('#140c14'),0,2,5);bx(mirrorG,.2,4,5,M3('#140c14'),-2.4,2,2.5);bx(mirrorG,.2,4,5,M3('#140c14'),2.4,2,2.5);
  [['#ff4ab0',-1.6],['#4aa8ff',1.6]].forEach(([c,x])=>{cy3(mirrorG,.025,.025,2.6,MB(c,{toneMapped:false}),x,1.7,4.85,{cs:false,seg:8});const L=new T3.PointLight(c,7,6,2);L.position.set(x,1.9,4.2);mirrorG.add(L);});
  const mk=new T3.PointLight(0xffd0b0,22,7,2);mk.position.set(.2,2.8,1.0);mirrorG.add(mk);
  const glass=new T3.Mesh(new T3.PlaneGeometry(4.6,1.8),new T3.MeshStandardMaterial({color:'#8a90a0',transparent:true,opacity:.12,roughness:.02,metalness:1,depthWrite:false}));glass.position.set(-2,2.0,mz-.02);glass.rotation.y=Math.PI;S.add(glass);
  // два стакана на стойке — съезжаются и чокаются
  set.glasses=[0,1].map(i=>{const g=new T3.Group();S.add(g);const gl=new T3.Mesh(new T3.CylinderGeometry(.042,.036,.095,16),new T3.MeshStandardMaterial({color:'#dbe6f2',transparent:true,opacity:.42,roughness:.04,metalness:.2}));gl.position.y=.048;g.add(gl);
    const wh=new T3.Mesh(new T3.CylinderGeometry(.038,.033,.04,16),M3('#c0701e',{roughness:.12,emissive:'#5a2a08'}));wh.position.y=.022;g.add(wh);const ic=new T3.Mesh(new T3.BoxGeometry(.03,.03,.03),new T3.MeshStandardMaterial({color:'#eef6ff',transparent:true,opacity:.6,roughness:.1}));ic.position.set(.008,.045,0);ic.rotation.set(.4,.6,.2);g.add(ic);return g;});
  const key=new T3.SpotLight(0xffd0b0,30,9,.9,.7,2);key.position.set(0,3.6,1.5);key.target.position.set(0,.8,-2);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;S.add(key,key.target);
  const barL=new T3.SpotLight(0xffc890,7,6,.8,.6,2);barL.position.set(-2.6,3.6,1.6);barL.target.position.set(-2,1.08,2.6);S.add(barL,barL.target);
  S.add(new T3.HemisphereLight(0x6a4a7a,0x1a0a10,.45));
  set.dust=dust3(S,360,[-4,4,.2,3.6,-4,3],'#ffc8e8',.02,.45);
  set.people.push(person(S,'vadim',{x:.9,z:-1.6,pose:'glass',prop:'glass'}));
  // «мы» в зеркале: Макс и Вадим смотрят на нас (= в зеркало)
  set.mir=[person(mirrorG,'max',{x:.02,z:2.45,pose:'stand',face:false,ry:Math.PI,ba:.0,em:.3}),person(mirrorG,'vadim',{x:-.66,z:2.62,pose:'glass',prop:'glass',face:false,ry:Math.PI,ba:0,em:.3})];
  set.people.push(...set.mir);
  set.upd=(t)=>{set.dust.userData.move(t,.02,.2);};return set;}

/* ---------- сцена «все хотят»: три луча ---------- */
function buildStage(){const set=newSet('stage',{bg:'#030305',fog:'#07060a',fd:.06,ex:1.2});const S=set.S;
  floor3(S,30,30,'#0c0c10',{roughness:.25,metalness:.3});set.spots=[];
  [['boss',-1.12,'pockets','#ffd8a8'],['misha',0,'crossed','#ffd0f0'],['vadim',1.12,'glass','#cfe0ff']].forEach(([n,x,p,c],i)=>{const P=person(S,n,{x,z:-.2,pose:p,prop:p==='glass'?'glass':null});set.people.push(P);
    const L=new T3.SpotLight(c,0,12,.32,.5,2);L.position.set(x,6,1.2);L.target.position.set(x,0,-.2);L.castShadow=i===1;if(i===1){L.shadow.mapSize.set(1024,1024);}S.add(L,L.target);
    const bg=new T3.Group();bg.position.set(x,6,1.2);bg.lookAt(x,0,-.2);bg.rotateX(-Math.PI/2);S.add(bg);const b=beam3(bg,6.6,.12,1.2,c,0);const pool=blob3(S,x,-.2,2.2,2.2,0,.006);pool.material=new T3.MeshBasicMaterial({map:glowTex(),color:c,transparent:true,opacity:0,blending:T3.AdditiveBlending,depthWrite:false});
    set.spots.push({L,b,pool});});
  S.add(new T3.HemisphereLight(0x2a2a3a,0x000000,.12));set.dust=dust3(S,300,[-3,3,0,6,-1.5,1.5],'#ffffff',.02,.4);
  set.on=[0,0,0];set.upd=(t)=>{set.spots.forEach((s,i)=>{const k=set.on[i];s.L.intensity=k*120;s.b.material.opacity=k*.09;s.pool.material.opacity=k*.5;});set.dust.userData.move(t,-.02,.1);};return set;}

/* ---------- Тверская ночью ---------- */
function buildTver(){const set=newSet('tver',{bg:'#06070e',fog:'#141826',fd:.0065,ex:1.2});const S=set.S;
  const sky=new T3.Mesh(new T3.SphereGeometry(900,24,12),new T3.MeshBasicMaterial({map:skyTex([[0,'#04050c'],[.4,'#0c1024'],[.49,'#3a2a3a'],[.52,'#1a1424'],[1,'#05050a']]),side:T3.BackSide,fog:false}));S.add(sky);
  const asph=ctex(512,512,(g,w,h)=>{g.fillStyle='#16171c';g.fillRect(0,0,w,h);for(let i=0;i<6000;i++){const v=20+hs3(i)*24|0;g.fillStyle=`rgba(${v},${v},${v+4},.5)`;g.fillRect(hs3(i*3)*w,hs3(i*7)*h,2,2);}
    g.fillStyle='rgba(230,230,235,.75)';for(const x of [w*.333,w*.666])for(let y=0;y<h;y+=64)g.fillRect(x-3,y,6,34);g.fillStyle='rgba(240,240,240,.85)';g.fillRect(w/2-5,0,4,h);g.fillRect(w/2+3,0,4,h);},{rep:[1,40]});
  add3(S,new T3.PlaneGeometry(24,800),new T3.MeshStandardMaterial({map:asph,roughness:.22,metalness:.35}),0,0,-380,{rx:-Math.PI/2,cs:false});
  for(const s of [-1,1]){add3(S,new T3.PlaneGeometry(8,800),M3('#2a2a30',{roughness:.5}),s*16,.12,-380,{rx:-Math.PI/2,cs:false});bx(S,.3,.15,800,M3('#4a4a50'),s*12.1,.07,-380,{cs:false});}
  // сталинки: фасады с окнами, карниз, витрины внизу
  const blocks=[];for(const s of [-1,1]){let z=10;let i=0;while(z>-640){const len=34+hs3(i*3+s)*24,h=26+hs3(i*5+s)*12;const ft=facadeTex(512,512,{wall:'#3a2e2a',lit:.58,cw:30,ch:44,ww:14,wh:24,top:30,left:12,seed:i*13+(s>0?7:0),frame:1,
      post:(g,w,hh)=>{g.fillStyle='rgba(0,0,0,.25)';for(let y=0;y<hh;y+=88)g.fillRect(0,y,w,6);const l=g.createLinearGradient(0,hh,0,hh*.5);l.addColorStop(0,'rgba(255,190,110,.35)');l.addColorStop(1,'rgba(255,190,110,0)');g.fillStyle=l;g.fillRect(0,0,w,hh);}});
      ft.wrapS=ft.wrapT=T3.RepeatWrapping;ft.repeat.set(len/24,h/24);const m=new T3.MeshStandardMaterial({map:ft,emissive:'#ffffff',emissiveMap:ft,emissiveIntensity:.85,roughness:.8});
      const b=new T3.Mesh(new T3.BoxGeometry(14,h,len-1.2),m);b.position.set(s*27,h/2,z-len/2);S.add(b);blocks.push(b);
      bx(S,1.2,.9,len-1.2,M3('#2a2220'),s*19.8,h-.4,z-len/2,{cs:false});
      const sh=ctex(512,64,(g,w,hh)=>{g.fillStyle='#0a0a0c';g.fillRect(0,0,w,hh);const cs=['#ff4a6a','#4ad0ff','#ffd04a','#ffffff','#7aff8a'];for(let k=0;k<4;k++){g.fillStyle=cs[(i+k+(s>0?2:0))%5];g.globalAlpha=.85;g.fillRect(12+k*126,10,100,44);}});
      add3(S,new T3.PlaneGeometry(len-3,3),new T3.MeshBasicMaterial({map:sh,toneMapped:false}),s*19.95,2.6,z-len/2,{ry:-s*Math.PI/2,cs:false});
      z-=len;i++;}}
  // фонари: столбы, светильники, ореолы, отражения-полосы на мокром асфальте
  const streak=ctex(32,256,(g,w,h)=>{const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,'rgba(255,255,255,0)');l.addColorStop(.5,'rgba(255,255,255,.9)');l.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=l;g.fillRect(0,0,w,h);});
  const refl=(x,z,c,w,len,a)=>{const m=new T3.Mesh(new T3.PlaneGeometry(w,len),new T3.MeshBasicMaterial({map:streak,color:c,transparent:true,opacity:a,blending:T3.AdditiveBlending,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.set(x,.02,z+len*.35);S.add(m);return m;};
  const pole=M3('#1a1a1e',{metalness:.6,roughness:.4});let li=0;
  for(let z=0;z>-660;z-=26)for(const s of [-1,1]){const x=s*12.8;cy3(S,.12,.16,9,pole,x,4.5,z,{seg:8,cs:false});bx(S,2.2,.12,.12,pole,x-s*1,9,z,{cs:false});
    const hx=x-s*2;add3(S,new T3.SphereGeometry(.28,12,8),MB('#ffe0a8',{toneMapped:false}),hx,8.85,z,{cs:false});glow3(S,hx,8.8,z,5,'#ffcf88',.55);refl(hx,z,'#ffcf88',1.2,14,.35);
    if(li<8&&z>-200&&(z/26)%2===0){const L=new T3.PointLight(0xffc880,90,40,2);L.position.set(hx,8.6,z);S.add(L);li++;}}
  // Спасская башня в конце улицы: ярусы, шатёр, красная звезда
  const kr=new T3.Group();kr.position.set(0,0,-720);S.add(kr);const brick=M3('#7a2a22',{roughness:.7,emissive:'#3a0c08',emissiveIntensity:.6});
  bx(kr,60,18,6,brick,0,9,0);bx(kr,16,46,16,brick,0,23,-2);bx(kr,12,14,12,brick,0,53,-2);bx(kr,9,10,9,M3('#d8c8a8',{emissive:'#8a6a40',emissiveIntensity:.5}),0,65,-2);
  const sp=new T3.Mesh(new T3.ConeGeometry(5.4,30,8),M3('#2a4a3a',{emissive:'#0a1a12',emissiveIntensity:.6}));sp.position.set(0,85,-2);kr.add(sp);
  const st=new T3.Mesh(new T3.OctahedronGeometry(2.4,0),MB('#ff2a2a',{toneMapped:false}));st.position.set(0,102,-2);kr.add(st);glow3(kr,0,102,-2,26,'#ff3030',.85);glow3(kr,0,40,8,90,'#ffb070',.25);
  const clock=add3(kr,new T3.CircleGeometry(4,32),new T3.MeshBasicMaterial({color:'#e8d8a0',toneMapped:false}),0,38,6.1,{cs:false});
  // машины: фары навстречу, стопы — от нас
  set.cars=[];for(let i=0;i<16;i++){const g=new T3.Group();S.add(g);const s=i%2?1:-1,lane=s*(2+(i%4>1?3.6:0)+1.6);
    const body=new T3.Mesh(new T3.BoxGeometry(1.9,1.3,4.4),M3(['#0e0e12','#2a2a30','#4a1010','#d8d8dc','#101828'][i%5],{roughness:.25,metalness:.7}));body.position.y=.75;g.add(body);
    const c1=s<0?'#fff2d8':'#ff2a1a',c2=s<0?'#ff2a1a':'#fff2d8';glow3(g,-.65,.75,2.25,s<0?2.6:1.4,c1,.95);glow3(g,.65,.75,2.25,s<0?2.6:1.4,c1,.95);glow3(g,-.65,.75,-2.25,s<0?1.4:2.0,c2,.9);glow3(g,.65,.75,-2.25,s<0?1.4:2.0,c2,.9);
    set.cars.push({g,s,lane,ph:hs3(i*7)});}
  set.snow=dust3(S,1400,[-26,26,0,30,-120,20],'#ffffff',.08,.65);
  set.upd=(t,v)=>{set.cars.forEach(o=>{const L=420,sp=o.s<0?22:16,z0=v?v.p[2]:0;let z=((o.ph*L+t*sp*(o.s<0?1:-1))%L+L)%L;z=z0+40-z;o.g.position.set(o.lane,0,z);o.g.rotation.y=o.s<0?0:Math.PI;});
    if(v){set.snow.position.z=v.p[2]-40;}set.snow.userData.move(t,-1.6,.6);};return set;}
