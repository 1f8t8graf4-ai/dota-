"use strict";
/* «Александр» v5 — человек (02.12; Андрей: «трапеции без рук и ног», «шеи нет или колбаса», «копья сквозь тело», «солдатики на квадратиках»).
   Одна модель на все размеры и ракурсы: скелет в 3D (метры, y вниз, x — вперёд, z — правый бок), поворот фигуры yaw
   (0 — профиль вправо, −π/2 — к нам лицом, +π/2 — спиной, π — профиль влево). Каждая часть тела — объём («лофт»): по оси
   идут сечения-эллипсы, на экран попадает их край, поэтому рука сбоку и рука спереди — одна и та же рука. Рисуется плоско,
   с одним светом сцены (shp), как остальной ролик. Кисти держат оружие в кулаке, копьё рисуется на глубине своей руки.
   man5(c,x,y,k,yaw,P,C,o): x,y — точка на земле под тазом, k — пикселей на метр (рост 1,78 м), P — поза (p5*), C — костюм (COS5). */
const HB5={pel:.99,hipW:.088,th:.445,sn:.43,ank:.075,foot:.165,heel:.045,shY:1.455,shW:.188,neckB:1.505,ua:.295,fa:.262,hand:.185,neck:.095,headH:.235};
const v3add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],v3sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],v3mul=(a,k)=>[a[0]*k,a[1]*k,a[2]*k],v3len=a=>Math.hypot(a[0],a[1],a[2]);
const v3lerp=(a,b,u)=>[lp(a[0],b[0],u),lp(a[1],b[1],u),lp(a[2],b[2],u)],v3unit=a=>{const l=v3len(a)||1;return [a[0]/l,a[1]/l,a[2]/l];};
const v3cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],v3dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
// двухзвенная цепь в 3D: корень, цель, длины, куда гнётся средний сустав (pole)
function ik3(a,t,l1,l2,pole){let d=v3sub(t,a),L=v3len(d);const mx=(l1+l2)*.999,mn=Math.abs(l1-l2)*1.01+1e-4;if(L>mx){d=v3mul(d,mx/L);L=mx;t=v3add(a,d);}if(L<mn){d=v3mul(v3unit(d),mn);L=mn;t=v3add(a,d);}
  const u=v3unit(d),cs=cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1),h=Math.sqrt(1-cs*cs)*l1;let p=v3sub(pole,v3mul(u,v3dot(pole,u)));if(v3len(p)<1e-6)p=[0,-1,0];p=v3unit(p);
  return [v3add(v3add(a,v3mul(u,cs*l1)),v3mul(p,h)),t];}
// поворот вокруг оси y на угол a (локальные координаты): x вперёд, z вправо
const rotY=(p,a)=>{const c=Math.cos(a),s=Math.sin(a);return [p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c];};
const rotZ=(p,a,o=[0,0,0])=>{const c=Math.cos(a),s=Math.sin(a),x=p[0]-o[0],y=p[1]-o[1];return [o[0]+x*c-y*s,o[1]+x*s+y*c,p[2]];};

/* ---------- позы (локально, метры; земля y=0, вверх — минус) ---------- */
// P: pel (сдвиг таза), lean (наклон корпуса вперёд), side (вбок), twist (плечи против таза), footL/footR (лодыжки), toeL/toeR (наклон стопы),
//    handL/handR (кисти, или null — висят), elbL/elbR (куда локоть), grip (что в руках), hYaw/hPitch/hTilt (голова), mouth, blink…
function p5stand(o={}){const st=o.st??.085;return Object.assign({pel:[0,-(HB5.pel+.004-(o.cr||0)),.025],lean:o.lean??.03,side:-.035,twist:.06,
  footL:[(o.fl??.07),-HB5.ank,-st-.02],footR:[(o.fr??-.02),-HB5.ank,st*.7],toeL:.08,toeR:0,hYaw:0,hPitch:0,hTilt:.04,armL:.06,armR:-.03},o);}
function p5walk(t,o={}){const T=o.T||1.0,v=o.v??1.3,ph=(t/T)%1,str=v*T/2,lift=o.lift??.09,P=p5stand(o);
  const leg=(q)=>{const u=(ph+q)%1;if(u<.5){const k=u/.5;return [[lp(str/2,-str/2,k),-HB5.ank,0],0];}const k=(u-.5)/.5,e=k*k*(3-2*k);return [[lp(-str/2,str/2,e),-HB5.ank-lift*Math.sin(Math.PI*k),0],-.35*Math.sin(Math.PI*k)];};
  const [aL,tL]=leg(0),[aR,tR]=leg(.5);aL[2]=-.095;aR[2]=.095;P.footL=aL;P.footR=aR;P.toeL=tL;P.toeR=tR;
  P.pel=[0,-HB5.pel+.02+.018*Math.cos(TAU*ph*2),0];P.lean=o.lean??.05;P.twist=.12*Math.sin(TAU*ph);
  const sw=a=>.32*Math.sin(TAU*(ph+a));if(!o.handL)P.swL=sw(.5);if(!o.handR)P.swR=sw(0);return P;}
function p5kneel(u,o={}){const P=p5stand(o),e=ss(0,1,u);P.pel=[lp(0,-.06,e),-lp(HB5.pel,.53,e),0];P.footL=[lp(.07,.36,e),-HB5.ank,-.11];P.footR=[lp(-.02,-.36,e),lp(-HB5.ank,-.1,e),.11];
  P.toeR=lp(0,-.95,e);P.toeL=0;P.side=0;P.twist=0;P.lean=lp(.03,.16+(o.bow||0),e);P.hPitch=lp(0,.25+(o.bow||0)*.6,e);P.hTilt=0;P.kneeR=1;return P;}

/* ---------- скелет: поза → точки в локальных координатах ---------- */
function rig5(P,o={}){const J={},kid=o.kid||1,sc=v=>v*kid;
  J.pel=P.pel.slice();const lean=P.lean||0,side=P.side||0;
  const up=[Math.sin(lean),-Math.cos(lean)*Math.cos(side),Math.sin(side)];
  J.hipL=v3add(J.pel,rotY([0,.055,-HB5.hipW*kid],0));J.hipR=v3add(J.pel,[0,.055,HB5.hipW*kid]);
  J.chest=v3add(J.pel,v3mul(up,sc(.34)));J.neckB=v3add(J.pel,v3mul(up,sc(HB5.neckB-HB5.pel)));
  const tw=P.twist||0,shOff=s=>rotY([-.01,0,s*HB5.shW*kid],tw);
  J.shL=v3add(v3add(J.pel,v3mul(up,sc(HB5.shY-HB5.pel))),shOff(-1));J.shR=v3add(v3add(J.pel,v3mul(up,sc(HB5.shY-HB5.pel))),shOff(1));
  // ноги: колено вперёд
  for(const s of ['L','R']){const hip=J['hip'+s],foot=P['foot'+s].slice(),[kn,an]=ik3(hip,foot,sc(HB5.th),sc(HB5.sn),[1,0,s==='L'?-.12:.12]);J['knee'+s]=kn;J['ank'+s]=an;
    const ta=P['toe'+s]||0;J['toe'+s]=v3add(an,[Math.cos(ta)*sc(HB5.foot),-Math.sin(ta)*sc(HB5.foot)+HB5.ank*.55,0]);J['heel'+s]=v3add(an,[-sc(HB5.heel)*Math.cos(ta),HB5.ank*.6,0]);}
  // руки: либо к цели, либо висят с размахом
  for(const s of ['L','R']){const sh=J['sh'+s],sd=s==='L'?-1:1;let tgt=P['hand'+s];
    if(!tgt){const sw=P['sw'+s]||0,a=(P['arm'+s]||0)+sw;tgt=v3add(sh,[Math.sin(a)*sc(.53)+.03,Math.cos(a)*sc(.53)+.01,sd*.012]);}
    const pole=P['elb'+s]||[-1,.1,sd*.18],[el,wr]=ik3(sh,tgt,sc(HB5.ua),sc(HB5.fa),pole);J['el'+s]=el;J['wr'+s]=wr;
    const hd=P['hdir'+s]||v3unit(v3sub(wr,el));J['ht'+s]=v3add(wr,v3mul(hd,sc(HB5.hand)*.62));}
  // голова: от основания шеи вверх-вперёд
  const hs=o.hs||1.16,nk=[Math.sin(lean+(P.hPitch||0)*.4)*.25,-1,0];J.head=v3add(J.neckB,v3mul(v3unit(nk),sc(HB5.neck*.92+.105*hs)));J.hs=hs;
  return J;}

/* ---------- проекция ---------- */
function prj5(x,y,k,yaw){const c=Math.cos(yaw),s=Math.sin(yaw);return p=>[x+(p[0]*c+p[2]*s)*k,y+p[1]*k,-p[0]*s+p[2]*c];}
// лофт по цепочке: точки 3D + радиусы → контур на экране (через pL)
function loft5(pr,pts,rad,k,cap=1){const q=pts.map(pr),ws=rad.map(r=>Math.max(.6,r*2*k));return {path:pL(q.map(p=>[p[0],p[1]]),ws,cap,1),z:q.reduce((a,p)=>a+p[2],0)/q.length,q};}
// выборка по сегменту с профилем радиуса и смещением (выпуклость мышцы вперёд/назад)
function seg5(a,b,prof,n,bulge){const P=[],R=[];for(let i=0;i<=n;i++){const u=i/n;let p=v3lerp(a,b,u);if(bulge)p=v3add(p,v3mul(bulge[0],bulge[1](u)));P.push(p);R.push(prof(u));}return [P,R];}
const prf=(pts)=>u=>{for(let i=1;i<pts.length;i++)if(u<=pts[i][0]){const a=pts[i-1],b=pts[i],t=(u-a[0])/(b[0]-a[0]||1);return lp(a[1],b[1],t*t*(3-2*t));}return pts[pts.length-1][1];};
const PR_TH=prf([[0,.1],[.25,.088],[.7,.066],[.92,.05],[1,.047]]),PR_SN=prf([[0,.047],[.12,.054],[.3,.061],[.62,.042],[.88,.03],[1,.031]]);
const PR_UA=prf([[0,.062],[.25,.054],[.55,.05],[1,.037]]),PR_FA=prf([[0,.04],[.22,.047],[.6,.036],[1,.027]]);

/* ---------- костюмы ---------- */
// skin, hair, beard, tun (туника), tunL (подол над коленом, м), body ('lino'|'cuir'|'robe'|'bare'), pter (птеруги), grv (поножи), san (сандалии),
// helm ('phry'|'boeo'|'attic'|'tiara'|'nemes'|'laurel'|null), crest, plume, shield, spear, sword, sleeves, trous, cape (цвет; ткань — отдельно)
const COS5={
  alex:{skin:'#e3ad80',hair:'#e2b04c',tun:'#b81e2a',body:'lino',lino:'#efe6d4',pter:'#efe6d4',pterB:'#b81e2a',grv:'#c99540',san:'#6a3a1e',helm:'boeo',crest:'#c0282e',wings:'#f4efe8',helmC:'#d29a3c',sword:'hip',eye:'#3b5fa8'},
  mac:{skin:'#d39c6c',hair:'#5a3a22',beard:'#6a4a2e',tun:'#a82a2a',body:'lino',lino:'#e8dcc4',pter:'#e8dcc4',pterB:'#a82a2a',grv:'#b5853a',san:'#5a3018',helm:'phry',helmC:'#c48a3a',crest:'#a82a2a',shield:'#c48a3a',spear:{l:4.2}},
  pers:{skin:'#c99064',hair:'#24140c',beard:'#24140c',tun:'#d6a43a',body:'robe',robe:'#d6a43a',trim:'#6a2a6a',sleeves:'#7a3478',trous:'#6a2a6a',san:'#3a2014',helm:'tiara',helmC:'#efe2c4',spear:{l:2.4},shieldW:'#8a6a3a'},
  egy:{skin:'#b8794a',hair:'#1a100a',tun:'#f2ece0',body:'bare',kilt:'#f2ece0',san:'#7a4a24',helm:'nemesS',helmC:'#f2ece0'},
  gen:{skin:'#d8a274',hair:'#3a2416',beard:'#3a2416',tun:'#5a2a4a',body:'cuir',cuir:'#c9963e',pter:'#5a2a4a',pterB:'#d8b060',grv:'#c9963e',san:'#5a3018',helm:null,sword:'hip'}};

/* ---------- кисть и стопа ---------- */
function hand5(c,pr,wr,ht,k,col,o={}){const a=pr(wr),b=pr(ht),dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),r=Math.max(1.2,.047*k);c.save();c.translate(a[0],a[1]);c.rotate(Math.atan2(dy,dx));
  // кулак: ладонь + пальцы скруглены, большой палец сверху
  const len=Math.max(L,r*1.2);if(o.relax){fl(c,pS([[-r*.2,-r*.8],[len*.55,-r*.95],[len*1.05,-r*.55],[len*1.18,0],[len*1.05,r*.5],[len*.55,r*.85],[-r*.2,r*.75]],1),col,{d:.32,ib:r*.6,id:r*.3,rb:r*.3,rd:r*.25});
    if(r>3){c.strokeStyle=rgba('#3a1a10',.25);c.lineWidth=Math.max(.5,r*.1);c.beginPath();c.moveTo(len*.55,-r*.25);c.lineTo(len*1.1,-r*.15);c.moveTo(len*.55,r*.25);c.lineTo(len*1.1,r*.18);c.stroke();}
    fl(c,pE(len*.35,-r*.7,r*.28,r*.5,-.2),mixh(col,'#000000',.05),{d:.25});}
  else if(o.open){fl(c,pS([[0,-r*.9],[len*.55,-r*1.05],[len*1.15,-r*.6],[len*1.25,0],[len*1.12,r*.62],[len*.55,r*1.0],[0,r*.85]],1),col,{d:.3,ib:r*.6,id:r*.3,rb:r*.3,rd:r*.25});
    fl(c,pS([[len*.25,-r*.7],[len*.62,-r*1.55],[len*.78,-r*1.4],[len*.58,-r*.65]],1),col,{d:.25,ib:r*.4,id:r*.2});}
  else{fl(c,pS([[-r*.2,-r*.85],[len*.7,-r*1.05],[len*1.02,-r*.55],[len*1.02,r*.55],[len*.7,r*1.0],[-r*.2,r*.85]],1),col,{d:.32,ib:r*.6,id:r*.3,rb:r*.3,rd:r*.25});
    if(r>3){c.strokeStyle=rgba('#3a1a10',.35);c.lineWidth=Math.max(.6,r*.12);c.beginPath();for(const u of [.45,.62,.8]){c.moveTo(len*u,r*.25);c.lineTo(len*u+r*.15,r*.95);}c.stroke();}
    fl(c,pE(len*.42,-r*.62,r*.55,r*.32,-.35),mixh(col,'#ffffff',.06),{d:.2});}
  c.restore();}
function foot5(c,pr,an,toe,heel,k,col,sandal){const d=v3unit(v3sub(toe,heel)),side=v3unit(v3cross(d,[0,-1,0])),up=v3cross(side,d),r=Math.max(1,.04*k);
  const at=(f,u,s2)=>pr(v3add(v3add(v3add(heel,v3mul(d,f)),v3mul(up,u)),v3mul(side,s2)));const L=v3len(v3sub(toe,heel));
  const pts=[at(0,.0,0),at(.02,.05,0),at(L*.35,.075,0),at(L*.62,.05,.0),at(L*.62,.01,.045),at(L*.62,.01,-.045),at(L,.015,.025),at(L,.015,-.02),at(L*.95,.0,0),at(L*.3,-.005,.035),at(L*.3,-.005,-.03),at(.01,-.002,.025),at(.01,-.002,-.025)];
  const h=hull2(pts.map(p=>[p[0],p[1]]));
  if(sandal&&r>2.2){const sole=hull2([at(-.005,-.012,.04),at(-.005,-.012,-.04),at(L+.01,-.012,.035),at(L+.01,-.012,-.03),at(L*.5,-.012,.05),at(L*.5,-.012,-.05)].map(p=>[p[0],p[1]]));c.fillStyle=mixh(sandal,'#000000',.2);c.fill(pS(sole,.6));}
  fl(c,pS(h,.75),col,{d:.32,h:.14,ib:r*.5,id:r*.25,rb:r*.3,rd:r*.2});
  if(sandal&&r>2.2){c.strokeStyle=sandal;c.lineWidth=Math.max(.8,r*.3);c.lineCap='round';const s1=at(L*.55,.04,.05),s2=at(L*.55,.06,-.05),s3=at(.06,.06,.04),s4=at(.06,.06,-.04),ak=pr(v3add(an,[0,-.01,0]));
    c.beginPath();c.moveTo(s1[0],s1[1]);c.lineTo(s2[0],s2[1]);c.moveTo(s3[0],s3[1]);c.lineTo(ak[0],ak[1]);c.lineTo(s4[0],s4[1]);c.stroke();}}
function hull2(p){p=p.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];for(const q of p){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q);}
  for(let i=p.length-1;i>=0;i--){const q=p[i];while(up.length>=2&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q);}up.pop();lo.pop();return lo.concat(up);}

/* ---------- голова (средний и мелкий размер; крупные лица — face5) ---------- */
// yaw — куда смотрит голова (как у фигуры), tilt — наклон, r — пикселей в метре; C — костюм; o.mouth (0..1), o.blink
function head5(c,x,y,k,yaw,tilt,C,o={}){const R=.118*k*(o.hs||1);if(R<.6)return;c.save();c.translate(x,y);c.rotate(tilt||0);
  const sY=Math.sin(yaw),cY=Math.cos(yaw),fx=cY,front=-sY; // fx: насколько голова смотрит вправо (+) / влево (−); front: к нам (1) / от нас (−1)
  const sk=C.skin||'#d4a070',hair=C.hair||'#3a2416',side=Math.abs(fx);
  // череп и лицо: овал + челюсть вперёд по направлению взгляда
  const jw=R*(.78-.12*side),jx=fx*R*.32,head=pS([[-R*.82,-R*.18],[-R*.72,-R*.78],[0,-R*1.02],[R*.72,-R*.78],[R*.82,-R*.18],[jx+jw*.98,R*.28],[jx+jw*.55,R*.82],[jx,R*1.0],[jx-jw*.55,R*.82],[jx-jw*.98,R*.28]].map(p=>[p[0]+(Math.abs(p[0])<R*.9?0:0),p[1]]),.85);
  // ухо: видно, когда голова повёрнута боком
  if(side>.25&&front<.85){const ex=-fx*R*.12,ey=R*.08;fl(c,pE(ex,ey,R*.17,R*.25),mixh(sk,'#7a3a2a',.12),{d:.3,ib:R*.15,id:R*.08,r:.1});}
  fl(c,head,sk,{d:.34,h:.18,i:.22,ib:R*.32,id:R*.16,r:.18,rb:R*.12,rd:R*.08});
  // нос: в профиль — выступ, в три четверти — тень сбоку
  const nX=fx*R*(side>.6?.96:.58)+(-sY*0),nY=R*.2;
  if(side>.55){fl(c,pS([[fx*R*.72,-R*.02],[fx*R*1.0,R*.22],[fx*R*.98,R*.3],[fx*R*.78,R*.34]],.6),sk,{d:.25,ib:R*.1,id:R*.05});}
  else if(R>4){c.fillStyle=rgba(mixh(sk,'#4a2014',.5),.42);c.beginPath();c.ellipse(fx*R*.36+(fx>=0?-1:1)*R*.06,R*.18,R*.07,R*.2,0,0,TAU);c.fill();
    c.fillStyle=rgba('#3a1610',.5);c.beginPath();c.ellipse(fx*R*.36,R*.33,R*.08,R*.035,0,0,TAU);c.fill();}
  // глаза: ниже середины головы, миндаль под тяжёлым веком; маленькие — тёмный штрих
  const eyes=[];if(front>-.2){const ex=R*.33,cnt=side>.62?1:2;for(const s of [-1,1]){const lx=s*ex*cY*0+(-s*ex)*Math.sin(yaw+Math.PI/2)*0;}
    const pos=s=>{const a=yaw+s*.55;return [ -Math.sin(-a+0)*0+Math.cos(a)*R*.62*0,0];};}
  const eyeAt=s=>{// s: −1 левый, +1 правый глаз; точка на эллипсоиде головы
    const lat=s*.42,dirx=Math.cos(yaw)*Math.cos(lat)-Math.sin(yaw)*Math.sin(lat)*0,dz=-Math.sin(yaw)*Math.cos(lat)+Math.cos(yaw)*Math.sin(lat)*0;
    const px=R*.82*(Math.cos(yaw)*.62+(s*Math.sin(lat))*(-Math.sin(yaw))),vis=(-Math.sin(yaw))*Math.cos(lat)+Math.cos(yaw)*Math.sin(lat)*s*0;return [px,vis];};
  for(const s of [-1,1]){const lat=s*.62,ang=yaw+lat; // направление глаза на окружности головы (вид сверху)
    const ex=Math.cos(ang)*R*.80,ez=-Math.sin(ang);if(ez<-.15)continue;eyes.push([ex,ez]);}
  const eh=Math.max(.7,R*.085),ew=Math.max(1,R*.19);
  for(const [ex,ez] of eyes){const ey=-R*.02,sq=Math.max(.25,ez+.2),w=ew*sq;
    if(R<7){c.fillStyle='#1a0e0a';c.beginPath();c.ellipse(ex,ey,Math.max(.6,w*.55),Math.max(.5,eh*.55),0,0,TAU);c.fill();continue;}
    // тень глазницы, миндаль, верхнее веко
    c.fillStyle=rgba(mixh(sk,'#3a1810',.55),.35);c.beginPath();c.ellipse(ex,ey-eh*.4,w*1.15,eh*1.6,0,0,TAU);c.fill();
    if(!o.blink){c.fillStyle='#f0e6dc';c.beginPath();c.moveTo(ex-w,ey);c.quadraticCurveTo(ex,ey-eh*1.25,ex+w,ey);c.quadraticCurveTo(ex,ey+eh*.85,ex-w,ey);c.fill();
      c.save();c.clip();c.fillStyle=C.eye||'#2a1a10';c.beginPath();c.arc(ex+fx*w*.18,ey+eh*.1,eh*.95,0,TAU);c.fill();c.fillStyle='#0c0604';c.beginPath();c.arc(ex+fx*w*.18,ey+eh*.1,eh*.45,0,TAU);c.fill();c.restore();}
    c.strokeStyle=rgba('#2a1208',.9);c.lineWidth=Math.max(.7,eh*.42);c.lineCap='round';c.beginPath();c.moveTo(ex-w*1.05,ey+eh*.05);c.quadraticCurveTo(ex,ey-eh*(o.blink?.0:1.3),ex+w*1.05,ey+eh*.05);c.stroke();
    // бровь: низко и прямо
    c.strokeStyle=rgba(mixh(hair,'#000000',.2),.9);c.lineWidth=Math.max(.8,eh*.55);c.beginPath();c.moveTo(ex-w*1.1,ey-eh*2.1);c.lineTo(ex+w*1.1,ey-eh*2.3+(o.worry||0)*eh*.8*(ex>0?1:-1));c.stroke();}
  // рот
  if(front>-.1&&R>4){const mx=fx*R*.44,my=R*.56,mw=R*(.2-.08*side),mo=(o.mouth||0)*R*.14;c.fillStyle=rgba('#4a1a14',.85);c.beginPath();c.ellipse(mx,my+mo*.3,mw,Math.max(.5,R*.022+mo*.5),0,0,TAU);c.fill();
    if(mo>R*.04){c.fillStyle='#f2e8de';c.fillRect(mx-mw*.7,my-mo*.15,mw*1.4,mo*.32);}}
  // волосы / борода / шлем
  if(C.beard)fl(c,pS([[jx-jw*.95,R*.15],[jx-jw*.7,R*.62],[jx,R*1.08],[jx+jw*.7,R*.62],[jx+jw*.95,R*.15],[jx+jw*.6,R*.42],[jx,R*.5],[jx-jw*.6,R*.42]],.8),C.beard,{d:.3,ib:R*.2,id:R*.1});
  helm5(c,R,fx,front,C,o);
  c.restore();}
function helm5(c,R,fx,front,C,o){const hc=C.helmC||'#c8903a',hair=C.hair||'#3a2416';
  const capPath=(y0)=>pS([[-R*.9,y0],[-R*.86,-R*.62],[-R*.3,-R*1.08],[R*.3,-R*1.08],[R*.86,-R*.62],[R*.9,y0],[R*.55,y0-R*.18],[0,y0-R*.28],[-R*.55,y0-R*.18]],.8);
  if(!C.helm||C.helm==='laurel'){fl(c,pS([[-R*.92,R*.05],[-R*.9,-R*.66],[-R*.3,-R*1.1],[R*.35,-R*1.08],[R*.86,-R*.7],[R*.84,-R*.18],[R*.5+fx*R*.2,-R*.42],[fx*R*.1,-R*.56],[-R*.5+fx*R*.2,-R*.42],[-fx*R*.5,R*.25]],.8),hair,{d:.3,h:.2,ib:R*.2,id:R*.1,r:.2,rb:R*.1,rd:R*.06});
    if(R>10){c.strokeStyle=rgba(mixh(hair,'#000000',.35),.55);c.lineWidth=R*.04;c.lineCap='round';for(let i=0;i<6;i++){const a=-2.6+i*.42;c.beginPath();c.arc(0,-R*.1,R*(.74+.1*(i%2)),a,a+.35);c.stroke();}}
    if(C.helm==='laurel'){c.fillStyle='#d6b040';for(let i=0;i<8;i++){const a=-2.8+i*.28;c.beginPath();c.ellipse(Math.cos(a)*R*.86,Math.sin(a)*R*.82-R*.05,R*.15,R*.06,a+1.4,0,TAU);c.fill();}}
    return;}
  if(C.helm==='tiara'){fl(c,pS([[-R*.9,-R*.05],[-R*.8,-R*.8],[-R*.2,-R*1.18],[R*.4,-R*1.12],[R*.9,-R*.7],[R*.9,-R*.05],[R*.3,-R*.3],[-R*.3,-R*.3]],.8),hc,{d:.3,ib:R*.2,id:R*.1,r:.15});
    fl(c,pS([[-R*.95,-R*.1],[-R*.7,R*.65],[-R*.3,R*1.1],[R*.3,R*1.1],[R*.7,R*.65],[R*.95,-R*.1],[R*.6,R*.4],[fx*R*.4,R*.25],[-R*.6,R*.4]],.8),hc,{d:.3,ib:R*.2,id:R*.1});return;}
  if(C.helm==='nemesS'){fl(c,pS([[-R*1.0,R*.9],[-R*.95,-R*.6],[0,-R*1.08],[R*.95,-R*.6],[R*1.0,R*.9],[R*.62,R*.3],[R*.68,-R*.3],[-R*.68,-R*.3],[-R*.62,R*.3]],.8),hc,{d:.3,ib:R*.2,id:R*.1});return;}
  // бронзовые шлемы: купол, у фригийского — загнутая вперёд верхушка, у беотийского — широкие поля
  const y0=C.helm==='boeo'?-R*.22:-R*.12;fl(c,capPath(y0),hc,{d:.34,h:.32,i:.2,ib:R*.25,id:R*.12,r:.3,rb:R*.12,rd:R*.08,s:[-R*.3,-R*.75,R*.25,R*.18,.5]});
  if(C.helm==='phry'){fl(c,pS([[-R*.5,-R*.95],[fx*R*.25,-R*1.32],[fx*R*.8+R*.0,-R*1.18],[fx*R*.55,-R*.92]],.8),hc,{d:.3,h:.3,ib:R*.15,id:R*.08});
    if(R>3&&front<.9){fl(c,pS([[fx*R*.42,-R*.2],[fx*R*.78,R*.2],[fx*R*.68,R*.5],[fx*R*.42,R*.25]],.7),hc,{d:.3,ib:R*.1,id:R*.05});}}
  if(C.helm==='boeo')fl(c,pE(0,y0+R*.05,R*1.18,R*.22),mixh(hc,'#000000',.08),{d:.35,ib:R*.15,id:R*.08,r:.25});
  if(C.crest){c.save();c.translate(-fx*R*.05,-R*1.08);c.strokeStyle=C.crest;c.lineCap='round';c.lineWidth=R*.32;c.beginPath();c.arc(-fx*R*.2,R*.42,R*.78,-2.85+Math.max(0,fx)*.4,-.3+Math.min(0,fx)*.4);c.stroke();c.restore();}
  if(C.wings){const bk=fx>=0?-1:1,side2=Math.abs(fx);for(const sd of [-1,1]){const xs=side2>.6?bk*R*(sd<0?.55:.25)-fx*R*.1:sd*R*.84,near=side2>.6&&sd>0;c.save();c.translate(xs,-R*.7);c.rotate(side2>.6?bk*(.55+(sd<0?.18:0)):sd*.28);
    const L2=R*(near?1.25:1.4),q=[[0,0],[R*.16,-L2*.35],[R*.12,-L2*.8],[-R*.02,-L2],[-R*.12,-L2*.7],[-R*.1,-L2*.3]];fl(c,pS(q.map(p=>[p[0]*(side2>.6?1:sd),p[1]]),.9),near?mixh(C.wings,'#d8c8b8',.15):C.wings,{d:.22,h:.25,ib:R*.08,id:R*.04,r:.25});
    if(R>12){c.strokeStyle=rgba('#a89888',.45);c.lineWidth=R*.025;for(let i=1;i<6;i++){const v=i/6;c.beginPath();c.moveTo(0,-L2*v*.9);c.lineTo((side2>.6?1:sd)*R*.12,-L2*v*.9-R*.12);c.stroke();}}c.restore();}}
  if(C.plume){for(const [dx,a,h] of [[-.42,-1.05,.95],[-.12,-1.3,1.1],[.2,-1.55,.9]]){c.save();c.translate(R*dx*(fx>=0?1:-1),-R*.95);c.rotate((a+Math.PI/2)*(fx>=0?1:-1)-Math.PI/2);fl(c,pE(0,-R*.55*h,R*.17,R*.6*h),C.plume,{d:.25,h:.2,ib:R*.1,id:R*.05});c.restore();}}}

/* ---------- торс: сечения по высоте (полуглубина a, полуширина b, сдвиг вперёд f) ---------- */
const TOR5=[[0,.112,.162,0],[.14,.1,.142,.014],[.29,.128,.178,.032],[.41,.12,.21,.012],[.455,.1,.19,.005],[.485,.07,.12,0],[.5,.058,.066,0]];
const TOR5L=[[0,.118,.17,0],[.14,.11,.166,.014],[.29,.126,.18,.03],[.41,.12,.2,.012],[.455,.1,.186,.005],[.485,.07,.12,0],[.5,.058,.066,0]];
function torso5(pr,J,k,yaw,o={}){const TT=o.lino?TOR5L:TOR5;const c2=Math.cos(yaw),s2=Math.sin(yaw),up=v3unit(v3sub(J.neckB,J.pel)),L=v3len(v3sub(J.neckB,J.pel)),fw=v3unit(v3cross([0,0,1],up)).map(v=>-v);
  const ctr=[],ws=[];for(const [h,a,b,f] of TT){const p=v3add(v3add(J.pel,v3mul(up,h/.5*L)),[f,0,0]),q=pr(p),ext=Math.hypot(a*c2,b*s2)*(o.wide||1);ctr.push([q[0],q[1]]);ws.push(ext*2*k);}
  return {path:pL(ctr,ws,.18,1),ctr,ws};}

/* ---------- человек ---------- */
function man5(c,x,y,k,yaw,P,C,o={}){
  // цельная фигура (02.12, Gemini): все куски плоскими цветами в один слой, мягкие тени перекрытий, затем один свет и одна кромка по силуэту
  if(!o.raw&&!window.FLAT5&&!o.shaded&&typeof formFlat==='function'){const J0=rig5(P,{kid:o.kid||1,hs:o.hs}),pr0=prj5(x,y,k,yaw);let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    const ext=(p,r)=>{const q=pr0(p);x0=Math.min(x0,q[0]-r);x1=Math.max(x1,q[0]+r);y0=Math.min(y0,q[1]-r);y1=Math.max(y1,q[1]+r);};
    for(const v of Object.values(J0))if(Array.isArray(v)&&v.length===3&&typeof v[0]==='number')ext(v,.14*k);ext(J0.head,.46*k*(J0.hs||1));
    const W2=o.weapon;if(W2){const s=W2.hand||'R',g=v3lerp(J0['wr'+s],J0['ht'+s],.55);if(W2.type==='spear'){const d=v3unit(W2.dir||[.08,-1,0]),L=W2.l||(C.spear&&C.spear.l)||2.6,bk=W2.back??.35;ext(v3add(g,v3mul(d,-L*bk)),.05*k);ext(v3add(g,v3mul(d,L*(1-bk)+.25)),.08*k);}else ext(g,.7*k);}
    if(C.sword==='hip')ext(v3add(J0.pel,[-.45,.78,-.35]),.12*k);
    if(!o.noShadow){const g=pr0([J0.pel[0],0,J0.pel[2]]);gsh(c,g[0],y,Math.max(.5,.42*k),Math.max(.5,.08*k),.42);}
    const q=Object.assign({},o,{raw:1,noShadow:1});let out=null;
    formFlat(c,[x0,y0,x1,y1],g=>{out=man5(g,x,y,k,yaw,P,C,q);},Object.assign({d:0,h:0,v:0,i:.3,r:0,ib:.05*k,id:.024*k,rb:.016*k,rd:.012*k,ao:.24,aoBlur:Math.max(1,.02*k),aoOff:.01*k},o.light||{}));
    return out;}
  const kid=o.kid||1,J=rig5(P,{kid,hs:o.hs}),pr=prj5(x,y,k,yaw),sk=C.skin||'#d4a070',F={d:.3,h:.16,i:.16,r:.24};
  const sc=v=>Math.max(.5,v*k),F2=r=>Object.assign({ib:sc(.03*r),id:sc(.015*r),rb:sc(.012*r),rd:sc(.009*r)},F);
  const zOf=pts=>pts.reduce((a,p)=>a+pr(p)[2],0)/pts.length,dk=(col,z)=>z<-.02?mixh(col,'#1a0c10',.24):col;
  const legs={},arms={};for(const s of ['L','R']){legs[s]=zOf([J['hip'+s],J['knee'+s],J['ank'+s]]);arms[s]=zOf([J['sh'+s],J['el'+s],J['wr'+s]]);}
  // выпуклость мышцы: вперёд (+1) или назад (−1) поперёк кости в плоскости ноги
  const bulge=(a,b,amt,prof,sgn)=>{const d=v3unit(v3sub(b,a)),f=v3unit(v3cross(d,[0,0,1]));return [v3mul(f,amt*sgn),prof];};
  const drawLeg=s=>{const hip=J['hip'+s],kn=J['knee'+s],an=J['ank'+s],z=legs[s];
    const [p1,r1]=seg5(hip,kn,PR_TH,7,bulge(hip,kn,.012,u=>Math.sin(Math.PI*u),1)),[p2,r2]=seg5(kn,an,PR_SN,8,bulge(kn,an,.022,u=>Math.sin(Math.PI*Math.min(1,u*1.5)),-1));
    if(C.body!=='robe'||o.legsVis)fl(c,loft5(pr,p1.concat(p2.slice(1)),r1.concat(r2.slice(1)).map(r=>r*kid),k,.6).path,dk(sk,z),F2(1));
    if(C.trous){const [t1,tr]=seg5(hip,v3lerp(kn,an,.9),prf([[0,.09],[.5,.075],[1,.052]]),8);fl(c,loft5(pr,t1,tr.map(r=>r*kid),k,.4).path,dk(C.trous,z),F2(1));}
    if(C.grv){const [g1,gr]=seg5(v3lerp(kn,an,.05),v3lerp(kn,an,.86),PR_SN,6,bulge(kn,an,.017,u=>Math.sin(Math.PI*Math.min(1,u*1.55)),-1));fl(c,loft5(pr,g1,gr.map(r=>r*1.1*kid),k,.35).path,dk(C.grv,z),Object.assign(F2(1),{h:.38,s:null}));}
    if(k>45&&C.body!=='robe'&&!window.FLAT5){const kp=pr(v3add(kn,v3mul(v3unit(v3cross(v3unit(v3sub(an,hip)),[0,0,1])),.03))),kr=sc(.03);c.fillStyle=rgba(mixh(sk,'#ffffff',.3),.35);c.beginPath();c.ellipse(kp[0],kp[1]-kr*.2,kr*.8,kr,0,0,TAU);c.fill();
      c.fillStyle=rgba('#3a1810',.18);c.beginPath();c.ellipse(kp[0],kp[1]+kr*1.1,kr*.9,kr*.35,0,0,TAU);c.fill();}
    foot5(c,pr,an,J['toe'+s],J['heel'+s],k,dk(sk,z),C.san);};
  const drawArm=s=>{const sh=J['sh'+s],el=J['el'+s],wr=J['wr'+s],ht=J['ht'+s],z=arms[s],col=dk(sk,z);
    const [p1,r1]=seg5(sh,el,PR_UA,6,bulge(sh,el,.008,u=>Math.sin(Math.PI*u),-1)),[p2,r2]=seg5(el,wr,PR_FA,6);
    const W=o.weapon,mine=W&&W.hand===s;if(mine&&W.behind!==false)weap5(c,pr,J,s,k,C,W);
    fl(c,loft5(pr,p1.concat(p2.slice(1)),r1.concat(r2.slice(1)).map(r=>r*kid),k,.7).path,col,F2(.9));
    if(C.body==='robe'){const [q1,qr]=seg5(sh,v3lerp(el,wr,.9),prf([[0,.066],[.5,.062],[1,.085]]),7);fl(c,loft5(pr,q1,qr,k,.3).path,dk(C.sleeves||C.robe,z),F2(1));}
    else if(C.body==='lino'||C.body==='cuir'){const [q1,qr]=seg5(v3lerp(sh,el,-.02),v3lerp(sh,el,.5),prf([[0,.068],[1,.058]]),4);fl(c,loft5(pr,q1,qr,k,.1).path,dk(C.tun,z),F2(1));
      if(C.body==='lino'&&k>40&&(!window.FLAT5||Math.abs(Math.cos(yaw))>.45)){const sd=s==='L'?-1:1,zi=sh[2]-sd*.075,path=[[-.11,.06],[-.07,-.045],[0,-.068],[.07,-.04],[.11,.06],[.12,.16]],E1=[],E2=[];for(const [px,py] of path){E1.push(pr([sh[0]+px,sh[1]+py,zi-sd*.05]));E2.push(pr([sh[0]+px,sh[1]+py,zi+sd*.045]));}
        fl(c,pS([...E1,...E2.slice().reverse()],.6),dk(mixh(C.lino||'#efe6d4','#ffffff',.06),z),{d:.3,h:.2,ib:sc(.02),id:sc(.01),r:.2});c.strokeStyle=rgba(C.pterB||'#b81e2a',.6);c.lineWidth=sc(.01);c.beginPath();c.moveTo(E1[5][0],E1[5][1]);c.lineTo(E2[5][0],E2[5][1]);c.stroke();}}
    hand5(c,pr,wr,ht,k,col,{open:o['open'+s],relax:!mine&&!P['hand'+s]});if(mine&&W.behind===false)weap5(c,pr,J,s,k,C,W);};
  // меч на левом бедре: висит вниз-назад на перевязи; глубина — как у бедра
  const swordZ=()=>pr(v3add(J.pel,[-.03,.06,-.16]))[2];
  const drawSword=()=>{const a3=v3add(J.pel,[.02,-.02,-.17]),b3=v3add(a3,[-.4,.74,-.18]),a=pr(a3),b=pr(b3),Lp=Math.hypot(b[0]-a[0],b[1]-a[1])/(.86*k);
    c.save();c.translate(a[0],a[1]);c.rotate(Math.atan2(b[1]-a[1],b[0]-a[0]));c.scale(Math.max(.25,Lp),1);swordA(c,0,0,0,.5*k/150,{L:150});c.restore();};
  const drawBody=()=>{const T=torso5(pr,J,k,yaw,{lino:C.body==='lino'});const nb=pr(J.neckB),hd=pr(J.head),pel=pr(J.pel),body=C.body||'lino';
    const nk=pL([[nb[0],nb[1]+sc(.03)],[lp(nb[0],hd[0],.55),lp(nb[1],hd[1],.55)]],[sc(.128),sc(.112)],.3);fl(c,nk,sk,F2(1));
    if(k>60){c.save();c.clip(nk);c.fillStyle=rgba('#3a1408',.3);c.beginPath();c.ellipse(lp(nb[0],hd[0],.55),lp(nb[1],hd[1],.55)+sc(.015),sc(.075),sc(.04),0,0,TAU);c.fill();c.restore();}
    // юбки: ширина по бёдрам в этом ракурсе, низ — по коленям
    const hipW=Math.hypot(.125*Math.cos(yaw),.18*Math.sin(yaw))*k,kn=[pr(J.kneeL),pr(J.kneeR)],down=v3unit(v3sub(J.pel,J.neckB));
    const skirt=(len,flare,col,o2={})=>{// юбка — усечённый конус вокруг таза (03.12): форма не зависит от шага, ноги видны из-под неё
      const dS=v3unit(v3lerp(down,[0,1,0],.72)),top=pr(v3add(J.pel,v3mul(dS,-.06))),c0=v3add(J.pel,v3mul(dS,-.06)),c1=v3add(J.pel,v3mul(dS,.055+len)),pts=[];
      for(let i=0;i<20;i++){const a=i/20*TAU;pts.push(pr(v3add(c0,[Math.cos(a)*.125,0,Math.sin(a)*.17])));pts.push(pr(v3add(c1,[Math.cos(a)*(.15+.09*flare),0,Math.sin(a)*(.19+.07*flare)])));}
      const h=hull2(pts.map(p=>[p[0],p[1]]));let xl=1e9,xr=-1e9,yb=-1e9;for(const p of h){xl=Math.min(xl,p[0]);xr=Math.max(xr,p[0]);yb=Math.max(yb,p[1]);}
      return {path:pS(h,.55),xl,xr,yb,top,w0:(xr-xl)/2};};
    if((body==='lino'||body==='cuir')&&o.noFarLeg){// v7: всадник — подол мягко лежит на бедре и свисает (без «коробки» птерюг)
      const kn=pr(J.kneeL)[2]>pr(J.kneeR)[2]?J.kneeL:J.kneeR,pl=J.pel,A=(p,dv)=>v3add(p,dv),zz=kn[2];
      const q=[A(pl,[-.14,-.06,0]),A(pl,[.07,-.08,zz*.5]),A(v3lerp(pl,kn,.5),[0,-.06,zz*.3]),A(v3lerp(pl,kn,.7),[.0,.02,zz*.2]),A(v3lerp(pl,kn,.62),[-.02,.13,zz*.2]),A(pl,[-.02,.2,zz*.4]),A(pl,[-.17,.16,0])].map(p=>{const s=pr(p);return [s[0],s[1]];});
      const dp=pS(q,.8);fl(c,dp,C.tun,F2(1));if(k>40){c.save();c.clip(dp);c.strokeStyle=rgba('#000000',.18);c.lineWidth=sc(.01);c.lineCap='round';
        for(let i=1;i<4;i++){const a=v3lerp(v3lerp(pl,kn,.12*i),pl,0),b=v3lerp(pl,kn,.16*i+.05);const s1=pr(A(a,[-.04*i,-.02,0])),s2=pr(A(b,[-.02,.16,zz*.2]));c.beginPath();c.moveTo(s1[0],s1[1]);c.lineTo(s2[0],s2[1]);c.stroke();}
        c.fillStyle=mixh(C.pterB||'#d8a840','#000000',.1);const h1=pr(A(v3lerp(pl,kn,.62),[-.02,.13,zz*.2])),h0=pr(A(pl,[-.02,.2,zz*.4]));c.beginPath();c.moveTo(h0[0],h0[1]);c.lineTo(h1[0],h1[1]);c.lineWidth=sc(.025);c.strokeStyle=C.pterB||'#d8a840';c.stroke();c.restore();}}
    else if(body==='lino'||body==='cuir'){const und=skirt(.30,.22,C.tun);fl(c,und.path,dk(C.tun,0),F2(1));
      for(const [l0,len,fla,sh2] of [[0,.24,.5,0],[.1,.15,.36,.12]]){const S=skirt(len,fla,C.pter);if(k<30){fl(c,S.path,C.pter,F2(1));continue;}
        const n=Math.max(5,Math.round((S.xr-S.xl)/sc(.06)));for(let i=0;i<n;i++){const u0=i/n,u1=(i+1)/n,xa=lp(S.xl,S.xr,u0),xb=lp(S.xl,S.xr,u1),yb2=S.yb+sc(.012)*Math.sin(Math.PI*(u0+u1)/2);
          const sh3=.04+.14*Math.abs(u0+u1-1)**1.5+(i%2?.04:0)+sh2,w2=xb-xa-sc(.005);c.fillStyle=mixh(C.pter,'#2a1810',sh3);c.beginPath();c.roundRect(xa+sc(.0025),S.top[1],w2,yb2-S.top[1],[0,0,w2*.35,w2*.35]);c.fill();
          c.fillStyle=mixh(C.pterB||'#b81e2a','#000000',sh3*.6);c.beginPath();c.roundRect(xa+sc(.0025),yb2-sc(.024),w2,sc(.024),[0,0,w2*.35,w2*.35]);c.fill();}}}
    if(body==='robe'){const R=skirt(.82,.5,C.robe);fl(c,R.path,dk(C.robe,0),F2(1.2));if(k>40){c.save();c.clip(R.path);c.strokeStyle=rgba('#3a2008',.22);c.lineWidth=sc(.012);
        for(let i=1;i<6;i++){const xx=lp(R.xl,R.xr,i/6);c.beginPath();c.moveTo(lp(R.top[0],xx,.3),R.top[1]+sc(.1));c.lineTo(xx,R.yb);c.stroke();}
        c.fillStyle=C.trim||'#6a2a6a';c.fillRect(R.xl,R.yb-sc(.05),R.xr-R.xl,sc(.04));c.fillStyle=rgba('#f6e6b0',.75);for(let i=0;i<9;i++){c.beginPath();c.arc(lp(R.xl,R.xr,(i+.5)/9),R.yb-sc(.03),sc(.008),0,TAU);c.fill();}c.restore();}}
    if(body==='bare'){const K=skirt(.33,.3,C.kilt);fl(c,K.path,C.kilt||'#f2ece0',F2(1));if(k>40){c.save();c.clip(K.path);c.strokeStyle=rgba('#6a5a40',.25);c.lineWidth=sc(.006);
        for(let i=1;i<9;i++){const xx=lp(K.xl,K.xr,i/9);c.beginPath();c.moveTo(lp(K.top[0]-K.w0,K.top[0]+K.w0,i/9),K.top[1]);c.lineTo(xx,K.yb);c.stroke();}c.restore();}}
    const tc=body==='robe'?C.robe:body==='bare'?sk:body==='cuir'?C.cuir:(C.lino||C.tun);
    fl(c,T.path,tc,Object.assign(F2(1.4),{d:.34,h:body==='cuir'?.36:.2}));
    c.save();c.clip(T.path);const ch=pr(J.chest),fr=Math.max(0,-Math.sin(yaw)),side=Math.abs(Math.cos(yaw));
    if(body==='lino'&&k>36){// льняной панцирь: пояс, плечевые клапаны, узор по краю
      c.fillStyle=C.pterB||'#b81e2a';c.fillRect(ch[0]-sc(.5),pel[1]-sc(.105),sc(1),sc(.035));
      for(const sd of ['L','R']){const sh3=J['sh'+sd],a=pr(v3add(sh3,[-.08,-.02,0])),b=pr(v3add(sh3,[.06,.16,sd==='L'?.06:-.06])),mid=pr(v3add(sh3,[0,-.04,0]));if(Math.abs(a[0]-b[0])<sc(.01)&&Math.abs(a[1]-b[1])<sc(.01))continue;
        c.strokeStyle=mixh(C.lino||'#efe6d4','#ffffff',.1);c.lineWidth=sc(.07);c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(mid[0],mid[1],b[0],b[1]);c.stroke();c.strokeStyle=rgba('#7a6a50',.35);c.lineWidth=sc(.006);c.stroke();}}
    if(body==='cuir'&&k>36){c.strokeStyle=rgba('#5a3410',.45);c.lineWidth=sc(.011);const cx=lp(ch[0],pr(v3add(J.chest,[.12,0,0]))[0],fr*0+.0);
      for(const sd of [-1,1]){c.beginPath();c.ellipse(cx+sd*sc(.07)*fr,ch[1]-sc(.03),sc(.075)*Math.max(.3,fr),sc(.045),0,.15,Math.PI-.15);c.stroke();}
      c.beginPath();c.moveTo(cx,ch[1]+sc(.03));c.lineTo(cx,pel[1]-sc(.12));c.stroke();for(let i=0;i<3;i++){c.beginPath();c.moveTo(cx-sc(.06)*fr,ch[1]+sc(.08+i*.06));c.lineTo(cx+sc(.06)*fr,ch[1]+sc(.08+i*.06));c.stroke();}}
    if(body==='robe'&&k>30){c.fillStyle=C.trim||'#6a2a6a';c.fillRect(ch[0]-sc(.025),ch[1]-sc(.25),sc(.05),sc(.9));c.fillRect(ch[0]-sc(.4),pel[1]-sc(.09),sc(.8),sc(.03));}
    if(body==='bare'&&k>60){c.strokeStyle=rgba('#5a2a14',.25);c.lineWidth=sc(.008);c.beginPath();c.ellipse(ch[0],ch[1]-sc(.02),sc(.08)*Math.max(.3,fr),sc(.04),0,.3,Math.PI-.3);c.stroke();}
    c.restore();
    if(C.sword==='hip'&&k>30){const a=pr(v3add(J.shR,[.02,-.02,0])),b=pr(v3add(J.pel,[.0,-.02,-.17]));c.save();c.clip(T.path);c.strokeStyle='#4a2a16';c.lineWidth=sc(.035);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.strokeStyle=rgba('#ffffff',.12);c.lineWidth=sc(.008);c.stroke();c.restore();}};
  const drawHead=()=>{const hd=pr(J.head),hs=.235*k*kid*J.hs;const F5=window.FLAT5,ao0=F5?F5.ao:0;
    if(F5&&F5.ao>0){const [lx,ly]=ldir(c);c.save();c.globalCompositeOperation='source-atop';c.filter=`blur(${F5.blur*1.6}px)`;c.fillStyle=rgba(F5.aoc,F5.ao*1.1);c.beginPath();c.ellipse(hd[0]-lx*F5.off*1.5,hd[1]-ly*F5.off*1.5+hs*.12,hs*.5,hs*.62,0,0,TAU);c.fill();c.restore();F5.ao=0;}
    try{
    if(hs>=26&&typeof face5==='function'){const hm={boeo:1,phry:'phry',tiara:'hood',nemesS:'nemes'}[C.helm]||null;face5(c,hd[0],hd[1],hs,o.t||0,{yaw:yaw+Math.PI/2+(P.hYaw||0),tilt:P.hTilt||0,pitch:(P.hPitch||0)*.6-.08,skin:C.skin,hair:C.hair,hairStyle:C.hairStyle||(C.helm==='boeo'?'anastole':'short'),beard:C.beard,beardStyle:C.beardStyle,eyeC:C.eye,helm:hm,helmC:C.helmC,crest:C.crest,wings:C.wings,stripe:'#2a4a8a',mouth:P.mouth,worry:P.worry,look:P.look,stern:P.stern,ph:o.ph||0,marble:C.marble,stone:C.stone,crown:C.crown,laurel:C.laurel,pale:P.pale,fear:P.fear,blink:P.blink,frost:P.frost,crack:C.crack});}
    else head5(c,hd[0],hd[1],k*kid,yaw+(P.hYaw||0),(P.hTilt||0),C,{mouth:P.mouth,blink:P.blink,worry:P.worry,hs:J.hs,look:P.look});}finally{if(F5)F5.ao=ao0;}};
  if(!o.noShadow){const g=pr([J.pel[0],0,J.pel[2]]);gsh(c,g[0],y,sc(.42),sc(.08),.42);}
  const lo=['L','R'].sort((a,b)=>legs[a]-legs[b]),ao=['L','R'].sort((a,b)=>arms[a]-arms[b]),swz=C.sword==='hip'?swordZ():null;
  for(const s of ao)if(arms[s]<-.05)drawArm(s);
  if(swz!==null&&swz<-.03)drawSword();
  for(const s of lo)if(!(o.noFarLeg&&s===lo[0]))drawLeg(s);
  drawBody();
  if(swz!==null&&swz>=-.03)drawSword();
  for(const s of ao)if(arms[s]>=-.05)drawArm(s);
  drawHead();
  return {J,pr};}

/* ---------- оружие ---------- */
function weap5(c,pr,J,s,k,C,w){const wr=J['wr'+s],ht=J['ht'+s],g=v3lerp(wr,ht,.55);
  if(w.type==='spear'){const dir=v3unit(w.dir||[.08,-1,0]),L=w.l||(C.spear&&C.spear.l)||2.6,a=pr(v3add(g,v3mul(dir,-L*(w.back??.35)))),b=pr(v3add(g,v3mul(dir,L*(1-(w.back??.35)))));
    c.strokeStyle='#3e2618';c.lineWidth=Math.max(1,.028*k);c.lineCap='round';c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
    const ux=(b[0]-a[0]),uy=(b[1]-a[1]),ul=Math.hypot(ux,uy)||1,nx=-uy/ul,ny=ux/ul,hl=Math.max(3,.2*k),hw=Math.max(1.2,.035*k);
    c.fillStyle='#d8dee8';c.beginPath();c.moveTo(b[0]+ux/ul*hl,b[1]+uy/ul*hl);c.lineTo(b[0]+nx*hw,b[1]+ny*hw);c.lineTo(b[0]-ux/ul*hl*.12,b[1]-uy/ul*hl*.12);c.lineTo(b[0]-nx*hw,b[1]-ny*hw);c.closePath();c.fill();
    c.fillStyle=rgba('#ffffff',.6);c.beginPath();c.moveTo(b[0]+ux/ul*hl,b[1]+uy/ul*hl);c.lineTo(b[0]+nx*hw*.4,b[1]+ny*hw*.4);c.lineTo(b[0],b[1]);c.closePath();c.fill();}
  if(w.type==='sword'){const a=pr(g),dir=w.dir||[1,-.3,0],b=pr(v3add(g,v3mul(v3unit(dir),.1)));swordA(c,a[0],a[1],Math.atan2(b[1]-a[1],b[0]-a[0]),k/230*.62,{blade:120});}
  if(w.type==='shield'){const cpt=pr(v3add(g,w.off||[.05,0,.06])),r=(w.r||.45)*k;c.save();c.translate(cpt[0],cpt[1]);c.scale(Math.max(.22,Math.abs(Math.cos(w.yaw||0))),1);
    fl(c,pE(0,0,r,r),w.col||C.shield||'#c48a3a',{d:.36,h:.32,i:.2,ib:r*.12,id:r*.06,r:.3,rb:r*.05,rd:r*.04,s:[-r*.3,-r*.35,r*.3,r*.2,.45]});
    c.strokeStyle=rgba('#4a2a10',.6);c.lineWidth=r*.07;c.beginPath();c.arc(0,0,r*.86,0,TAU);c.stroke();if(w.sym){c.strokeStyle=rgba('#3a1a0a',.7);c.lineWidth=r*.12;c.beginPath();c.moveTo(-r*.32,r*.35);c.lineTo(0,-r*.38);c.lineTo(r*.32,r*.35);c.stroke();}c.restore();}}
