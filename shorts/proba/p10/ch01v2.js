"use strict";
/* «Духless», глава 01 v2 — «живая» (29.11, Андрей на v1: «почему они молча сидят? чекни древний pov v7 — и то лучше было»).
   Поверх ch01.js (те же строки, время, субтитры, HUD): люди говорят, поворачивают головы, кивают, двигают к тебе бумаги,
   шеф тычет в макет и двигает договор, Миша говорит руками и стучит по столу, Вадим поворачивается к тебе и поднимает стакан.
   Камера как в POV v7: едет внутри места (параллакс: люди, стекло, город — каждый со своей скоростью), ручная дрожь,
   толчок в долю «Кашалота», переброски со смазом (whip), нырок в договор (dive), вспышки на монтаже.
   N=777 node render.mjs ch01v2 vip|flat out.mp4 */

/* ---------- монтаж ---------- */
const C2A={},C2F={};
// переход на склейке: тип и направление (whip 1 — камера уходит вправо, whipv 1 — вниз)
const C2TR={4.8:['whip',1],8.6:['dive'],10.4:['whip',-1],14:['whipv',1],16.8:['whipv',-1],19.4:['whipv',1],21.6:['flash'],22.8:['flash'],24:['whip',1]};
// 2D-камера кадра поверх 3D-камеры места: [доля кадра, x, y, зум, поворот]
const C2CAM={meet:[[0,540,960,1.045,0],[1,540,960,1.075,0]],boss:[[0,540,960,1.04,0],[1,540,945,1.075,0]],
  doc:[[0,500,1060,1.12,-.04],[1,470,1110,1.28,0]],misha:[[0,540,960,1.04,0],[1,540,960,1.06,0]],
  till:[[0,540,960,1.12,.045],[.3,540,960,1.08,.012],[1,540,955,1.05,0]],vadim:[[0,540,960,1.04,0],[1,540,960,1.06,0]],
  transfer:[[0,560,1080,1.12,-.035],[1,570,1030,1.22,.01]],card:[[0,540,1010,1.08,.03],[1,560,990,1.15,-.02]],
  doc2:[[0,540,980,1.1,.035],[1,540,960,1.17,0]],pay:[[0,520,1060,1.08,.03],[1,520,1010,1.19,-.01]]};
const C2HHA={meet:.75,boss:.7,doc:.45,misha:1,till:.5,vadim:1,transfer:.55,card:1.1,doc2:.5,pay:.7};   // ручная дрожь
const C2BG={meet:'#55606c',boss:'#2a1a11',doc:'#342012',doc2:'#342012',misha:'#232c38',vadim:'#232c38',till:'#0b0e13',card:'#120d14',transfer:'#141b24',pay:'#141b24'};
const C2BT=60/105.5;   // доля «Кашалота»
// удары: печать, Миша по столу, ящик кассы, вибрация, карта, печать в монтаже
const C2SHK=[[10.05,13],[12.55,8],[13.15,10],[14.33,15],[19.6,4],[20.5,4],[21.98,15],[23.65,11]];
const C2LAST={};
const C2H={};   // крючки для слоёв поверх (v3); в v2 пустые — картинка та же

const c2key=(K,u)=>{if(u<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(u<=K[i][0]){const a=K[i-1],b=K[i],k=c1io((u-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>v+(b[j+1]-v)*k);}return K[K.length-1].slice(1);};
// значение по ключам [[время, значение], …] с плавным ходом
const c2k=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const a=K[i-1],b=K[i],k=c1io((t-a[0])/(b[0]-a[0]));return a[1]+(b[1]-a[1])*k;}return K[K.length-1][1];};
const c2bump=(t,ts,w=.14)=>ts.reduce((s,x)=>s+Math.exp(-Math.pow((t-x)/w,2)),0);
function c2hh(t,a){return [a*(4*Math.sin(t*1.31+.4)+2.2*Math.sin(t*2.73+1.1)+1.1*Math.sin(t*5.9)),a*(3.2*Math.sin(t*1.07+2)+2*Math.sin(t*2.41+.3)+Math.sin(t*6.3+1)),a*(.0032*Math.sin(t*.93+.7)+.0016*Math.sin(t*2.2))];}
function c2shake(t){let x=0,y=0,r=0;for(const [te,a] of C2SHK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*10);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te*2);r+=e*.0007*Math.sin(d*53);}return [x,y,r];}
function c2M(name,t,u){const [x,y,z,r]=c2key(C2CAM[name],u),h=c2hh(t,C2HHA[name]??.8),s=c2shake(t),bp=t>=0?Math.exp(-(t%C2BT)*14):0,zz=z*(1+.0045*bp);
  return new DOMMatrix().translate(540+h[0]+s[0],960+h[1]+s[1]).rotate((r+h[2]+s[2])*180/Math.PI).scale(zz,zz).translate(-x,-y);}

/* ---------- речь: рот по слогам ---------- */
function c2talk(t,segs,seed){for(const [a,b] of segs){if(t<a||t>b)continue;const lt=t-a,x=lt*(6+(seed%3)*.45),n=Math.floor(x),f=x-n;
  if(H1(n*3.31+seed*5.7)>.87)return 0;return c1cl(lt/.07)*c1cl((b-t)/.09)*(.35+.65*H1(n*13.1+seed*7.7))*Math.pow(Math.sin(Math.PI*f),.7);}return 0;}
const c2on=(t,segs)=>segs.some(([a,b])=>t>=a&&t<=b)?1:0;
// открытый рот поверх рта головы nightB (координаты головы: подбородок 0, рот на −3,4)
function c2mouth(c,S,o,sm){if(o<=.04)return;const h=.22+1.3*o,w=2.25+.2*o,y=-3.45;c.save();if(sm)c.rotate(-.05);
  const m=['M',-w,y,'C',-w*.5,y-.3,w*.5,y-.32,w+.05,y+.04,'C',w*.72,y+h*.72,w*.32,y+h,0,y+h,'C',-w*.35,y+h,-w*.76,y+h*.7,-w,y,'Z'];
  gP(c,m);c.fillStyle='#2a1317';c.fill();
  gIn(c,m,()=>{c.fillStyle='#e6dfd4';c.fillRect(-w,y-.4,2*w,.36+.32*o);c.fillStyle='#93474f';c.beginPath();c.ellipse(.2,y+h*1.02,w*.55,h*.38,0,0,TAU);c.fill();});
  gP(c,m);gInk(c,S,null,.75);
  c.fillStyle=rgba('#8e5c60',.75);gP(c,['M',-w*.7,y+h+.05,'C',-w*.3,y+h+.45,w*.4,y+h+.45,w*.75,y+h+.05,'C',w*.4,y+h+.25,-w*.3,y+h+.25,-w*.7,y+h+.05,'Z']);c.fill();c.restore();}

/* ---------- люди «Вип»: тот же человек, что в v1, но голова живая ---------- */
function c2person(c,S,P){const F=P.F,jk=P.jk,sh=P.shirt,shS=P.shirtS;
  c.save();c.scale(P.wide||1,1);gTorsoN(c,S,{...P,cx:0},jk);c.restore();
  if(jk.open!==false){const vee=['M',-7.4,4.6,'L',-1,26,'L',5.4,4.6,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.4,4,'L',8,4,'L',8,30,'L',-1,30,'Z']);c.fill();});
    if(P.tie){const tie=['M',-2.5,10.6,'L',.5,10.6,'L',1.2,25,'L',-1.1,28.2,'L',-3.4,25,'Z'],knot=['M',-3.2,7.2,'L',1.1,7.2,'L',.5,10.8,'L',-2.5,10.8,'Z'];gP(c,tie);gInk(c,S,P.tie,.7);gP(c,knot);gInk(c,S,P.tie,.7);}
    const lapL=['M',-7.4,4.8,'L',-12.2,14,'L',-9.4,15.6,'L',-11.8,20.4,'L',-1.6,28,'Z'],lapR=['M',5.4,4.8,'L',10.2,14,'L',7.2,15.6,'L',9.8,20.4,'L',-1.2,28,'Z'];gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
    const col=['M',-7,4,'L',-4.4,9.8,'L',-1.2,6.8,'L',-5.4,2.4,'Z'],colR=['M',5,4,'L',2.4,9.8,'L',-.6,6.8,'L',3.4,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);}
  const neck=['M',-6,-2.8,'C',-6.2,0,-6.4,2.4,-6.6,4.2,'C',-3.6,5.6,2,5.6,4.8,4.2,'C',4.6,2.4,4.4,0,4.2,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-8,-4,'L',-1.2,-4,'L',-1.6,8,'L',-8,8,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  const nod=P.nod||0;c.save();c.translate(-.6,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:P.head||C1HEAD,dx:P.dx||0,open:(P.open??.46)*(1-.35*nod),low:.42,look:P.look||0,ey:-11.5,by:-14.8,bw:P.bw||.8,brow:P.brow||'#3b2d2a',browUp:P.browUp,mouth:P.mouth||'flat',hair:P.hair,stub:P.stub,bald:P.bald,lines:P.lines,age:P.age??.6,furrow:P.furrow,rimDx:-1.1,rim2:F.rim,rim2dx:1,iris:P.iris||'#3a2c28'});
  c.save();c.translate(P.dx||0,0);
  if(P.glasses){[-1,1].forEach(k=>{c.beginPath();c.roundRect(k*3.6-2.6,-13.1,5.2,3.4,1.2);c.lineWidth=.55;c.strokeStyle='#14161c';c.stroke();});c.beginPath();c.moveTo(-1,-11.6);c.lineTo(1,-11.6);c.stroke();}
  c2mouth(c,S,P.talk||0,P.mouth==='smirk');c.restore();
  c.restore();}
// рука: k −1 — левая на экране, +1 — правая; H — где кисть {x,y,s,ang,curl,fl} (координаты человека), нет — лежит как в покое R
function c2arm(c,S,F,ty,k,H,cl,R){const e=[k*R.ex,ty+.6],w=H?[H.x,H.y]:R.w,s=H&&H.s||1;
  const dx=w[0]-e[0],dy=w[1]-e[1],len=Math.hypot(dx,dy)||1,ux=dx/len,uy=dy/len;
  const mid=[e[0]+dx*.5+uy*k*.6,e[1]+dy*.5-ux*k*.6],we=[w[0]-ux*.8*s,w[1]-uy*.8*s];
  gTube(c,S,[e,mid,we],[R.ws[0],R.ws[1],R.ws[2]*Math.sqrt(s)],cl.c,k<0?{shade:rgba(cl.s,.95),side:-1,k:.36,cap0:true,cast:1,rim:[F.rim,.7,.4,.6]}:{shade:cl.s,side:1,k:.5,cap0:true,cast:1,rim:[F.rim,-.7,.4,.7]});
  const ang=H&&H.ang!==undefined?H.ang:R.ang,curl=H&&H.curl!==undefined?H.curl:R.curl;
  gHand(c,S,w[0],w[1],ang,R.L*s*(H&&H.fl||1),R.Wd*s,F.sk,F.ss,k<0?{curl,cast:1}:{curl,flip:true,cast:1});}
const C2RL=ty=>({ex:21,w:[-8.4,ty+10.6],ang:.12,L:15,Wd:7.6,curl:.2,ws:[10,8.8,7.2]}),C2RR=ty=>({ex:21,w:[8,ty+9.4],ang:Math.PI-.16,L:15,Wd:7.6,curl:.35,ws:[10,8.8,7.2]});
// кисть между покоем R и целью T (r — 0 покой, 1 цель)
function c2mix(R,T,r,k){if(!T||r<=0)return null;const fd=Math.atan2(T.y-(R.ty+.6),T.x-k*R.ex),ang=T.ang??fd+(k<0?-.5:.42);
  return {x:lp(R.w[0],T.x,r),y:lp(R.w[1],T.y,r),s:lp(1,T.s||1,r),ang:lp(R.ang,ang,r),curl:lp(R.curl,T.curl??R.curl,r),fl:lp(1,T.fl||1,r)};}
// точка мира → координаты человека, стоящего в p (p = cam.P(...))
const c2loc=(q,p)=>({x:(q[0]-p[0])/p[3],y:(q[1]-p[1])/p[3],s:q[3]/p[3]});

/* ===================================================================================
   1. ПЕРЕГОВОРНАЯ: камера едет вдоль стола; трое говорят наперебой и двигают к тебе бумаги
   =================================================================================== */
C2A.meet=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},k=c1io(u),TY=-74,ZW=330,EDGE=122;
  const E=[lp(-8,6,k),-118+.5*Math.sin(t*.8),lp(-8,4,k)],cam=C3(E,[lp(-5,3,k),lp(-96,-94,k),200],1300,0),zn=Math.max(22,E[2]+30);
  const far=cam.P(0,-118,100000),hy=far[1],hx=far[0]-540;
  const wall=pj(cam,[[-360,-300,ZW],[360,-300,ZW],[360,-12,ZW],[-360,-12,ZW]]);
  c.fillStyle='#55606c';c.fillRect(0,0,W,H);
  c.save();PP(c,wall);c.clip();c.translate(540+hx,0);c.scale(1.1,1);c.translate(-540,0);c1city(c,hy,true,5);c.restore();
  C2H.meetBg&&C2H.meetBg(c,t,cam,wall);
  // солнечный блик ползёт по стеклу
  {const g=cam.P(lp(-150,40,u),-160,ZW);c.save();PP(c,wall);c.clip();c.globalCompositeOperation='screen';c.translate(g[0],g[1]);c.rotate(.32);
    c.fillStyle=LG(c,-130,0,130,0,[[0,'rgba(255,240,222,0)'],[.5,'rgba(255,240,222,.17)'],[1,'rgba(255,240,222,0)']]);c.fillRect(-130,-1600,260,3200);c.restore();}
  for(let x=-345;x<=345;x+=75){const q=pj(cam,[[x-3,-300,ZW],[x+3,-300,ZW],[x+3,-12,ZW],[x-3,-12,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();}
  [[-300,-292],[-58,-50],[-20,-12]].forEach(([y0,y1])=>{const q=pj(cam,[[-360,y0,ZW],[360,y0,ZW],[360,y1,ZW],[-360,y1,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();});
  {const q=pj(cam,[[-360,-300,zn+10],[360,-300,zn+10],[360,-300,ZW],[-360,-300,ZW]]);if(q){PP(c,q);c.fillStyle='#6c7682';c.fill();}
    [90,170,250].forEach(z=>{const a=cam.P(-110,-299,z),b=cam.P(110,-299,z);c.strokeStyle='#dfe6ec';c.lineWidth=Math.max(3,5*a[3]/4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();});}
  const tyOf=p=>{const f=cam.P(0,TY,EDGE);return(f[1]-p[1])/p[3];};
  const lean=c2k(t,[[1.1,0],[2.1,1],[4.1,1],[4.7,.55]]);
  const PC=[0,-113+1.1*lean,152-7*lean],PL=[-47+.4*Math.sin(t*.9),-110,136],PR=[49,-111+.3*Math.sin(t*1.1+1),140];
  c1chair(c,cam,0,152,'#1d2026');c1chair(c,cam,49,140);c1chair(c,cam,-47,136);
  const C=cam.P(...PC),L=cam.P(...PL),R=cam.P(...PR);
  const draw=(p,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},P);c.restore();};
  const FC={sk:'#d6ab97',ss:'#8c6a68',sd:'#5c4548',rim:'#eef4ff'},FL={sk:'#d9b19c',ss:'#8f6d6b',sd:'#5e4749',rim:'#eef4ff'},FR={sk:'#dcb6a0',ss:'#93716d',sd:'#61494b',rim:'#eef4ff'};
  // кто когда говорит: все наперебой
  const tC=[[1.4,2.45],[2.75,3.55]],tR=[[2.45,3.3],[3.75,4.6]],tL=[[3.45,4.45]];
  const dC=c2k(t,[[0,.3],[1.3,0],[3.7,0],[4.2,.55]]),dR=c2k(t,[[0,-1.55],[1.25,-1.55],[1.6,-1.7],[2.3,-.3]]),dL=c2k(t,[[0,1.5],[3,1.5],[3.4,.3]]);
  const QC={F:FC,ty:tyOf(C),open:.42*c1blink(t,.4),jk:{c:'#23272f',s:'#15181d',d:'#0c0e12'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#6a1f28',hair:c1hair('#a9adb3','#72767e','grey'),bald:1,age:.95,lines:1,furrow:1,wide:1.08,mouth:'flat',
    dx:dC,look:dC*.22,talk:c2talk(t,tC,1),nod:.7*c2bump(t,[1.95,3.15]),tilt:.022*Math.sin(t*7.3)*c2on(t,tC)};
  const QL={F:FL,ty:tyOf(L),open:.46*c1blink(t,1.7),jk:{c:'#3a3f4a',s:'#23272f',d:'#15181d'},shirt:'#e6ebf1',shirtS:'#98a1af',tie:'#26324c',hair:c1hair('#2a2220','#160f0d','short'),glasses:1,mouth:'smirk',
    dx:dL,look:dL*.25,talk:c2talk(t,tL,2),nod:.6*c2bump(t,[1.9,4.05]),tilt:.02*Math.sin(t*6.1+1)*c2on(t,tL)};
  const QR={F:FR,ty:tyOf(R),open:.46*c1blink(t,2.6),jk:{c:'#2b3446',s:'#191f2b',d:'#0f131a'},shirt:'#d4e0ee',shirtS:'#8696ad',tie:null,hair:c1hair('#5a4030','#3a2a20','part'),mouth:'flat',browUp:1,age:.35,
    dx:dR,look:dR*.25,talk:c2talk(t,tR,3),nod:.6*c2bump(t,[2.55,3.9]),tilt:.02*Math.sin(t*6.7+2)*c2on(t,tR)};
  draw(C,c2person,QC);draw(R,c2person,QR);draw(L,c2person,QL);
  const top=pj(cam,[[-150,TY,zn],[150,TY,zn],[150,TY,EDGE+2],[-150,TY,EDGE+2]]);PP(c,top);c.fillStyle='#35261d';c.fill();
  c.save();PP(c,top);c.clip();c.fillStyle=LG(c,0,top[2][1],0,H,[[0,'rgba(120,140,160,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);
    [-130,-55,20,95].forEach(x=>{const q=pj(cam,[[x,TY,EDGE+2],[x+40,TY,EDGE+2],[x+52,TY,zn+8],[x+12,TY,zn+8]]);if(q){PP(c,q);c.fillStyle='rgba(190,205,220,.09)';c.fill();}});c.restore();
  {const e=pj(cam,[[-150,TY,EDGE+2],[150,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  // бумаги: каждый толкает свою к тебе, на середине отпускает — лист доезжает сам
  const ks=c1io(c1cl((t-1.5)/2.8)),SH=[{cx:-30+10*ks,cz:112-58*ks,a:.32-.22*ks},{cx:30-10*ks,cz:114-62*ks,a:-.3+.2*ks},{cx:0,cz:118-70*ks,a:.04}];
  SH.forEach(s=>c1sheet(c,cam,s.cx,s.cz,TY-.2,21,29.7,s.a));
  const hold=c1cl(1-(ks-.5)/.28),grip=(s,p,kp)=>{const v=29.7*.36;return {...c2loc(cam.P(s.cx-v*Math.sin(s.a),TY-.6,s.cz+v*Math.cos(s.a)),p),fl:.7,curl:.08,ang:kp<0?1.2:Math.PI-1.2};};
  const arms=(p,P,kp,sheet)=>{const ty=P.ty,RL=C2RL(ty),RR=C2RR(ty);RL.ty=RR.ty=ty;const T=grip(sheet,p,kp);
    c2arm(c,{...S,s:p[3]},P.F,ty,-1,kp<0?c2mix(RL,T,hold,-1):null,P.jk,RL);c2arm(c,{...S,s:p[3]},P.F,ty,1,kp>0?c2mix(RR,T,hold,1):null,P.jk,RR);};
  [[C,QC,-1,SH[2]],[R,QR,-1,SH[1]],[L,QL,1,SH[0]]].forEach(([p,P,kp,s])=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);arms(p,P,kp,s);c.restore();});
  C2H.meetFg&&C2H.meetFg(c,t,cam);
  // веки: открываешь глаза
  const op=c1out(c1cl((t-.9)/.6));if(op<1){const hcl=H/2*(1-op);c.fillStyle='#05070b';c.beginPath();c.moveTo(-60,-60);c.lineTo(W+60,-60);c.lineTo(W+60,hcl);c.quadraticCurveTo(W/2,hcl+90*(1-op),-60,hcl);c.fill();
    c.beginPath();c.moveTo(-60,H+60);c.lineTo(W+60,H+60);c.lineTo(W+60,H-hcl);c.quadraticCurveTo(W/2,H-hcl-90*(1-op),-60,H-hcl);c.fill();}
};

/* ===================================================================================
   2. ШЕФ: камера наезжает с боку; шеф говорит, наклоняется, тычет в макет, двигает к тебе договор
   =================================================================================== */
C2A.boss=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},k=c1io(u),TY=-76,ZW=330,EDGE=150;
  const dz=c2k(t,[[7.45,132],[8.35,58]]),dxx=c2k(t,[[7.45,46],[8.35,16]]),da=c2k(t,[[7.45,.14],[8.35,-.03]]),dn=c2k(t,[[7.55,0],[8.45,.8]]);
  const E=[lp(-12,8,k),-117.5+.4*Math.sin(t*.7),lp(-10,14,k)],T0=[lp(-4,3,k),lp(-104,-106,k),200],cam=C3(E,[lp(T0[0],dxx,dn),lp(T0[1],-76,dn),lp(T0[2],dz,dn)],1480,0),zn=Math.max(30,E[2]+24);
  c.fillStyle='#2a1a11';c.fillRect(0,0,W,H);
  for(let x=-330;x<330;x+=44){const q=pj(cam,[[x,-320,ZW],[x+44,-320,ZW],[x+44,0,ZW],[x,0,ZW]]);PP(c,q);c.fillStyle=(Math.round(x/44)%2)?'#331f13':'#2d1b10';c.fill();c.strokeStyle='#170d07';c.lineWidth=2;c.stroke();}
  const wq=pj(cam,[[-92,-262,ZW-2],[92,-262,ZW-2],[92,-104,ZW-2],[-92,-104,ZW-2]]),far=cam.P(0,-150,100000),hy=far[1],hx=far[0]-540;
  c.save();PP(c,wq);c.clip();c.translate(540+hx,0);c.scale(1.15,1);c.translate(-540,0);c1city(c,hy+40,false,11);c.restore();C2H.bossBg&&C2H.bossBg(c,t,cam,wq);
  PP(c,wq);c.strokeStyle='#120a06';c.lineWidth=12;c.stroke();{const m=pj(cam,[[0,-262,ZW-2],[0,-104,ZW-2]]);c.beginPath();c.moveTo(m[0][0],m[0][1]);c.lineTo(m[1][0],m[1][1]);c.lineWidth=8;c.stroke();}
  {const q=pj(cam,[[-27,-160,182],[27,-160,182],[29,-84,182],[-29,-84,182]]);c.beginPath();c.moveTo(q[0][0],q[0][1]+40);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+40,q[0][1]);c.lineTo(q[1][0]-40,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+40);c.lineTo(q[2][0],q[2][1]);c.lineTo(q[3][0],q[3][1]);c.closePath();
    c.fillStyle='#24170f';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();c.save();c.clip();c.fillStyle='rgba(255,200,150,.06)';c.fillRect(q[0][0],q[0][1],(q[1][0]-q[0][0])*.22,H);for(let j=0;j<3;j++)for(let i=1;i<4;i++){const a=[q[0][0]+(q[1][0]-q[0][0])*(i+(j%2)*.5-.25)/4,q[0][1]+50+j*70];c.fillStyle='#140c07';c.beginPath();c.arc(a[0],a[1],4.5,0,TAU);c.fill();}c.restore();}
  // шеф: говорит, наклоняется к тебе, смотрит на макет
  const tB=[[5.05,5.95],[6.15,6.85],[7.2,8.3]],lean=c2k(t,[[5.2,0],[5.9,1],[8.6,1]]),ld=c2k(t,[[6.15,0],[6.4,1],[6.95,1],[7.25,0]]);
  const B=cam.P(0,-117+1.1*lean,168-8*lean),tyB=(()=>{const f=cam.P(0,TY,EDGE);return(f[1]-B[1])/B[3];})();
  const FB={sk:'#d9a993',ss:'#8a5f58',sd:'#5a3c3a',rim:'#ffd2a6'};
  const dB=c2k(t,[[4.8,.25],[5.2,0],[7.0,0],[7.3,-.4],[7.8,0]]);
  const PB={F:FB,ty:tyB,jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#6a1a22',hair:c1hair('#c9c9cc','#8d8f95','grey'),bald:1,age:1,lines:1,furrow:1,wide:1.12,
    mouth:t>7.9?'smirk':'flat',open:.4*c1blink(t,1.1),dx:dB,look:dB*.25,talk:c2talk(t,tB,4),nod:Math.min(1,.55*c2bump(t,[5.5,6.32,7.95])+.55*ld),tilt:.018*Math.sin(t*6.4)*c2on(t,tB),browUp:t>7.7?-1:0};
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);c2person(c,{...S,s:B[3]},PB);c.restore();
  const top=pj(cam,[[-140,TY,zn],[140,TY,zn],[140,TY,EDGE+2],[-140,TY,EDGE+2]]);PP(c,top);c.fillStyle='#3d2619';c.fill();
  c.save();PP(c,top);c.clip();for(let i=0;i<9;i++){if(30+i*14<zn)continue;const q=pj(cam,[[-140,TY,30+i*14],[140,TY,30+i*14],[140,TY,37+i*14],[-140,TY,37+i*14]]);if(!q)continue;PP(c,q);c.fillStyle=i%2?'rgba(0,0,0,.08)':'rgba(255,200,150,.03)';c.fill();}c.restore();
  {const e=pj(cam,[[-140,TY,EDGE+2],[140,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  // зелёная лампа слева — чуть дышит
  const fl=1+.05*Math.sin(t*23)*Math.sin(t*7.3);
  {const b=cam.P(-40,TY,120),kk=b[3],sh=cam.P(-40,TY-30,120);
    c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sh[0],b[1],0,520,[[0,`rgba(255,190,120,${.3*fl})`],[.5,'rgba(255,170,100,.08)'],[1,'rgba(255,170,100,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.fillStyle='#b08a3a';c.fillRect(b[0]-2*kk,sh[1],4*kk,b[1]-sh[1]);c.fillStyle='#6b5222';c.beginPath();c.ellipse(b[0],b[1],10*kk,3*kk,0,0,TAU);c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2;c.stroke();
    c.beginPath();c.moveTo(sh[0]-22*kk,sh[1]+6*kk);c.quadraticCurveTo(sh[0],sh[1]-10*kk,sh[0]+22*kk,sh[1]+6*kk);c.closePath();c.fillStyle='#1d5a3a';c.fill();c.stroke();
    c.fillStyle='rgba(255,236,190,.9)';c.beginPath();c.ellipse(sh[0],sh[1]+6*kk,20*kk,2.4*kk,0,0,TAU);c.fill();}
  // флажок — за лампой, левее
  {const a=cam.P(-58,TY,150),b=cam.P(-58,TY-30,150),kk=a[3];c.strokeStyle='#c9b27a';c.lineWidth=2.4;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
    const fw=14*kk,fh=3*kk,wv=Math.sin(t*2.1)*.8*kk;['#f4f4f4','#2a59b8','#d52b1e'].forEach((col,i)=>{c.fillStyle=col;c.beginPath();c.moveTo(b[0],b[1]+i*fh);c.quadraticCurveTo(b[0]+fw/2,b[1]+i*fh+wv,b[0]+fw,b[1]+i*fh);c.lineTo(b[0]+fw,b[1]+(i+1)*fh);c.quadraticCurveTo(b[0]+fw/2,b[1]+(i+1)*fh+wv,b[0],b[1]+(i+1)*fh);c.fill();});
    c.fillStyle='#2a1d12';c.beginPath();c.ellipse(a[0],a[1],5*kk,1.6*kk,0,0,TAU);c.fill();}
  // макет посёлка
  const MZ0=78,MZ1=112,MX=32,MY=TY-1.2;
  {const q=pj(cam,[[-MX,MY,MZ0],[MX,MY,MZ0],[MX,MY,MZ1],[-MX,MY,MZ1]]);PP(c,q);c.fillStyle='#55703a';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2;c.stroke();
    const fr=pj(cam,[[-MX,MY,MZ0],[MX,MY,MZ0],[MX,TY,MZ0],[-MX,TY,MZ0]]);PP(c,fr);c.fillStyle='#e8e2d0';c.fill();c.stroke();
    const rd=pj(cam,[[-MX,MY-.05,94],[MX,MY-.05,94],[MX,MY-.05,98],[-MX,MY-.05,98]]);PP(c,rd);c.fillStyle='#8f8a7e';c.fill();
    const pd=[];for(let i=0;i<24;i++){const a=i/24*TAU;pd.push(cam.P(20+Math.cos(a)*7,MY-.06,104+Math.sin(a)*4));}PP(c,pd);c.fillStyle='#5f86a6';c.fill();
    // блик на пруду ходит
    const gp=cam.P(20+3*Math.sin(t*1.3),MY-.07,104+1.5*Math.cos(t*1.1));c.fillStyle='rgba(230,245,255,.55)';c.beginPath();c.ellipse(gp[0],gp[1],2.2*gp[3],.5*gp[3],0,0,TAU);c.fill();}
  const house=(x,z,s)=>{const w=4.4*s,h=2.8*s,d=3.6*s,y0=MY;const fr=pj(cam,[[x-w/2,y0,z],[x+w/2,y0,z],[x+w/2,y0-h,z],[x-w/2,y0-h,z]]),sd=pj(cam,[[x+w/2,y0,z],[x+w/2,y0,z+d],[x+w/2,y0-h,z+d],[x+w/2,y0-h,z]]),
      rf=pj(cam,[[x-w/2-.3,y0-h,z-.2],[x+w/2+.3,y0-h,z-.2],[x+w/2+.3,y0-h-1.8*s,z+d/2],[x-w/2-.3,y0-h-1.8*s,z+d/2]]),ga=pj(cam,[[x+w/2,y0-h,z],[x+w/2,y0-h,z+d],[x+w/2,y0-h-1.8*s,z+d/2]]);
    c.lineWidth=1.2;c.strokeStyle='#0c0f17';PP(c,sd);c.fillStyle='#bdb5a6';c.fill();c.stroke();PP(c,ga);c.fill();c.stroke();PP(c,fr);c.fillStyle='#f2ede2';c.fill();c.stroke();PP(c,rf);c.fillStyle='#a44a34';c.fill();c.stroke();
    const wn=pj(cam,[[x-.4*s,y0-.9*s,z-.05],[x+.4*s,y0-.9*s,z-.05],[x+.4*s,y0-1.7*s,z-.05],[x-.4*s,y0-1.7*s,z-.05]]);PP(c,wn);c.fillStyle='#e2a64a';c.fill();};
  [[-24,104],[-12,105],[0,104],[12,105],[24,104],[-24,84],[-10,85],[6,84],[22,85]].sort((a,b)=>b[1]-a[1]).forEach(([x,z])=>house(x,z,1));
  for(let i=0;i<14;i++){const x=-30+i*4.6,z=i%2?90:80,p=cam.P(x,MY-1.2,z),kk=p[3];c.fillStyle='#2f5a24';c.beginPath();c.arc(p[0],p[1],1.4*kk,0,TAU);c.fill();c.strokeStyle='#0c0f17';c.lineWidth=1;c.stroke();}
  {const p=cam.P(0,TY-3,72),kk=p[3],w=36*kk,h=6*kk;c.fillStyle='#f6f1e4';c.fillRect(p[0]-w/2,p[1]-h/2,w,h);c.strokeStyle='#0c0f17';c.lineWidth=1.8;c.strokeRect(p[0]-w/2,p[1]-h/2,w,h);
    txt(c,'«РАЙ МИЛЛИОНЕРОВ»',p[0],p[1]+1,{font:`800 ${Math.round(3.4*kk)}px Man`,fill:'#2a1a12',ls:1});}
  // договор с ручкой справа: шеф толкает его к тебе
  c1sheet(c,cam,dxx,dz,TY-.25,21,29.7,da,'#f1ede4');
  {const ca=Math.cos(da),sa=Math.sin(da),pt=(uu,vv,yy)=>cam.P(dxx+uu*ca-vv*sa,TY-.4-(yy||0),dz+uu*sa+vv*ca),a=pt(-2,-6,.6),b=pt(6,8,.9);
    c.lineCap='round';c.strokeStyle='rgba(10,6,3,.45)';c.lineWidth=2.2*a[3];const s1=pt(-1,-5,0),s2=pt(7,9,0);c.beginPath();c.moveTo(s1[0]+6,s1[1]+5);c.lineTo(s2[0]+6,s2[1]+5);c.stroke();
    c.strokeStyle='#16181e';c.lineWidth=1.8*a[3];c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.strokeStyle='#c9b27a';c.lineWidth=1.9*a[3];c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(lp(a[0],b[0],.12),lp(a[1],b[1],.12));c.stroke();
    C2LAST.boss=[pt(0,0)[0],pt(0,0)[1]];}
  // руки: левая говорит, правая тычет в макет, потом двигает договор
  {const p=B,ty=tyB,RL=C2RL(ty),RR=C2RR(ty);RL.ty=RR.ty=ty;
    const wUp=c2k(t,[[5.25,0],[5.55,1],[6.0,1],[6.3,0]]),up={x:-12.5+1.3*Math.sin(t*9),y:ty-7.5+.8*Math.sin(t*12),ang:-1.35,curl:.12};
    const wM=c2k(t,[[6.1,0],[6.45,1],[6.95,1],[7.3,0]]),wS=c2k(t,[[6.95,0],[7.35,1],[7.85,1],[8.2,0]]);
    const mq=c2loc(cam.P(9,MY-1.6,101),p),tap=.8*c2bump(t,[6.62,6.86],.05);mq.y+=tap;mq.fl=.8;mq.curl=.05;
    const ca=Math.cos(da),sa=Math.sin(da),sq=c2loc(cam.P(dxx-9*sa,TY-.6,dz+9*ca),p);sq.fl=.8;sq.curl=.1;
    const wsum=wM+wS,T=wsum>0?{x:(mq.x*wM+sq.x*wS)/wsum,y:(mq.y*wM+sq.y*wS)/wsum,s:(mq.s*wM+sq.s*wS)/wsum,fl:.8,curl:.08}:null;
    c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);const SS={...S,s:p[3]};
    c2arm(c,SS,FB,ty,-1,c2mix(RL,up,wUp,-1),PB.jk,RL);c2arm(c,SS,FB,ty,1,c2mix(RR,T,Math.min(1,wsum),1),PB.jk,RR);c.restore();}
  C2H.bossFg&&C2H.bossFg(c,t,cam);
};

/* 3. Договор: тот же, но камера доворачивается и наезжает на подпись */
C2A.doc=(c,t,u)=>{c1docScene(c,540,790,1.02,430,608,c1cl(u*1.25),c1cl((t-10.05)/.25));};
C2A.doc2=(c,t,u)=>{c1docScene(c,540,820,1.9,270,1050,c1cl(u*1.6),c1cl((t-23.65)/.25));};

/* ===================================================================================
   4/6. ВИП: принятый кадр nightB, но живой — Миша говорит руками и стучит по столу, Вадим поворачивается и поднимает стакан
   =================================================================================== */
const C2FM={sk:'#bd9d93',ss:'#735c69',sd:'#4b3d4b',rim:'#dcecff'},C2FV={sk:'#c4a395',ss:'#785f6e',sd:'#4f404d',rim:'#dcecff'};
let C2CAM0=null;
function c2misha(c,S,P){const F=P.F,ty=P.ty,sh={c:'#aab4c3',s:'#5d687e',d:'#3b4256'};
  gTorsoN(c,S,P,sh);
  gLine(c,S,['M',.4,17,'L',.6,ty+3],.4,rgba(sh.d,.8));[24,31].forEach(y=>{if(y<ty){c.fillStyle='#8b95a6';c.beginPath();c.arc(1.6,y,.45,0,TAU);c.fill();}});
  const neck=['M',-6,-2.4,'C',-6.4,1.4,-7,3.8,-7.6,6.2,'L',0,16.6,'L',7.6,6.2,'C',7,3.8,6.4,1.4,6,-2.4,'Z'];
  gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-8,3.6,'C',-4,5.6,-1.5,6,0,6,'L',0,18,'L',-8,18,'Z']);c.fill();c.fillStyle=rgba(F.sd,.8);gP(c,['M',-8,-3,'L',8,-3,'L',8,3,'C',3,5,-3,5,-8,3,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  const colL=['M',-7.8,4.4,'L',-2.6,15.4,'L',-.6,11.2,'L',-5.6,3,'Z'];gP(c,colL);gInk(c,S,'#b8c1cf',.8);gP(c,gMir(colL));gInk(c,S,sh.s,.8);
  const nod=P.nod||0;c.save();c.translate(0,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:MISHA_HEAD,dx:P.dx,open:(P.open??.38)*(1-.35*nod),low:.4,look:P.look??.18,ey:-11.3,by:-14.6,bw:.85,brow:'#3a2c28',furrow:1,mouth:'smirk',stub:1,bald:1,lines:1,rimDx:-1.1});
  c.save();c.translate(P.dx||0,0);c2mouth(c,S,P.talk||0,1);c.restore();c.restore();}
function c2vadim(c,S,P){const F=P.F,ty=P.ty,jk={c:'#1c2232',s:'#10141e',d:'#0a0d14'},sh='#7d95b4',shS='#536685';
  gTorsoN(c,S,{...P,cx:-1.2},jk);
  const vee=['M',-7.6,4.8,'L',-1.6,30,'L',5.6,4.8,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.6,5,'L',8,5,'L',8,32,'L',-1.2,32,'Z']);c.fill();});
  const tie=['M',-2.7,10.6,'L',.5,10.6,'L',1.3,27,'L',-1.2,30.4,'L',-3.6,27,'Z'],knot=['M',-3.4,7.2,'L',1.2,7.2,'L',.5,10.8,'L',-2.7,10.8,'Z'];
  gP(c,tie);gInk(c,S,'#1d2235',.7);gIn(c,tie,()=>{c.strokeStyle='#2f3754';c.lineWidth=.38;for(let k=-6;k<16;k++){c.beginPath();c.moveTo(-6,8+k*1.7);c.lineTo(3,12+k*1.7);c.stroke();}});gP(c,knot);gInk(c,S,'#232940',.7);
  const lapL=['M',-7.6,4.8,'L',-12.6,14,'L',-9.6,15.6,'L',-12.2,20.4,'L',-1.9,30,'Z'],lapR=['M',5.6,4.8,'L',10.4,14,'L',7.4,15.6,'L',10,20.4,'L',-1.3,30,'Z'];
  gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
  const col=['M',-7.2,4,'L',-4.6,9.8,'L',-1.4,6.8,'L',-5.6,2.4,'Z'],colR=['M',5.2,4,'L',2.6,9.8,'L',-.8,6.8,'L',3.6,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);
  const neck=['M',-6.2,-2.8,'C',-6.4,0,-6.6,2.4,-6.8,4.2,'C',-3.8,5.6,2.2,5.6,5,4.2,'C',4.8,2.4,4.6,0,4.4,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gP(c,neck);gInk(c,S,null,.8);
  const nod=P.nod||0;c.save();c.translate(-.8,2+nod*.9);c.rotate(P.tilt||0);c.translate(0,-2);
  const hair=(cc,SS)=>{const hp=['M',-9.1,-12.6,'C',-9.6,-16,-9.4,-20.6,-7.2,-23.4,'C',-5.2,-26.2,-1.8,-27.5,2,-27.3,'C',5.8,-27.1,8.8,-25.2,9.4,-21.6,'C',9.8,-18.8,9.4,-15.4,8.9,-12.6,'C',8.5,-14.8,8.1,-16.6,7.3,-17.8,'C',6.3,-19,5.1,-19.2,4.3,-18.8,'C',3.1,-20,1.1,-20.6,-.9,-20.4,'C',-2.9,-20.2,-4.5,-19.6,-5.5,-18.6,'C',-6.7,-17.8,-7.7,-16.2,-8.2,-13.8,'Z'];
    gP(cc,hp);cc.fillStyle='#78624a';cc.fill();
    gIn(cc,hp,()=>{cc.fillStyle='#4b3d2f';gP(cc,['M',2,-30,'L',12,-30,'L',12,-10,'L',8,-12,'C',8.6,-18,7.2,-23.4,2.6,-26,'Z']);cc.fill();
      cc.fillStyle='rgba(75,61,47,.8)';gP(cc,['M',-10,-15.6,'C',-8.4,-17,-7.2,-18.4,-6.6,-19.8,'L',-10,-21.4,'Z']);cc.fill();
      cc.strokeStyle='#a48c69';cc.lineCap='round';cc.lineWidth=.6;gP(cc,['M',-5.6,-21.8,'C',-2.6,-25,2.6,-25.8,6.2,-23.8]);cc.stroke();cc.lineWidth=.4;gP(cc,['M',-3.2,-20.4,'C',-.4,-22.8,3,-23.2,5.8,-21.8]);cc.stroke();
      cc.strokeStyle='rgba(40,32,24,.6)';cc.lineWidth=.3;gP(cc,['M',-6.4,-20,'C',-4.8,-23.8,-1,-25.8,2.6,-26]);cc.stroke();gP(cc,['M',0,-20.4,'C',2,-22.4,4.8,-23,7.4,-21.8]);cc.stroke();});
    gRim(cc,SS,hp,F.rim,.35,.45,0,.6);gP(cc,hp);gInk(cc,SS,null,1);};
  gHeadN(c,S,{F,head:VADIM_HEAD,dx:P.dx,open:(P.open??.5)*(1-.35*nod),low:.42,look:P.look??-.42,ey:-11.6,by:-14.9,bw:.62,brow:'#5a4732',browUp:1,mouth:P.smile?'smirk':'flat',hair,rimDx:1.1,rim2:F.rim,rim2dx:-.9,iris:'#33424f',age:.32});
  c.save();c.translate(P.dx||0,0);c2mouth(c,S,P.talk||0,P.smile);c.restore();c.restore();}
// Вадим: рука со стаканом; lift 0..1 — поднимает стакан к тебе (тост)
function c2vadimGlass(c,S,P,VA){const F=P.F,ty=P.ty,L=P.lift||0,lx=3.5*L,ly=-15*L,gs=1+.28*L,vs=VA[3];
  c.save();c.translate(VA[0],VA[1]);c.scale(vs,vs);const SS={...S,s:vs};
  gTube(c,SS,[[-21.4,ty+.8],[-15.6+lx*.45,ty+5.4+ly*.5],[-9.4+lx,ty+8.2+ly]],[10.2,9,7.6],'#1c2232',{shade:'#10141e',side:1,k:.42,cap0:true,cast:1,rim:[F.rim,.7,.4,.75]});
  gTube(c,SS,[[-10.4+lx,ty+8+ly],[-8.2+lx,ty+8.7+ly]],[7,6.8],'#7d95b4',{cap:false});c.restore();
  const gx=VA[0]+(-1.8+lx)*vs,gyb=VA[1]+(ty+12.4+ly)*vs,q=vs*gs,r=3.8*q,h=8.6*q,top=gyb-h,g=[gx,gyb];
  c.save();c.globalAlpha=1-L;c.shadowColor='rgba(4,10,18,.55)';c.shadowBlur=12;c.shadowOffsetY=8;c.fillStyle='rgba(30,40,50,.4)';c.beginPath();c.ellipse(gx,VA[1]+(ty+12.4)*vs,r,r*.3,0,0,TAU);c.fill();c.restore();
  const tl=-.12*L,lv=top+h*.48;c.save();c.translate(g[0],g[1]);c.rotate(tl*.5);c.translate(-g[0],-g[1]);
  c.fillStyle='#7a4a1c';c.beginPath();c.moveTo(g[0]-r*.94,lv);c.lineTo(g[0]-r*.94,g[1]);c.ellipse(g[0],g[1],r*.94,r*.28,0,Math.PI,0,true);c.lineTo(g[0]+r*.94,lv);c.closePath();c.fill();
  c.fillStyle='#b07a34';c.beginPath();c.ellipse(g[0],lv,r*.94,r*.28,-tl,0,TAU);c.fill();
  c.fillStyle='rgba(225,240,255,.75)';[[-.4,-.5],[.35,-.2]].forEach(([uu,vv])=>{c.beginPath();c.moveTo(g[0]+uu*r-r*.3,lv+vv*r*.3);c.lineTo(g[0]+uu*r,lv+vv*r*.3-r*.32);c.lineTo(g[0]+uu*r+r*.32,lv+vv*r*.3);c.lineTo(g[0]+uu*r,lv+vv*r*.3+r*.22);c.closePath();c.fill();});
  c.strokeStyle='rgba(210,230,245,.8)';c.lineWidth=1.6;c.beginPath();c.moveTo(g[0]-r,top);c.lineTo(g[0]-r,g[1]);c.ellipse(g[0],g[1],r,r*.3,0,Math.PI,0,true);c.lineTo(g[0]+r,top);c.stroke();c.beginPath();c.ellipse(g[0],top,r,r*.3,0,0,TAU);c.stroke();
  c.fillStyle='rgba(235,245,255,.35)';c.fillRect(g[0]-r*.7,top+h*.1,r*.18,h*.8);c.restore();
  c.save();c.translate(VA[0],VA[1]);c.scale(vs,vs);c.translate(-5.4+lx,ty+8.2+ly);c.scale(gs,gs);gFist(c,{...S,s:vs*gs},0,0,7.2,F.sk,F.ss);c.restore();}
function c2night(c,t,o){const S={ol:'#0c0f17',lw:2.3,flat:true},TY=-66;
  const cam=C3(o.E,o.T,1520,o.roll||0);
  if(!C2CAM0)C2CAM0=C3([0,-122,0],[0,-95,200],1520,0);
  const ml=o.mi.lean||0,vl=o.va.lean||0;
  const MI=cam.P(-24.5,-101+1.2*ml,124-7*ml),VA=cam.P(26.5,-103+vl,136-6*vl),LPp=cam.P(2,-130,252),L0p=C2CAM0.P(2,-130,252),L0=[L0p[0],L0p[1]],sc=LPp[3]/L0p[3];
  const tyOf=p=>{const f=cam.P(0,TY,114);return(f[1]-p[1])/p[3];};
  // стена-капсула — плоскость у светильника: едет и растёт вместе с ним
  c.save();c.translate(LPp[0],LPp[1]);c.scale(sc,sc);c.translate(-L0[0],-L0[1]);capsuleN(c,C2CAM0,L0);c.restore();
  // клуб за стеной: розовый свет в долю «Кашалота»
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0;
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,-120,1050,0,980,[[0,`rgba(255,60,170,${.12+.14*bp})`],[.6,`rgba(255,60,170,${.04+.05*bp})`],[1,'rgba(255,60,170,0)']]);c.fillRect(0,0,W,H);c.restore();
  C2H.vipBg&&C2H.vipBg(c,t,cam,LPp);
  [MI,VA].forEach(p=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle=RG(c,p[0],p[1]+26*p[3],0,38*p[3],[[0,'rgba(10,14,24,.75)'],[1,'rgba(10,14,24,0)']]);c.fillRect(0,0,W,H);c.restore();});
  const draw=(p,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},P);c.restore();};
  const PV={F:C2FV,ty:tyOf(VA),dx:-1.4,tilt:-.07,...o.va},PM={F:C2FM,ty:tyOf(MI),dx:1.1,tilt:.05,...o.mi};
  draw(VA,c2vadim,PV);draw(MI,c2misha,PM);
  const TC=[0,TY,70],TR=44,rim=[];for(let i=0;i<=72;i++){const a=i/72*TAU;rim.push(cam.P(TC[0]+Math.cos(a)*TR,TY,TC[2]+Math.sin(a)*TR));}
  PP(c,rim);c.fillStyle='#2b3f4b';c.fill();
  c.save();PP(c,rim);c.clip();c.fillStyle=LG(c,0,rim[54][1],0,rim[18][1],[[0,'#3c5563'],[.5,'#2b3f4b'],[1,'#1d2b35']]);c.fillRect(0,0,W,H);
  {const rl=cam.P(2,TY,100);c.save();c.translate(rl[0],rl[1]);c.scale(1.7*sc,.38*sc);c.fillStyle=RG(c,0,0,0,150,[[0,'rgba(220,238,255,.5)'],[.35,'rgba(220,238,255,.16)'],[1,'rgba(220,238,255,0)']]);c.fillRect(-160,-160,320,320);c.restore();}
  c.restore();
  c.strokeStyle='#8fa3b4';c.lineWidth=7;PP(c,rim);c.stroke();c.strokeStyle='rgba(226,238,248,.85)';c.lineWidth=2;c.beginPath();rim.slice(40,66).forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();c.strokeStyle='#0c0f17';c.lineWidth=2;PP(c,rim);c.stroke();
  // телефон под рукой Миши; экран вспыхивает уведомлением
  {const P0=[-9,TY-.4,96],a=.35,ca=Math.cos(a),sa=Math.sin(a),pt=(uu,vv)=>cam.P(P0[0]+uu*ca-vv*sa,P0[1],P0[2]+uu*sa+vv*ca),q=[pt(-3.6,-7.4),pt(3.6,-7.4),pt(3.6,7.4),pt(-3.6,7.4)];
    c.save();c.shadowColor='rgba(4,10,18,.6)';c.shadowBlur=14;c.shadowOffsetY=8;PP(c,q);c.fillStyle='#0b0d12';c.fill();c.restore();
    PP(c,q);c.strokeStyle='#6b7a88';c.lineWidth=2;c.stroke();c.save();PP(c,q);c.clip();c.fillStyle=LG(c,q[0][0],q[0][1],q[2][0],q[2][1],[[0,'rgba(140,170,210,.22)'],[.5,'rgba(140,170,210,0)']]);c.fillRect(0,0,W,H);
    const nt=o.ping?c1cl(1-(t-o.ping)/1.2):0;if(nt>0){c.fillStyle=`rgba(190,220,255,${.55*nt})`;c.fillRect(0,0,W,H);}c.restore();}
  c2vadimGlass(c,S,PV,VA);
  // руки Миши
  {const p=MI,ty=PM.ty,R0={ex:21.8,w:[-8.2,ty+10.9],ang:.12,L:15.4,Wd:7.8,curl:.2,ws:[10.4,9,7.4],ty},R1={ex:21.8,w:[7.8,ty+9.4],ang:Math.PI-.16,L:15,Wd:7.6,curl:.35,ws:[10.4,9,7.4],ty},cl={c:'#aab4c3',s:'#5d687e'};
    c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);const SS={...S,s:p[3]};
    c2arm(c,SS,C2FM,ty,-1,o.mi.hl?o.mi.hl(R0):null,cl,R0);c2arm(c,SS,C2FM,ty,1,o.mi.hr?o.mi.hr(R1):null,cl,R1);c.restore();}
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,LPp[0],LPp[1],0,900*sc,[[0,'rgba(120,160,220,.12)'],[1,'rgba(120,160,220,0)']]);c.fillRect(0,0,W,H);c.restore();
  C2H.vipFg&&C2H.vipFg(c,t,cam,LPp,MI,VA);
}
// 4. Миша: «хочет твои деньги» — наклоняется, говорит руками, стучит по столу, косится на Вадима
C2A.misha=(c,t,u)=>{const k=c1io(u),tM=[[10.75,11.55],[11.75,12.45],[12.7,13.75]];
  const dxm=c2k(t,[[10.4,1.1],[10.75,.3],[12.4,.3],[12.55,1.3],[12.8,1.3],[12.95,.3]]);
  const hr=R=>{const wUp=c2k(t,[[10.95,0],[11.3,1],[12.25,1],[12.5,0]]),ty=R.ty;
    const up={x:12.5+1.4*Math.sin(t*8.5),y:ty-4.5+Math.sin(t*11),ang:-1.85,curl:.12};
    const tapY=c2k(t,[[12.45,-3],[12.55,0],[12.78,-3.6],[13.08,-3.6],[13.15,0],[13.5,0]]);
    if(wUp>0)return c2mix(R,up,wUp,1);if(t>12.45&&t<13.5)return {x:R.w[0],y:R.w[1]+tapY,s:1,ang:R.ang+.15*(tapY<-.5?1:0),curl:.05,fl:1};return null;};
  c2night(c,t,{E:[lp(-6,-16,k),-122+.5*Math.sin(t*.9),lp(-4,18,k)],T:[lp(-6,-16,k),lp(-96,-98,k),200],ping:11.2,
    mi:{lean:c2k(t,[[10.5,0],[11.1,1],[13.8,1]]),talk:c2talk(t,tM,5),dx:dxm,look:c2k(t,[[10.4,.18],[10.75,.05],[12.4,.05],[12.55,.45],[12.8,.45],[12.95,.05]]),
      nod:.6*c2bump(t,[11.3,12.2,13.4]),tilt:.05+.028*Math.sin(t*9)*c2on(t,tM),open:.38*c1blink(t,.7),hr},
    va:{dx:c2k(t,[[10.4,-1.4],[13.2,-1.4],[13.5,-.5]]),look:c2k(t,[[10.4,-.42],[13.2,-.42],[13.5,-.1]]),open:.5*c1blink(t,2.1),lift:.3*c2k(t,[[11.85,0],[12.2,1],[12.6,1],[12.95,0]]),nod:.4*c2bump(t,[12.1])}});};
// 6. Вадим: «хочет того же, что и ты» — поворачивается к тебе, говорит, улыбается, поднимает стакан
C2A.vadim=(c,t,u)=>{const k=c1io(u),tV=[[17.45,18.15],[18.35,18.85]];
  c2night(c,t,{E:[lp(14,22,k),-122+.5*Math.sin(t*.9),lp(-4,18,k)],T:[lp(14,22,k),lp(-96,-99,k),200],
    va:{dx:c2k(t,[[16.8,-1.4],[17.1,-1.4],[17.45,-.3]]),look:c2k(t,[[16.8,-.42],[17.1,-.42],[17.45,-.08]]),lean:c2k(t,[[17.2,0],[17.8,1]]),talk:c2talk(t,tV,6),smile:t>18.05?1:0,
      nod:.6*c2bump(t,[17.95,18.6]),tilt:-.07+.024*Math.sin(t*8)*c2on(t,tV),open:.5*c1blink(t,1.3),lift:c2k(t,[[18.4,0],[18.95,1]])},
    mi:{dx:c2k(t,[[16.8,.3],[17.2,1.2]]),look:.35,nod:.5*c2bump(t,[18.2,18.75]),open:.38*c1blink(t,.2),talk:0}});};

/* ===================================================================================
   5. КАССА: ящик выезжает к тебе — пусто; монета крутится и ложится; лента от сквозняка дрожит; лампа качается
   =================================================================================== */
C2A.till=(c,t,u)=>{const sw=540+90*Math.sin((t-14)*1.7);c.fillStyle='#0b0e13';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sw,980,0,980,[[0,'rgba(160,190,235,.17)'],[1,'rgba(160,190,235,0)']]);c.fillRect(0,0,W,H);c.restore();
  const dr=c1out(c1cl((t-14)/.33)),oy=-470*(1-dr);c.save();c.translate(0,oy);
  const X0=80,X1=1000,Y0=500,Y1=1680;c.fillStyle='rgba(0,0,0,.6)';c.beginPath();c.roundRect(X0+20,Y0+24,X1-X0,Y1-Y0,28);c.fill();
  c.beginPath();c.roundRect(X0,Y0,X1-X0,Y1-Y0,28);c.fillStyle='#2c3139';c.fill();c1ink(c,3);
  const cw=(X1-X0-60-4*16)/5;
  for(let i=0;i<5;i++){const x=X0+30+i*(cw+16),y=Y0+30,h=520;c.fillStyle='#1b1f25';c.fillRect(x,y,cw,h);c.fillStyle='#111418';c.fillRect(x,y,cw,58);c.fillStyle='#14171c';c.fillRect(x,y,14,h);
    c.beginPath();c.rect(x,y,cw,h);c1ink(c,2.2);
    // зажимы чуть подпрыгивают, когда ящик встаёт
    const jb=4*Math.exp(-Math.max(0,t-14.33)*9)*Math.sin(Math.max(0,t-14.33)*40+i);
    c.fillStyle='#7d858f';c.fillRect(x+cw/2-6,y+58,12,190+jb);c.beginPath();c.rect(x+cw/2-6,y+58,12,190+jb);c1ink(c,1.6);
    c.beginPath();c.roundRect(x+14,y+236+jb,cw-28,26,8);c.fillStyle='#aeb6c0';c.fill();c1ink(c,1.8);c.fillStyle='#e2e7ec';c.fillRect(x+22,y+240+jb,cw-44,5);}
  for(let i=0;i<4;i++){const x=X0+30+cw+16+i*(cw+16)-16;c.fillStyle='#454c57';c.fillRect(x,Y0+30,16,520);c.fillStyle='#6c7480';c.fillRect(x,Y0+30,4,520);}
  {const d=Math.max(0,t-14.33),fl=.09*Math.exp(-d*2.2)*Math.sin(d*13);c.save();c.translate(X0+30+2*(cw+16)+cw/2,Y0+430);c.rotate(.28+fl);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-74+10,-22+12,148,44);c.beginPath();c.rect(-74,-22,148,44);c.fillStyle='#d8cfa6';c.fill();c1ink(c,1.8);
    c.fillStyle='#9b8f62';c.fillRect(-74,-6,148,4);txt(c,'$10 000',0,9,{font:'800 22px Man',fill:'#3a3424'});c.restore();}
  c.fillStyle='#454c57';c.fillRect(X0+16,Y0+570,X1-X0-32,22);c.fillStyle='#6c7480';c.fillRect(X0+16,Y0+570,X1-X0-32,5);
  for(let r=0;r<2;r++)for(let i=0;i<4;i++){const x=X0+125+i*223,y=Y0+760+r*240,R=88;
    c.beginPath();c.arc(x,y,R,0,TAU);c.fillStyle='#3b414b';c.fill();c1ink(c,2.2);c.beginPath();c.arc(x,y,R-14,0,TAU);c.fillStyle='#191c22';c.fill();
    c.save();c.beginPath();c.arc(x,y,R-14,0,TAU);c.clip();c.fillStyle='#0e1013';c.beginPath();c.arc(x-18,y-22,R-14,0,TAU);c.fill();c.restore();
    c.strokeStyle='#69717d';c.lineWidth=4;c.beginPath();c.arc(x,y,R-16,.1,1.4);c.stroke();
    if(r===1&&i===1){// последняя монета: крутится на ребре и ложится
      const wb=c1cl((15.7-t)/1.35),ph=t*(18+30*(1-wb)),sx=wb>0?Math.max(.12,1-.88*wb*Math.abs(Math.sin(ph))):1,cx=x+6,cy=y+8;
      c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(cx+10+6*sx,cy+12,40*sx+6,40,0,0,TAU);c.fill();
      c.beginPath();c.ellipse(cx,cy,40*sx,40,0,0,TAU);c.fillStyle='#c9a24a';c.fill();c1ink(c,2);
      c.strokeStyle='#8f7330';c.lineWidth=3;c.beginPath();c.ellipse(cx,cy,30*sx,30,0,0,TAU);c.stroke();c.fillStyle='rgba(255,240,200,.8)';c.beginPath();c.ellipse(cx-14*sx,cy-14,12*sx,6,-.6,0,TAU);c.fill();}}
  c.restore();
  // столешница стойки: ящик выезжает из-под неё
  c.fillStyle='#16191f';c.fillRect(-200,-400,W+400,880);c.fillStyle='#2a2f38';c.fillRect(-200,470,W+400,10);c.fillStyle='rgba(0,0,0,.55)';c.fillRect(-200,480,W+400,26);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sw,240,0,520,[[0,'rgba(160,190,235,.12)'],[1,'rgba(160,190,235,0)']]);c.fillRect(-200,-400,W+400,880);c.restore();
  const kc=c1out(c1cl((t-14.35)/1.5)),v=Math.max(1000,Math.round(600000*kc/1000)*1000),s='−'+v.toLocaleString('ru-RU').replace(/\s/g,' ')+' $';
  txt(c,s,540,318,{font:'900 124px Mont',fill:'#ff3b30',sw:16,stroke:'rgba(6,8,12,.95)'});txt(c,'В КАССЕ КЛУБА',540,425,{font:'700 30px Man',fill:'#8f99a6',ls:6});};

/* 7. Переводы: телефон вздрагивает на каждом переводе; 10. Ночь: списания одно за другим, телефон дрожит */
const c2buzz=(t,ts,a)=>ts.reduce((s,x)=>{const d=t-x;return d<0||d>.35?s:s+a*Math.exp(-d*9)*Math.sin(d*96);},0);
C2A.transfer=(c,t,u)=>{c1glass(c);c1tumbler(c,250,430,118);
  const k1=c1out(c1cl((t-19.6)/.5)),k2=c1out(c1cl((t-20.5)/.5)),bz=c2buzz(t,[19.6,20.5],9);
  c1phone(c,580+bz,1060,1.22,-.06+bz*.0015,cc=>c1bank(cc,[[-110,k1,'Клуб Миши','Ты','−300 000 $'],[70,k2,'Клуб Миши','Вадим','300 000 $']],k2));
  [19.6,20.5].forEach(x=>{const d=t-x;if(d<0||d>.6)return;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,580,1060,0,620,[[0,`rgba(160,220,255,${.18*(1-d/.6)})`],[1,'rgba(160,220,255,0)']]);c.fillRect(0,0,W,H);c.restore();});};
C2A.pay=(c,t,u)=>{const ts=[];for(let i=0;i<8;i++)ts.push(24.05+i*1.4/8);const bz=c2buzz(t,ts,5);c1glass(c);c1tumbler(c,860,330,104);
  c1phone(c,520+bz,1040,1.22,.05+bz*.0015,cc=>{cc.fillStyle='#06080c';cc.fillRect(-180,-380,360,760);txt(cc,'03:47',0,-250,{font:'300 92px Man',fill:'rgba(255,255,255,.9)'});
    txt(cc,'суббота, 14 апреля',0,-186,{font:'600 22px Man',fill:'rgba(255,255,255,.6)'});
    const n=c1cl((t-24.05)/1.4)*C1PAY.length,top=Math.ceil(n);
    for(let i=0;i<top;i++){const k=c1out(c1cl(n-i)),row=top-1-i;if(row>5)continue;
      cc.save();cc.globalAlpha=k*(1-row*.12);cc.translate(0,-130+row*74-24*(1-k));cc.fillStyle='rgba(38,44,56,.94)';cc.beginPath();cc.roundRect(-160,-32,320,66,16);cc.fill();
      cc.fillStyle='#d9332b';cc.beginPath();cc.roundRect(-146,-18,36,36,9);cc.fill();txt(cc,'М',-128,1,{font:'900 22px Mont',fill:'#fff'});
      txt(cc,C1PAY[i][0],-98,-9,{font:'700 18px Man',fill:'#ffffff',align:'left'});txt(cc,'Списание '+C1PAY[i][1],-98,14,{font:'600 17px Man',fill:'rgba(255,255,255,.7)',align:'left'});cc.restore();}});};
/* 8. Карта: неон над стойкой мигает */
C2A.card=(c,t,u)=>{C1A.card(c,t,u);const f=.5+.5*Math.sin(t*31)*Math.sin(t*7.7);c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,180,0,420,[[0,'rgba(255,79,160,0)'],[.5,`rgba(255,79,160,${.12*f})`],[1,'rgba(255,79,160,0)']]);c.fillRect(-200,0,W+400,H);c.restore();};

/* ===================================================================================
   СТИЛЬ «ПЛОСКИЙ»: те же движения — рты, головы, руки, бумаги; вип со слоями (фон медленнее людей)
   =================================================================================== */
function fPerson2(c,x,y,s,o){c.save();c.translate(x,y);c.scale(s,s);
  const sk=o.sk||'#e0b49a',skS=o.skS||'#b8846e',su=o.suit,suS=o.suitS,sh=o.shirt||'#eef1f4';
  c.fillStyle=su;c.beginPath();c.moveTo(-150,420);c.lineTo(-150,120);c.quadraticCurveTo(-150,40,-70,28);c.lineTo(70,28);c.quadraticCurveTo(150,40,150,120);c.lineTo(150,420);c.fill();
  c.fillStyle=suS;c.beginPath();c.moveTo(40,28);c.lineTo(70,28);c.quadraticCurveTo(150,40,150,120);c.lineTo(150,420);c.lineTo(70,420);c.quadraticCurveTo(80,200,40,28);c.fill();
  c.fillStyle=sh;c.beginPath();c.moveTo(-42,26);c.lineTo(0,150);c.lineTo(42,26);c.fill();
  if(o.tie){c.fillStyle=o.tie;c.beginPath();c.moveTo(-12,46);c.lineTo(12,46);c.lineTo(16,140);c.lineTo(0,160);c.lineTo(-16,140);c.fill();c.fillRect(-14,30,28,18);}
  c.fillStyle=su;c.beginPath();c.moveTo(-42,26);c.lineTo(-70,90);c.lineTo(-50,100);c.lineTo(-6,170);c.lineTo(-30,40);c.fill();c.fillStyle=suS;c.beginPath();c.moveTo(42,26);c.lineTo(70,90);c.lineTo(50,100);c.lineTo(6,170);c.lineTo(30,40);c.fill();
  c.fillStyle=skS;c.fillRect(-34,-30,68,62);c.fillStyle=sk;c.fillRect(-34,-30,30,58);
  c.save();c.translate(0,-20+(o.nod||0)*7);c.rotate(o.tilt||0);c.translate(0,20);const tn=(o.turn||0)*14;
  c.fillStyle=sk;c.beginPath();c.ellipse(0,-88,62,78,0,0,TAU);c.fill();
  c.fillStyle=skS;c.save();c.beginPath();c.ellipse(0,-88,62,78,0,0,TAU);c.clip();c.beginPath();c.moveTo(14+tn*.6,-180);c.quadraticCurveTo(30+tn*.6,-90,8+tn*.6,0);c.lineTo(80,0);c.lineTo(80,-180);c.fill();c.restore();
  [-1,1].forEach(k=>{c.fillStyle=k<0?sk:skS;c.beginPath();c.ellipse(k*62-tn*.25,-86,11,17,0,0,TAU);c.fill();});
  if(o.hair==='bald'){c.fillStyle='rgba(255,255,255,.16)';c.beginPath();c.ellipse(-16+tn*.3,-148,26,9,-.2,0,TAU);c.fill();}
  else if(o.hair){c.fillStyle=o.hc;c.beginPath();c.moveTo(-63,-80);c.quadraticCurveTo(-70,-170,0,-170);c.quadraticCurveTo(70,-170,63,-80);c.quadraticCurveTo(56,-120,30,-128);c.quadraticCurveTo(-10,-118,-40,-126);c.quadraticCurveTo(-58,-112,-63,-80);c.fill();
    if(o.hair==='grey'){c.fillStyle=sk;c.beginPath();c.ellipse(tn*.3,-150,38,22,0,0,TAU);c.fill();}}
  c.save();c.translate(tn,0);
  c.fillStyle=o.bc||'#2a201c';[-1,1].forEach(k=>{c.save();c.translate(k*24,-104+(o.browUp===k?-4:0)-(o.brows||0)*4);c.rotate(k*-.06);c.fillRect(-16,-4,32,8);c.restore();});
  const bl=o.blink??1;c.fillStyle='#1a1416';[-1,1].forEach(k=>{c.beginPath();c.ellipse(k*24+(o.look||0)*6,-86,6.4,Math.max(.8,4.8*bl),0,0,TAU);c.fill();});
  if(o.glasses){c.strokeStyle='#14161c';c.lineWidth=5;[-1,1].forEach(k=>{c.beginPath();c.roundRect(k*24-18,-100,36,26,8);c.stroke();});c.beginPath();c.moveTo(-6,-88);c.lineTo(6,-88);c.stroke();}
  c.fillStyle=skS;c.beginPath();c.moveTo(4,-82);c.lineTo(14,-54);c.lineTo(0,-52);c.fill();
  const tk=o.talk||0;if(tk>.04){const mh=6+22*tk;c.fillStyle='#3a1a1f';c.beginPath();c.roundRect(-17,-37,34,mh,Math.min(10,mh/2));c.fill();c.fillStyle='#efe9df';c.fillRect(-13,-37,26,Math.min(5,mh*.3));c.fillStyle='#7a4a46';c.beginPath();c.roundRect(-12,-37+mh-3,24,5,3);c.fill();}
  else{c.fillStyle='#7a4a46';c.beginPath();c.roundRect(-16,-34,32,6,3);c.fill();if(o.smirk){c.fillRect(14,-38,8,4);}}
  c.restore();c.restore();c.restore();}
// руки: o.hl / o.hr — сдвиг кисти {dx,dy} (поднять — dy < 0)
function fArms2(c,x,y,s,o){c.save();c.translate(x,y);c.scale(s,s);const su=o.suit,suS=o.suitS,sk=o.sk||'#e0b49a',skS=o.skS||'#b8846e';
  [-1,1].forEach(k=>{const h=(k<0?o.hl:o.hr)||{dx:0,dy:0},dx=h.dx,dy=h.dy;
    c.fillStyle=k<0?su:suS;c.beginPath();c.moveTo(k*150,-70);c.quadraticCurveTo(k*160+dx*.3,20+dy*.4,k*120+dx,58+dy);c.lineTo(k*64+dx,66+dy);c.lineTo(k*58+dx,24+dy);c.quadraticCurveTo(k*96+dx*.4,-10+dy*.3,k*104,-80);c.closePath();c.fill();
    c.save();c.translate(dx,dy);
    c.fillStyle='#e9edf2';c.beginPath();c.moveTo(k*64,66);c.lineTo(k*58,26);c.lineTo(k*44,30);c.lineTo(k*50,70);c.closePath();c.fill();
    c.fillStyle=k<0?sk:skS;c.beginPath();c.roundRect(k>0?-2:-50,30,52,40,18);c.fill();c.beginPath();c.ellipse(k*14,40,12,9,k*.5,0,TAU);c.fill();
    c.fillStyle='rgba(0,0,0,.12)';for(let f=0;f<3;f++)c.fillRect((k>0?6:-44)+f*12,58,2,10);c.restore();});c.restore();}
const fbl=(t,ph)=>c1blink(t,ph)<1?.1:1;
C2F.meet=(c,t,u)=>{const k=c1io(u),px=lp(-30,26,k);c.fillStyle='#5f6b79';c.fillRect(0,0,W,H);
  c.save();c.translate(px*.25,0);c.beginPath();c.rect(-40,170,W+80,760);c.clip();c.translate(-30,0);c.scale(1.06,1);c1city(c,560,true,5);c.restore();
  c.save();c.translate(px*.6,0);c.fillStyle='#2f3540';for(let i=-1;i<6;i++)c.fillRect(-10+i*270,160,20,780);c.fillRect(-300,160,W+600,20);c.fillRect(-300,920,W+600,22);
  c.fillStyle='#4f5966';c.fillRect(-300,0,W+600,160);c.fillStyle='#dfe6ec';c.fillRect(250,70,580,12);c.restore();
  c.save();c.translate(px,0);
  const tC=[[1.4,2.45],[2.75,3.55]],tR=[[2.45,3.3],[3.75,4.6]],tL=[[3.45,4.45]],lean=c2k(t,[[1.1,0],[2.1,1],[4.1,1]]);
  const P=[[170,880,1.32,'#3a3f4a','#252b35','#26324c',0,'short',1,'#2a2220',{talk:c2talk(t,tL,2),turn:c2k(t,[[0,.7],[3,.7],[3.4,.1]]),nod:c2bump(t,[1.9,4.05]),tilt:.03*Math.sin(t*6)*c2on(t,tL),blink:fbl(t,1.7)}],
    [900,880,1.32,'#2a3346','#1a2130',null,1,'part',0,'#5a4030',{talk:c2talk(t,tR,3),turn:c2k(t,[[0,-.8],[1.6,-.8],[2.3,-.1]]),nod:c2bump(t,[2.55,3.9]),tilt:.03*Math.sin(t*6.7)*c2on(t,tR),blink:fbl(t,2.6)}],
    [540,800+30*lean,1.5+.06*lean,'#22262e','#15181e','#6a1f28',0,'grey',0,'#a9adb3',{talk:c2talk(t,tC,1),turn:c2k(t,[[0,.2],[1.3,0],[3.7,0],[4.2,.4]]),nod:c2bump(t,[1.95,3.15]),tilt:.03*Math.sin(t*7.3)*c2on(t,tC),blink:fbl(t,.4)}]];
  P.forEach(([x,y,s])=>fChair(c,x,y,s));
  P.forEach(([x,y,s,su,suS,tie,bu,hr,gl,hc,a])=>fPerson2(c,x,y,s,{suit:su,suitS:suS,tie,browUp:bu,hair:hr,hc,glasses:gl,look:a.turn,shirt:'#e9edf2',...a}));
  c.fillStyle='#3b2a20';c.fillRect(-300,1190,W+600,H);c.fillStyle='#4a3628';c.fillRect(-300,1190,W+600,22);c.fillStyle='rgba(190,205,220,.07)';[120,420,720].forEach(x=>{c.beginPath();c.moveTo(x,1212);c.lineTo(x+120,1212);c.lineTo(x+200,H);c.lineTo(x+60,H);c.fill();});
  const ks=c1io(c1cl((t-1.5)/2.8)),hold=c1cl(1-(ks-.5)/.28),pp=[];
  [[330,-.14],[540,0],[760,.14]].forEach(([x,a],j)=>{const s=1+.9*ks,X=x+(540-x)*.5*ks,Y=1250+380*ks;pp.push([X-x,Y-1250]);c.save();c.translate(X,Y);c.rotate(a*(1-ks));c.scale(s,s*.5);
    c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-66,-86,150,200);c.fillStyle='#f1f3f0';c.fillRect(-75,-100,150,200);c.fillStyle='#9aa0a8';for(let i=0;i<7;i++)c.fillRect(-55,-80+i*22,i?100:60,6);c.restore();});
  const hand=(j,s)=>({dx:pp[j][0]*hold/s,dy:pp[j][1]*hold/s*.8});
  fArms2(c,170,1205-56*1.32,1.32,{suit:'#3a3f4a',suitS:'#252b35',hr:hand(0,1.32)});
  fArms2(c,900,1205-56*1.32,1.32,{suit:'#2a3346',suitS:'#1a2130',hl:hand(2,1.32)});
  fArms2(c,540,1205-56*1.5,1.5,{suit:'#22262e',suitS:'#15181e',hl:hand(1,1.5)});
  c.restore();
  const op=c1out(c1cl((t-.9)/.6));if(op<1){const hcl=H/2*(1-op);c.fillStyle='#05070b';c.fillRect(-100,-100,W+200,hcl+100);c.fillRect(-100,H-hcl,W+200,hcl+100);}
};
C2F.boss=(c,t,u)=>{const k=c1io(u),px=lp(-36,30,k),tB=[[5.05,5.95],[6.15,6.85],[7.2,8.3]],lean=c2k(t,[[5.2,0],[5.9,1]]),ld=c2k(t,[[6.15,0],[6.4,1],[6.95,1],[7.25,0]]);
  c.fillStyle='#2e1c12';c.fillRect(0,0,W,H);
  c.save();c.translate(px*.4,0);for(let i=-3;i<15;i++){c.fillStyle=i%2?'#3a2416':'#33200f';c.fillRect(i*92,0,92,1200);}
  c.save();c.beginPath();c.rect(230,180,620,520);c.clip();c.translate(-px*.25,0);c1city(c,560,false,11);c.restore();c.fillStyle='#120a06';c.fillRect(220,170,640,14);c.fillRect(220,696,640,14);c.fillRect(220,170,14,540);c.fillRect(846,170,14,540);c.fillRect(533,170,14,540);c.restore();
  c.save();c.translate(px,0);
  fChair(c,540,760,1.7,'#24170f');
  fPerson2(c,540,760+26*lean,1.6+.07*lean,{suit:'#1f232c',suitS:'#121419',tie:'#6a1a22',hair:'grey',hc:'#c9c9cc',sk:'#e2b29c',skS:'#b07e6a',talk:c2talk(t,tB,4),nod:Math.min(1,c2bump(t,[5.5,6.32,7.95])*.8+ld),turn:c2k(t,[[4.8,.25],[5.2,0],[7,0],[7.3,-.3],[7.8,0]]),tilt:.025*Math.sin(t*6.4)*c2on(t,tB),blink:fbl(t,1.1),smirk:t>7.9?1:0,look:ld*.2});
  c.fillStyle='#3a2418';c.fillRect(-300,1190,W+600,730);c.fillStyle='#4a3020';c.fillRect(-300,1190,W+600,24);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,170,1080,0,620,[[0,`rgba(255,190,120,${.28*(1+.05*Math.sin(t*23))})`],[1,'rgba(255,190,120,0)']]);c.fillRect(-300,0,W+600,H);c.restore();
  c.fillStyle='#b08a3a';c.fillRect(165,980,12,220);c.fillStyle='#1d5a3a';c.beginPath();c.moveTo(70,1000);c.quadraticCurveTo(171,900,272,1000);c.closePath();c.fill();c.fillStyle='rgba(255,236,190,.9)';c.fillRect(80,996,182,8);
  c.fillStyle='#55703a';c.beginPath();c.moveTo(260,1300);c.lineTo(820,1300);c.lineTo(900,1560);c.lineTo(180,1560);c.fill();c.fillStyle='#e8e2d0';c.fillRect(180,1560,720,24);
  c.fillStyle='#8f8a7e';c.beginPath();c.moveTo(250,1420);c.lineTo(830,1420);c.lineTo(838,1446);c.lineTo(242,1446);c.fill();c.fillStyle='#5f86a6';c.beginPath();c.ellipse(720,1370,60,22,0,0,TAU);c.fill();
  [[300,1360],[400,1352],[500,1360],[600,1352],[280,1500],[400,1492],[520,1500],[640,1492],[760,1500]].forEach(([x,y])=>{const s=.8+(y-1352)/148*.3;c.fillStyle='#f2ede2';c.fillRect(x-28*s,y-24*s,56*s,36*s);fp(c,[[x-34*s,y-24*s],[x,y-54*s],[x+34*s,y-24*s]],'#a44a34');c.fillStyle='#e2a64a';c.fillRect(x-7*s,y-12*s,14*s,12*s);});
  for(let i=0;i<10;i++){c.fillStyle='#2f5a24';c.beginPath();c.arc(230+i*62,1318,13,0,TAU);c.fill();}
  c.fillStyle='#f6f1e4';c.fillRect(310,1610,460,64);txt(c,'«РАЙ МИЛЛИОНЕРОВ»',540,1644,{font:'800 38px Man',fill:'#2a1a12'});
  // договор справа: едет к тебе
  const dk=c2k(t,[[7.5,0],[8.3,1]]),dX=880-60*dk,dY=1260+520*dk,ds=1+.7*dk;c.save();c.translate(dX,dY);c.rotate(.12-.1*dk);c.scale(ds,ds*.55);c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-60,-80,140,190);c.fillStyle='#f3efe6';c.fillRect(-70,-95,140,190);
    c.fillStyle='#9aa0a8';for(let i=0;i<6;i++)c.fillRect(-52,-75+i*22,i?100:60,6);c.fillStyle='#16181e';c.fillRect(-20,40,90,8);c.restore();C2LAST.boss=[dX+px,dY];
  // руки: левая говорит, правая тычет в макет и двигает договор
  const wUp=c2k(t,[[5.25,0],[5.55,1],[6,1],[6.3,0]]),wM=c2k(t,[[6.1,0],[6.45,1],[6.95,1],[7.3,0]]),wS=c2k(t,[[6.95,0],[7.35,1],[8.25,1],[8.55,0]]),tap=10*c2bump(t,[6.62,6.86],.05);
  const s=1.6,hr={dx:(-60*wM+(dX-560)*wS)/s*.6,dy:((220+tap)*wM+(dY-1220)*wS*.8)/s};
  fArms2(c,540,1205-56*s,s,{suit:'#1f232c',suitS:'#121419',sk:'#e2b29c',skS:'#b07e6a',hl:{dx:-75*wUp+8*Math.sin(t*9)*wUp,dy:-135*wUp},hr});
  c.restore();};
// вип плоско: фон едет медленнее людей
function fVip(c,t,o){const px=o.px||0,py=o.py||0,z=o.z||1;c.fillStyle='#2c3644';c.fillRect(-400,-400,W+800,H+800);
  c.save();c.translate(540,960);c.scale(z*.96,z*.96);c.translate(-540+px*.45,-960+py*.45);
  for(let j=-2;j<18;j++)for(let i=-3;i<11;i++){const x=i*140+(j%2?70:0),y=j*120;c.fillStyle=(i+j)%2?'#36424f':'#3d4a58';c.beginPath();c.moveTo(x,y-60);c.lineTo(x+70,y);c.lineTo(x,y+60);c.lineTo(x-70,y);c.fill();c.fillStyle='#4f6070';c.beginPath();c.ellipse(x-14,y-14,24,16,-.6,0,TAU);c.fill();}
  c.fillStyle='#5a6d82';c.beginPath();c.arc(560,470,140,0,TAU);c.fill();c.fillStyle='#f2f8ff';c.beginPath();c.arc(560,470,86,0,TAU);c.fill();c.restore();
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,-120,1050,0,980,[[0,`rgba(255,60,170,${.1+.12*bp})`],[1,'rgba(255,60,170,0)']]);c.fillRect(0,0,W,H);c.restore();
  C2H.fvipBg&&C2H.fvipBg(c,t);
  c.save();c.translate(540,960);c.scale(z,z);c.translate(-540+px,-960+py);
  c.fillStyle='#3e4b5b';c.fillRect(-400,820,W+800,420);
  const M=o.mi,V=o.va;
  fPerson2(c,300,930+24*(M.lean||0),1.25+.06*(M.lean||0),{suit:'#aab4c3',suitS:'#7d8799',hair:'bald',sk:'#e0b49a',skS:'#a9786a',smirk:1,shirt:'#aab4c3',...M});
  fPerson2(c,800,920+20*(V.lean||0),1.25+.05*(V.lean||0),{suit:'#1c2232',suitS:'#10141e',tie:'#2b3654',hair:'part',hc:'#c9a46a',sk:'#e6bda5',skS:'#b0826e',...V});
  c.fillStyle='#2b3f4b';c.beginPath();c.ellipse(540,1560,640,300,0,0,TAU);c.fill();c.fillStyle='#3c5563';c.beginPath();c.ellipse(540,1510,580,230,0,0,TAU);c.fill();
  fArms2(c,300,1290-56*1.25,1.25,{suit:'#aab4c3',suitS:'#7d8799',hr:M.hr});
  const L=V.lift||0;fArms2(c,800,1290-56*1.25,1.25,{suit:'#1c2232',suitS:'#10141e',sk:'#e6bda5',skS:'#b0826e',hr:{dx:-30*L,dy:-260*L}});
  const gl=c1cl(L/.3);c.save();c.translate(800+(24-30*L)*1.25+lp(98,8,gl),1220+(50-260*L)*1.25+lp(3,-26,gl));c.scale(1+.25*L,1+.25*L);c.fillStyle='#b07a34';c.fillRect(-28,-35,56,70);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(-33,-59,66,100);c.restore();
  c.restore();}
C2F.misha=(c,t,u)=>{const k=c1io(u),tM=[[10.75,11.55],[11.75,12.45],[12.7,13.75]],wUp=c2k(t,[[10.95,0],[11.3,1],[12.25,1],[12.5,0]]),tapY=c2k(t,[[12.45,-60],[12.55,0],[12.78,-70],[13.08,-70],[13.15,0],[13.5,0]]);
  fVip(c,t,{z:lp(1.2,1.34,k),px:lp(120,210,k),py:lp(-20,0,k),
    mi:{talk:c2talk(t,tM,5),lean:c2k(t,[[10.5,0],[11.1,1]]),turn:c2k(t,[[10.4,.6],[10.75,.1],[12.4,.1],[12.55,.8],[12.8,.8],[12.95,.1]]),nod:c2bump(t,[11.3,12.2,13.4]),tilt:.035*Math.sin(t*9)*c2on(t,tM),blink:fbl(t,.7),
      hr:{dx:40*wUp+20*Math.sin(t*8.5)*wUp,dy:-210*wUp+(t>12.45&&t<13.5?tapY:0)}},
    va:{turn:c2k(t,[[10.4,-.8],[13.2,-.8],[13.5,-.2]]),look:-.8,blink:fbl(t,2.1),lift:.25*c2k(t,[[11.85,0],[12.2,1],[12.6,1],[12.95,0]])}});};
C2F.vadim=(c,t,u)=>{const k=c1io(u),tV=[[17.45,18.15],[18.35,18.85]];
  fVip(c,t,{z:lp(1.2,1.34,k),px:lp(-140,-250,k),py:lp(-20,0,k),
    va:{turn:c2k(t,[[16.8,-.8],[17.1,-.8],[17.45,-.1]]),look:c2k(t,[[16.8,-.8],[17.45,0]]),lean:c2k(t,[[17.2,0],[17.8,1]]),talk:c2talk(t,tV,6),smirk:t>18.05?1:0,nod:c2bump(t,[17.95,18.6]),tilt:.03*Math.sin(t*8)*c2on(t,tV),blink:fbl(t,1.3),lift:c2k(t,[[18.4,0],[18.95,1]])},
    mi:{turn:c2k(t,[[16.8,.1],[17.2,.6]]),look:.6,nod:c2bump(t,[18.2,18.75]),blink:fbl(t,.2)}});};
C2F.doc=C2A.doc;C2F.doc2=C2A.doc2;C2F.till=C2A.till;C2F.transfer=C2A.transfer;C2F.pay=C2A.pay;C2F.card=C2A.card;

/* ---------- кадр: место со своей камерой → переход → цвет → HUD и субтитры ---------- */
let C2O=null;
function c2buf(i){if(!C2O)C2O=[mk(W,H),mk(W,H)];const x=C2O[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function c2shot(c,i,t){const [a,b,name]=C1SH[i],u=c1cl((t-a)/(b-a)),M=c2M(name,t,u);c.save();c.transform(M.a,M.b,M.c,M.d,M.e,M.f);
  c.fillStyle=C2BG[name]||'#0b0e13';c.fillRect(-W,-H,3*W,3*H);const SC=C1S==='flat'?C2F:C2A;c1nofin(()=>(SC[name]||C1A[name])(c,t,u));c.restore();return M;}
function c2whip(c,i0,t,tc,TR){const d=.15,p=c1cl((t-(tc-d))/(2*d)),dir=TR[1]||1,vert=TR[0]==='whipv',D=vert?H:W;
  const s=D*eio(p),v=D*(eio(c1cl(p+.02))-eio(c1cl(p-.02)))/.04/(2*d),A=c2buf(0),B=c2buf(1);c2shot(A,i0,t);c2shot(B,i0+1,t);
  c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(300,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-dir*s+dir*(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);
    if(vert){c.drawImage(A.canvas,0,o);c.drawImage(B.canvas,0,o+dir*H);}else{c.drawImage(A.canvas,o,0);c.drawImage(B.canvas,o+dir*W,0);}}
  c.globalAlpha=1;}
function c2diveOut(c,i,t,tc){const k=c1cl((t-(tc-.3))/.3),A=c2buf(0),M=c2shot(A,i,t),q0=C2LAST.boss?M.transformPoint(new DOMPoint(C2LAST.boss[0],C2LAST.boss[1])):{x:540,y:1300},q={x:Math.max(160,Math.min(920,q0.x)),y:Math.max(320,Math.min(1640,q0.y))};
  const z=1+5.5*Math.pow(k,2.4),cx=lp(q.x,540,k*k),cy=lp(q.y,960,k*k),n=k>.12?7:1;c.fillStyle='#000';c.fillRect(0,0,W,H);
  for(let j=0;j<n;j++){const zj=z*(1-.11*k*j/Math.max(1,n-1));c.globalAlpha=1/(j+1);c.save();c.translate(cx,cy);c.scale(zj,zj);c.translate(-q.x,-q.y);c.drawImage(A.canvas,0,0);c.restore();}
  c.globalAlpha=1;const fa=Math.pow(k,3)*.85;if(fa>0){c.fillStyle=`rgba(255,236,210,${fa})`;c.fillRect(0,0,W,H);}}
function c2in(c,i,t,tc,dur,z0,col,fa0,fd){const k=c1cl((t-tc)/dur),A=c2buf(0);c2shot(A,i,t);const z=1+z0*Math.pow(1-k,2);
  c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(A.canvas,0,0);c.restore();
  const fa=fa0*Math.pow(1-c1cl((t-tc)/fd),2);if(fa>0){c.fillStyle=`rgba(${col},${fa})`;c.fillRect(0,0,W,H);}}
CLIP.draw=(c,t)=>{let i=0;while(i+1<C1SH.length&&t>=C1SH[i+1][0])i++;const [a,b,name,pz,loc]=C1SH[i],nx=C1SH[i+1],tn=nx?nx[0]:1e9,Tn=C2TR[tn],Tc=C2TR[a];
  const wh=T=>T&&(T[0]==='whip'||T[0]==='whipv');
  if(wh(Tn)&&t>tn-.15)c2whip(c,i,t,tn,Tn);
  else if(wh(Tc)&&t<a+.15)c2whip(c,i-1,t,a,Tc);
  else if(Tn&&Tn[0]==='dive'&&t>tn-.3)c2diveOut(c,i,t,tn);
  else if(Tc&&Tc[0]==='dive'&&t<a+.3)c2in(c,i,t,a,.3,.38,'255,236,210',.85,.16);
  else if(Tc&&Tc[0]==='flash'&&t<a+.2)c2in(c,i,t,a,.2,.07,'255,255,255',.8,.2);
  else c2shot(c,i,t);
  if(C1S==='flat'){vignette(c,.35);grain(c,Math.floor(t*30),.02);}else fin10(c,t,{...C1FIN[C1FK[name]],gr:.03});
  c1hud(c,t,loc);c1card(c,t);c1subs(c,t);
  if(t<.12){c.fillStyle=`rgba(255,255,255,${.75*(1-t/.12)})`;c.fillRect(0,0,W,H);}};
