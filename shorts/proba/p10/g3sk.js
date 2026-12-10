// «3 гота» на скелете Макса (10.12; Андрей: «сделай 3готку со скелетом Макса и как лучше скелет сделать?»).
// Скелет — anidoodle (m4/motion.json: суставы в метрах, шаг, поворот, наклон за купюрой, посадка — m4dump2.ts),
// шкура — кукла-вырезка g3.js (тонкий тёмный контур, плоские цвета, крупная голова, кисть-варежка).
// Как сшито: суставы проецируются «плоско» (камера без перспективы, рост 1,78 м = 100 единиц куклы);
//   ноги и руки — трубки g3 между суставами; корпус — пиджак/куртка g3, натянутый на «таз → плечи» (сужается, когда герой
//   поворачивается боком); голова — одна из трёх готовых: анфас · профиль · затылок, выбор по повороту головы скелета
//   (без 3D-поворота лица); дальняя рука и нога рисуются за корпусом.
//   лист:   node render.mjs g3sk sheet <папка> shots 0
//   ролик:  N=200 NW=4 node render.mjs g3sk - out.mp4   (камера: шаг сбоку → к наклону и посадке плавно облетает на −48°; QX='&yaw=…' — начальный угол)
let K3M=null;
const K3S=Q.get('style'),K3U=100/1.78;
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{K3M=await (await fetch('m4/motion.json')).json();};

// ---------- камера: плоская (ортогональная), поворот вокруг вертикали ----------
const k3d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function k3cam(yaw,ox,oz){const a=yaw*DEG;return {rt:[Math.cos(a),0,-Math.sin(a)],fw:[-Math.sin(a),0,-Math.cos(a)],o:[ox||0,0,oz||0]};}
function k3p(C,p){const q=[p[0]-C.o[0],p[1],p[2]-C.o[2]];return [k3d(q,C.rt)*K3U,-p[1]*K3U,k3d(q,C.fw)];}
const k3mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2];
const k3col=(F,i)=>[F[i],F[3+i],F[6+i]];
// куда смотрит часть тела относительно камеры: 0 — на нас, +90 — вправо по экрану, ±180 — спиной
function k3face(C,F){const f=k3col(F,2);return Math.atan2(k3d(f,C.rt),-k3d(f,C.fw))/DEG;}

// ---------- части ----------
function k3arm(c,P,sh,el,wr,lw){// рука от плеча корпуса: трубка, манжета, кисть-варежка (как в g3)
  const mx=P.kind==='mx';limb(c,[sh,el,wr],[mx?4.6:4.0,mx?4.0:3.4],mx?P.suit:P.coat,lw);
  const d=[wr[0]-el[0],wr[1]-el[1]],L=Math.hypot(d[0],d[1])||1,sx=d[0]>=0?1:-1;
  c.save();c.translate(wr[0],wr[1]);c.rotate(Math.atan2(d[1]/L,d[0]/L)-Math.PI/2);
  if(mx){rr(c,-1.9,-1.1,3.8,1.4,.5);fs(c,P.shirt,lw*.8);}else{rr(c,-2.0,-1.5,4.0,1.6,.7);fs(c,P.coatSh,lw*.8);}
  c.beginPath();c.moveTo(-1.35,0);c.bezierCurveTo(-1.6,1.6,-1.3,3.6,0,3.9);c.bezierCurveTo(1.3,3.6,1.6,1.6,1.35,0);c.closePath();fs(c,P.skin,lw*.8);
  c.beginPath();c.ellipse(-1.15*sx,1.0,.55,1.05,-sx*.5,0,TAU);fs(c,P.skin,lw*.7);
  c.restore();return [wr[0]+d[0]/L*2.6,wr[1]+d[1]/L*2.6];}
function k3leg(c,P,hp,kn,an,lw){const mx=P.kind==='mx';limb(c,[hp,kn,an],[mx?7.4:6.6,mx?6.0:5.0],mx?P.suit:P.jeans,lw);}
function k3shoe(c,P,an,he,to,lw){// туфля: сбоку — от пятки к носку, в анфас — овал как в g3
  const mx=P.kind==='mx',L=Math.abs(to[0]-he[0]);
  if(L<3.2){c.save();c.translate(an[0],Math.max(he[1],to[1])-1.4);
    c.beginPath();c.moveTo(-3.1,1.4);c.bezierCurveTo(-3.3,-1.6,-1.6,-2.9,0,-2.9);c.bezierCurveTo(1.6,-2.9,3.3,-1.6,3.1,1.4);c.closePath();fs(c,P.shoe,lw);
    c.beginPath();c.moveTo(-3.2,.6);c.lineTo(3.2,.6);c.lineWidth=lw*.8;c.strokeStyle=mx?'#55525a':P.sole;c.stroke();c.restore();return;}
  const s=to[0]>he[0]?1:-1,a=Math.atan2(to[1]-he[1],(to[0]-he[0])*s);
  c.save();c.translate(he[0],he[1]);c.scale(s,1);c.rotate(a);const l=Math.hypot(to[0]-he[0],to[1]-he[1]);
  c.beginPath();c.moveTo(-.4,.4);c.bezierCurveTo(-1.2,-1.8,-.2,-3.7,1.6,-3.9);c.bezierCurveTo(l*.45,-3.7,l*.7,-2.6,l,-.9);c.quadraticCurveTo(l+.5,.3,l-.4,.6);c.closePath();fs(c,P.shoe,lw);
  c.beginPath();c.moveTo(-.2,.1);c.lineTo(l,.1);c.lineWidth=lw*.8;c.strokeStyle=mx?'#55525a':P.sole;c.stroke();c.restore();}

// корпус g3 натянут на «таз → плечи»: точка куклы (gx, gy) → экран
function k3torsoM(hm,sm,wf){const ey=[sm[0]-hm[0],sm[1]-hm[1]],L=Math.hypot(ey[0],ey[1])||1,A=-47,B=-76;
  const ex=[-ey[1]/L*wf,ey[0]/L*wf],cc=ey[0]/(B-A),dd=ey[1]/(B-A);
  return {m:[ex[0],ex[1],cc,dd,hm[0]-cc*A,hm[1]-dd*A],at:(gx,gy)=>[ex[0]*gx+cc*gy+hm[0]-cc*A,ex[1]*gx+dd*gy+hm[1]-dd*A]};}
function k3suitBack(c,P,lw){// пиджак со спины: без рубашки и лацканов, шов по центру
  const mx=P.kind==='mx',col=mx?P.suit:P.coat,sh=mx?P.suitSh:P.coatSh;
  smooth(c,[[-12.4,-74.6],[-7,-77],[0,-77.6],[7,-77],[12.4,-74.6],[12.8,-69],[12.2,-58],[11.6,-45],[10.8,-41.4],[-10.8,-41.4],[-11.6,-45],[-12.2,-58],[-12.8,-69]]);fs(c,col,lw);
  c.beginPath();c.moveTo(0,-77);c.lineTo(0,-41.6);c.lineWidth=lw*.8;c.strokeStyle=sh;c.stroke();
  if(!mx){fur(c,P,lw);}}

// голова: 3 готовых рисунка, точка (0, −88.6) — центр, как в g3
function k3headSide(c,P,S,lw){// профиль, смотрит вправо
  const mx=P.kind==='mx';
  if(!mx){smooth(c,[[-3,-99.4],[-6.6,-96.4],[-8.2,-90],[-8.8,-80],[-9.4,-68],[-8.6,-61.8],[-5.4,-62.6],[-3.6,-70],[-2,-80],[1,-90],[2.6,-97.6]]);fs(c,P.hair,lw);}
  smooth(c,[[-6.4,-90],[-5.6,-95.6],[-2,-98.4],[2.6,-97.8],[5.6,-95],[6.5,-91],[6.6,-88.4],[7.7,-85.6],[6.8,-84.6],[6.9,-83.4],[6.3,-82.6],[6.4,-81.5],[5.5,-80.1],[3.4,-79.4],[.8,-80.6],[-1.4,-82.8],[-4,-84.2],[-6,-86.6]]);fs(c,P.skin,lw);
  if(P.blush){c.fillStyle=`rgba(236,118,120,${P.blush})`;c.beginPath();c.ellipse(3.6,-84.4,1.3,.7,0,0,TAU);c.fill();}
  c.beginPath();c.ellipse(-1.4,-87.2,1.2,2,-.15,0,TAU);fs(c,P.skin,lw*.9);
  // глаз сбоку: миндаль к носу
  const op=1-cl(S.blink||0,0,1),ey=-87.6,ex=4.3,k=P.eye;
  if(op<.15){c.beginPath();c.moveTo(ex-1.3,ey);c.quadraticCurveTo(ex,ey+.7,ex+1.1,ey+.1);c.lineWidth=lw*1.5;c.strokeStyle=LN;c.stroke();}
  else{c.beginPath();c.moveTo(ex-1.3*k,ey-.1);c.quadraticCurveTo(ex,ey-1.6*k*op,ex+1.2*k,ey+.1);c.quadraticCurveTo(ex+.1,ey+1.0*k*op,ex-1.3*k,ey-.1);c.closePath();c.fillStyle='#fbf7f1';c.fill();
    c.save();c.clip();c.beginPath();c.arc(ex+.45,ey,.95*k,0,TAU);c.fillStyle=P.iris;c.fill();c.beginPath();c.arc(ex+.55,ey,.45*k,0,TAU);c.fillStyle='#120a08';c.fill();c.restore();
    c.beginPath();c.moveTo(ex-1.3*k,ey-.1);c.quadraticCurveTo(ex,ey-1.6*k*op,ex+1.2*k,ey+.1);c.lineWidth=lw*(P.lash?2:1.5);c.strokeStyle=LN;c.stroke();
    if(P.lash){c.beginPath();c.moveTo(ex+.9,ey-.4);c.lineTo(ex+1.8,ey-1.1);c.lineWidth=lw*1.2;c.stroke();}}
  c.beginPath();c.moveTo(2.6,-90.2+(S.brow||0)*.6);c.quadraticCurveTo(4.4,-91.2,6.2,-90.4);c.quadraticCurveTo(4.4,-90.4,2.6,-89.6+(S.brow||0)*.6);c.closePath();c.fillStyle=P.hair;c.fill();
  c.beginPath();c.moveTo(6.3,-82.8);c.lineTo(5.2,-82.6+(S.mouth?.6:0));c.lineWidth=lw*.9;c.strokeStyle='#6e2a2e';c.stroke();
  if(mx){const h=[[-6.8,-88.4],[-6.6,-93.6],[-4.6,-97.6],[-.6,-100],[3.6,-99.6],[6.2,-97.2],[7.0,-93.8],[5.4,-94.6],[3.2,-95.2],[.4,-94.8],[-1.4,-92.6],[-2.6,-89.2],[-4.6,-87.4]];smooth(c,h);fs(c,P.hair,lw);
    c.save();smooth(c,h);c.clip();c.lineWidth=lw*.75;c.strokeStyle=P.hairHi;c.beginPath();c.moveTo(-4.6,-97);c.quadraticCurveTo(0,-98.8,5.4,-96.6);c.stroke();c.restore();}
  else{const h=[[-6.8,-90],[-6.4,-95],[-3.6,-99],[1,-100.4],[4.8,-98.8],[6.8,-95.4],[6.6,-92],[4.6,-94.6],[1,-95.6],[-2,-94.6],[-3.4,-91]];smooth(c,h);fs(c,P.hair,lw);}}
function k3headBack(c,P,lw){
  const mx=P.kind==='mx';if(mx)for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*7,-87.6,1.1,1.9,0,0,TAU);fs(c,P.skin,lw*.9);}
  if(mx){smooth(c,[[-7,-86],[-7.3,-93],[-4.6,-98.6],[0,-100.2],[4.6,-98.6],[7.3,-93],[7,-86],[4.6,-81.4],[0,-80.4],[-4.6,-81.4]]);fs(c,P.hair,lw);}
  else{smooth(c,[[-7,-88],[-6.8,-95.6],[-3,-99.8],[3,-99.8],[6.8,-95.6],[7,-88],[9.8,-72],[9.6,-62.6],[0,-60.6],[-9.6,-62.6],[-9.8,-72]]);fs(c,P.hair,lw);}}

// ---------- кукла на скелете ----------
// J — суставы кадра (метры), F — кадры костей; o — лицо: blink, mouth, brow, smile, look
function k3doll(c,C,P,J,F,o){
  o=Object.assign({blink:0,mouth:0,brow:0,smile:0,tongue:0,look:0,sway:0,br:0},o||{});const lw=o.lw||.36,pr=n=>k3p(C,J[n]),mx=P.kind==='mx';
  const yawT=k3face(C,F.chest),yawH=k3face(C,F.head||F.neck),back=Math.abs(yawT)>115;
  const hm=k3mid(pr('hipL'),pr('hipR')),sm=k3mid(pr('shoulderL'),pr('shoulderR'));
  const span=Math.abs(pr('shoulderL')[0]-pr('shoulderR')[0]),wf=cl(span/20.3,.46,1);
  const T=k3torsoM(hm,sm,wf);
  // плечи корпуса и смещение рук от сустава к краю пиджака
  const shScr=s=>{const g=T.at((s==='L'?1:-1)*(mx?11.4:9.4)*(back?-1:1),-73.2);return g;};
  const parts=[];
  for(const s of ['L','R']){const hp=pr('hip'+s),kn=pr('knee'+s),an=pr('ankle'+s),he=pr('heel'+s),to=pr('toeTip'+s);
    parts.push({z:hp[2]+.4,f:()=>{k3leg(c,P,hp,kn,an,lw);k3shoe(c,P,an,he,to,lw);}});}
  const tz=k3mid(J.shoulderL,J.shoulderR),tZ=k3p(C,tz)[2];
  parts.push({z:tZ,f:()=>{
    c.save();c.transform(...T.m);
    if(back)k3suitBack(c,P,lw);else{if(!mx)fur(c,P,lw);if(mx)suit(c,P,lw);else coat(c,P,lw);}
    c.restore();}});
  for(const s of ['L','R']){const sj=pr('shoulder'+s),el=pr('elbow'+s),wr=pr('wrist'+s),sh=shScr(s),d=[sh[0]-sj[0],sh[1]-sj[1]];
    const z=sj[2],near=z<tZ-.03;
    parts.push({z:near?tZ-.05:(z>tZ+.05?tZ+.05:tZ-.01),side:s,f:()=>{const tip=k3arm(c,P,sh,[el[0]+d[0]*.6,el[1]+d[1]*.6],[wr[0]+d[0]*.3,wr[1]+d[1]*.3],lw);if(o.onHand&&o.onHand.s===s)o.onHand.f(tip);}});}
  // голова и шея: от плеч корпуса вдоль шеи скелета
  const nk=pr('neck'),hd=pr('head'),nd=[hd[0]-nk[0],hd[1]-nk[1]],nl=Math.hypot(nd[0],nd[1])||1,u=[nd[0]/nl,nd[1]/nl];
  const base=T.at(0,-76),rot=Math.atan2(u[0],-u[1])*.55,hc=[base[0]+Math.sin(rot)*12.6,base[1]-Math.cos(rot)*12.6];
  parts.push({z:-1e9,f:()=>{
    c.save();c.translate(base[0],base[1]);c.rotate(rot);rr(c,-2.15,-6.6,4.3,8,1);fs(c,P.skin,lw);c.restore();
    c.save();c.translate(hc[0],hc[1]);c.rotate(rot);c.translate(0,88.6);
    const ay=Math.abs(yawH);
    if(ay>125)k3headBack(c,P,lw);
    else if(ay>38){c.scale(yawH>0?1:-1,1);k3headSide(c,P,o,lw);}
    else{c.translate(0,-88.6);c.scale(1-.2*ay/38,1);c.translate(0,88.6);head(c,P,Object.assign({look:yawH/38*.9},o),lw);}
    c.restore();}});
  parts.sort((a,b)=>b.z-a.z);
  for(const p of parts)p.f();
  return {yawT,yawH,hm};}

// ---------- фон и мелочи ----------
function k3floor(c,x,w,a){c.fillStyle=`rgba(20,10,16,${a||.22})`;c.beginPath();c.ellipse(x,0,w,3.2,0,0,TAU);c.fill();}
function k3bill(c,p,rot){c.save();c.translate(p[0],p[1]);c.rotate(rot||0);rr(c,-3.6,-1.6,7.2,3.2,.4);fs(c,'#8fb07a',.3);
  c.lineWidth=.25;c.strokeStyle='#4f6b45';c.strokeRect(-3,-1.1,6,2.2);c.beginPath();c.arc(0,0,.8,0,TAU);c.stroke();c.restore();}
function k3chair(c,C,ctr,yaw,lw){// стул-вырезка: сиденье 0,46 м, спинка сзади
  const a=yaw*DEG,f=[Math.sin(a),0,Math.cos(a)],l=[Math.cos(a),0,-Math.sin(a)];
  const W=(dx,dy,dz)=>k3p(C,[ctr[0]+l[0]*dx+f[0]*dz,dy,ctr[2]+l[2]*dx+f[2]*dz]);
  const leg=(dx,dz)=>{const a1=W(dx,0,dz),b1=W(dx,.44,dz);limb(c,[a1,b1],[1.6],'#3b2a25',lw*.8);};
  const backZ=W(0,.7,-.22)[2],seatZ=W(0,.46,0)[2];
  const backF=()=>{const q=[W(-.22,.46,-.22),W(.22,.46,-.22),W(.22,.98,-.22),W(-.22,.98,-.22)];path(c,q);fs(c,'#5a3d33',lw);};
  leg(-.2,-.2);leg(.2,-.2);if(backZ>seatZ)backF();
  path(c,[W(-.23,.46,-.23),W(.23,.46,-.23),W(.23,.46,.23),W(-.23,.46,.23)]);fs(c,'#6e4b3f',lw);
  path(c,[W(-.23,.46,.23),W(.23,.46,.23),W(.23,.42,.23),W(-.23,.42,.23)]);fs(c,'#4a332c',lw);
  leg(-.2,.2);leg(.2,.2);
  return backZ>seatZ?null:backF;}

// ---------- ролик: прогон seq (шаг → поворот → за купюрой → встаёт → садится) ----------
const K3YAW=Q.get('yaw')!==null?+Q.get('yaw'):18;
function k3blink(t){for(const b of [.9,2.6,4.3,5.9])if(Math.abs(t-b)<.09)return 1-Math.abs(t-b)/.09;return 0;}
function k3scene(c,t){
  const Sq=K3M.seq,n=Sq.frames.length,fi=Math.min(n-1,Math.max(0,Math.floor((t-.35)*30))),fr=Sq.frames[fi],mk=Sq.mark;
  // камера плавно идёт за тазом
  const ya=K3YAW+(-48-K3YAW)*ez(ramp(fi,mk.walkEnd-10,mk.grab-4)),pv=fr.J.pelvis,C=k3cam(ya,.35+Math.max(0,pv[0]-.35)*.8,pv[2]*.8);
  c.drawImage(bgStreet(),-50,-40);
  c.fillStyle='rgba(16,10,22,.42)';c.fillRect(0,0,1080,1920);
  const s=10.4,X=540,Y=1700;
  c.save();c.translate(X,Y);c.scale(s,s);
  const hm=k3p(C,fr.J.pelvis);k3floor(c,hm[0],15,.25);
  const backF=k3chair(c,C,Sq.seat,Sq.yaw,.32);
  const hold=fi>=mk.grab&&fi<mk.upEnd+6;
  if(fi<mk.grab){const b=k3p(C,Sq.bill);k3bill(c,[b[0],b[1]-.3],.3);}
  k3doll(c,C,MX,fr.J,fr.F,{blink:k3blink(t),smile:fi>mk.upEnd?.25:0,lw:.34,onHand:hold?{s:'R',f:p=>k3bill(c,p,-.6)}:null});
  if(backF&&fi>mk.upEnd)backF();
  c.restore();
  snow(c,t,.5);
}

// ---------- лист: позы скелета → кукла ----------
function k3sheet(c){
  c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  for(let i=0;i<500;i++){c.fillStyle=`rgba(120,90,60,${.04*rnd(i)})`;c.fillRect(rnd(i+3)*1080,rnd(i+7)*1920,2,2);}
  txt(c,'«3 гота» на скелете Макса',540,70,{font:'900 46px Rub',fill:'#2a1c1b'});
  txt(c,'суставы — anidoodle · шкура — кукла g3 · голова: анфас / профиль / затылок',540,122,{font:'700 24px Rub',fill:'#6b5446'});
  const Po=K3M.poses,Yp=K3M.yuli.poses;
  const row=(y,list,P,s)=>list.forEach(([n,J,F,yaw],i)=>{const x=135+i*270,C=k3cam(yaw||0,J.pelvis[0],J.pelvis[2]);
    c.save();c.translate(x,y);c.scale(s,s);k3floor(c,0,13,.12);k3doll(c,C,P,J,F,{smile:.35,lw:.36});c.restore();
    txt(c,n,x,y+40,{font:'800 26px Rub',fill:'#2a1c1b'});});
  row(770,[['анфас',Po.front.J,Po.front.F],['3/4',Po.q34.J,Po.q34.F],['профиль',Po.side.J,Po.side.F],['спиной',Po.back.J,Po.back.F]],MX,5.6);
  const w=K3M.walk,W=i=>[w[i].J,w[i].F];
  row(1300,[['шаг 1',...W(0),0],['шаг 2',...W(30),0],['сидит',Po.sit.J,Po.sit.F,24],['вес на ноге',Po.contra.J,Po.contra.F]],MX,4.5);
  row(1830,[['Юля · анфас',Yp.front.J,Yp.front.F],['3/4',Yp.q34.J,Yp.q34.F],['профиль',Yp.side.J,Yp.side.F],['спиной',Yp.back.J,Yp.back.F]],YU,4.4);
}

CLIP.draw=(c,t)=>{
  if(K3S==='sheet')return k3sheet(c);
  c.fillStyle='#000';c.fillRect(0,0,1080,1920);
  k3scene(c,t);
};
