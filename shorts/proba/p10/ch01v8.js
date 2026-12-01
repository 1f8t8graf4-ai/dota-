"use strict";
/* «Духless» глава 01 v8 — пробные сцены (01.12). Андрей на v7: «ты не веришь происходящему: всё плоское, Миша просто стоит,
   объекты калечные». Правило v8: в каждом кадре — настоящее место и 3 плана (размытый передний — действие — живой фон),
   люди в среде и в действии, свет из самой сцены (окно, лампа, переноска), камера едет сквозь пространство.
   Мир в сантиметрах: x вправо, y вниз (пол y=0, вверх — минус), z вглубь.
   Кадры:  node render.mjs ch01v8 meet|boss|site|all <папка> shots 1,2.5
   Ролик:  N=<кадров> node render.mjs ch01v8 all out.mp4   (all = три сцены подряд, 11,6 с) */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','700 40px Cav','700 40px Osw','300 40px Osw','600 40px JBM'];
const S8={};
// длительность проб и место сцены в главе (для субтитров и HUD)
const S8L={meet:[4.8,0,'09:14 · МОСКВА-СИТИ'],boss:[3.4,4.8,'19:05 · КАБИНЕТ ШЕФА'],site:[3.4,12.06,'23:41 · КЛУБ МИШИ, СТРОЙКА']};
const S8ORD=['meet','boss','site'];

/* ---------- общее ---------- */
const L8=k=>K7.buf('l8'+k);
// слой с размытием: рисуем в свой холст и кладём с blur — так получается глубина резкости по планам
function lay8(c,k,px,fn,a=1){const g=L8(k);fn(g);c.save();reset(c);c.globalAlpha=a;if(px>.3)c.filter=`blur(${px.toFixed(1)}px)`;c.drawImage(g.canvas,0,0);c.restore();}
// человек nightB по грудь в точке мира (x,y,z) — y это подбородок; k — см на единицу рисунка
function man8(c,cam,x,y,z,fn,P,k=.86){const q=cam.P(x,y,z);if(q[2]<=3)return null;bust7(c,q[0],q[1],q[3]*k,fn,P);return q;}
// обрезка «ниже края стола»: всё, что ниже экранной линии стола у человека, не рисуем
function clipAbove(c,yLine){c.beginPath();c.rect(-200,-200,W+400,yLine+200);c.clip();}
const hh8=(t,a)=>c2hh(t,a);
// кресло руководителя: спинка и подлокотники кожей, по точке (x,z), смотрит к столу (dir=+1 — спинкой к окну)
function chair8(c,cam,x,z,o={}){const col=o.col||'#16161a',hi=o.hi||'rgba(255,240,220,.16)',bw=o.w||30,top=o.top??-150;
  const q=pj(cam,[[x-bw,top,z],[x+bw,top,z],[x+bw+3,-78,z],[x-bw-3,-78,z]]);if(!q)return;
  c.save();c.beginPath();const r=(q[1][0]-q[0][0])*.28;c.moveTo(q[3][0],q[3][1]);c.lineTo(q[0][0],q[0][1]+r);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+r,q[0][1]);
  c.lineTo(q[1][0]-r,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+r);c.lineTo(q[2][0],q[2][1]);c.closePath();
  c.fillStyle=LG(c,q[0][0],0,q[1][0],0,[[0,mixc(col,'#000000',.4)],[.3,col],[.7,mixc(col,'#ffffff',.08)],[1,mixc(col,'#000000',.5)]]);c.fill();
  // стёжка и блик кожи
  c.clip();c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=Math.max(1,q[0][2]?2:2);for(let i=1;i<4;i++){const y=lp(q[0][1],q[3][1],i/4);c.beginPath();c.moveTo(q[0][0],y);c.lineTo(q[1][0],y);c.stroke();}
  c.fillStyle=LG(c,q[0][0],0,q[1][0],0,[[0,'rgba(255,255,255,0)'],[.18,hi],[.3,'rgba(255,255,255,0)']]);c.fillRect(0,0,W,H);c.restore();}
// кофе в перспективе: чашка с ручкой на блюдце, тёмный кофе с пенкой, пар. (x,z) — на столе y=Y
function cup8(c,cam,t,x,z,Y=-74,o={}){const b=cam.P(x,Y,z),q=b[3],R=4.4*q,Hc=6.2*q;
  // наклон взгляда: насколько сверху смотрим — сжатие эллипсов
  const up=cam.P(x,Y-10,z),ey=cl(Math.abs((b[1]-up[1])/(10*q)),.2,.75);
  const x0=b[0],y0=b[1];K7.contact(c,x0+R*.4,y0+R*.15*ey,R*2.6,R*2.6*ey,.6);
  // блюдце
  c.fillStyle=LG(c,x0-R*2.2,0,x0+R*2.2,0,[[0,'#cfc9be'],[.45,'#f4f1ea'],[1,'#a9a397']]);c.beginPath();c.ellipse(x0,y0,R*2.2,R*2.2*ey,0,0,TAU);c.fill();
  c.fillStyle='rgba(0,0,0,.12)';c.beginPath();c.ellipse(x0,y0,R*1.35,R*1.35*ey,0,0,TAU);c.fill();
  // ручка (справа, к свету)
  c.strokeStyle='#e9e5dd';c.lineWidth=R*.28;c.beginPath();c.ellipse(x0+R*1.08,y0-Hc*.5,R*.42,Hc*.3,0,-1.4,1.4);c.stroke();c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=R*.08;c.stroke();
  // стенка
  c.beginPath();c.moveTo(x0-R,y0-Hc);c.lineTo(x0-R*.82,y0-R*.1);c.ellipse(x0,y0-R*.1,R*.82,R*.82*ey,0,Math.PI,0,true);c.lineTo(x0+R,y0-Hc);c.closePath();
  c.fillStyle=LG(c,x0-R,0,x0+R,0,[[0,'#bdb7ab'],[.3,'#f7f5f0'],[.42,'#ffffff'],[.75,'#d9d4ca'],[1,'#9b9488']]);c.fill();
  // верх: кромка, кофе с пенкой
  c.fillStyle='#f3f0ea';c.beginPath();c.ellipse(x0,y0-Hc,R,R*ey,0,0,TAU);c.fill();
  c.fillStyle=RG(c,x0-R*.2,y0-Hc-R*.15*ey,0,R*.9,[[0,'#6b4426'],[.55,'#3e2312'],[.85,'#2a160a'],[1,'#1a0d05']]);c.beginPath();c.ellipse(x0,y0-Hc+R*.06*ey,R*.86,R*.86*ey,0,0,TAU);c.fill();
  c.strokeStyle='rgba(196,150,100,.55)';c.lineWidth=R*.1;c.beginPath();c.ellipse(x0,y0-Hc+R*.06*ey,R*.74,R*.74*ey,0,0,TAU);c.stroke();
  c.fillStyle='rgba(255,236,210,.4)';c.beginPath();c.ellipse(x0-R*.35,y0-Hc-R*.05*ey,R*.22,R*.08*ey,-.2,0,TAU);c.fill();
  if(o.steam!==false)K7.steam(c,t,x0,y0-Hc,{n:9,rise:22*q,r0:2*q,r1:9*q,a:.13,seed:o.seed||3,sway:3*q});}
// окно-стекло с городом: квадрат мира, внутри — 2D-город с параллаксом (сдвиг по камере)
function window8(c,cam,pts,drawCity){const q=pj(cam,pts);if(!q)return null;c.save();PP(c,q);c.clip();drawCity(c,q);c.restore();return q;}
// облака: мягкие спрайты ползут по небу
function clouds8(c,t,y0,h,a,seed=2,sp=6){const S=smokeSprites();c.save();c.globalCompositeOperation='screen';
  for(let i=0;i<9;i++){const r=260+260*H1(seed+i*3.3),x=((H1(seed+i*7.1)*(W+900)+t*sp*(.6+.8*H1(i)))%(W+900))-450,y=y0+H1(seed+i*5.7)*h;c.globalAlpha=a*(.5+.5*H1(i*9.3+seed));c.drawImage(S[i%4],x-r,y-r*.3,r*2,r*.6);}c.restore();}
// лист бумаги на плоскости стола (центр, угол), с мягкой тенью
function sheet8(c,cam,img,cx,cz,w,h,a,Y=-74.25,lift=0){const ca=Math.cos(a),sa=Math.sin(a);
  const O=[cx-w/2*ca+h/2*sa,Y-lift,cz-w/2*sa-h/2*ca+h],U=[w*ca,0,w*sa],V=[-h*sa,0,-h*ca];
  const corners=[[O[0],O[2]],[O[0]+U[0],O[2]+U[2]],[O[0]+U[0]+V[0],O[2]+U[2]+V[2]],[O[0]+V[0],O[2]+V[2]]];
  const sq=corners.map(([x,z])=>cam.P(x+1.5+lift*.6,Y,z-2-lift*.6));c.save();c.filter=`blur(${(5+lift*3).toFixed(1)}px)`;c.fillStyle=`rgba(12,6,2,${.45-lift*.05})`;PP(c,sq);c.fill();c.restore();
  texPlane(c,cam,img,O,U,V,4,6);}

/* ================= 1–2. ПЕРЕГОВОРНАЯ: утро, Москва-Сити. Ты открываешь глаза — все чего-то от тебя хотят ================= */
// дневной город за стеклом с параллаксом: px — сдвиг от камеры
function city8day(c,q,px,seed,hy){c1city(c,hy,true,seed);c.save();c.globalCompositeOperation='screen';
  c.fillStyle=RG(c,W*.95,hy-700,0,1100,[[0,'rgba(255,246,226,.7)'],[.4,'rgba(255,238,210,.22)'],[1,'rgba(255,230,200,0)']]);c.fillRect(0,0,W,H);c.restore();}
const M8={XL:-300,XR:300,HC:-285,ZB:760,TY:-74,TX:80,TZ0:60,TZ1:540};
function meet8(c,t,o={}){const u=eio(cl(t/4.8)),hh=hh8(t,.55);
  const E=[hh[0]*.6+lp(-4,6,u),-116+hh[1]*.5,lp(-40,20,u)],T=[lp(-6,12,u),-28+hh[1]*.3,620],cam=C3(E,T,1420,hh[2]*.6+lp(-.012,.008,u));
  const {XL,XR,HC,ZB,TY,TX,TZ0,TZ1}=M8,camz=E[2],hy=cam.P(E[0],E[1],1e6)[1];
  // --- дальний план: город в стекле (резкий чуть размыт — фокус на людях)
  lay8(c,'mbg',2.2,g=>{g.fillStyle='#4d5560';g.fillRect(0,0,W,H);
    window8(g,cam,[[XL,0,ZB],[XR,0,ZB],[XR,HC,ZB],[XL,HC,ZB]],(x)=>{x.save();x.translate(-E[0]*.35,0);city8day(x,null,0,5,hy+40);x.restore();clouds8(x,t,hy-900,420,.35,4,10);});
    window8(g,cam,[[XR,0,300],[XR,0,ZB],[XR,HC,ZB],[XR,HC,300]],(x)=>{x.save();x.translate(260-E[0]*.2,0);city8day(x,null,0,9,hy+60);x.restore();clouds8(x,t,hy-800,400,.3,9,12);
      x.fillStyle='rgba(255,248,230,.12)';x.fillRect(0,0,W,H);});
    // за стеклом: стая птиц пересекает небо
    {const wq=pj(cam,[[XL,0,ZB],[XR,0,ZB],[XR,HC,ZB],[XL,HC,ZB]]);if(wq){g.save();PP(g,wq);g.clip();g.strokeStyle='rgba(40,46,56,.75)';g.lineCap='round';
      for(let i=0;i<9;i++){const bx=lp(wq[0][0]-200,wq[1][0]+200,cl(t/4.8*1.1-.05+H1(i)*.12)),by=lp(wq[2][1],wq[0][1],.25)+(H1(i*3)-.5)*120+Math.sin(t*2+i)*6,ww=10+6*H1(i*5),fl=Math.sin(t*14+i*2)*.6;
        g.lineWidth=2.4;g.beginPath();g.moveTo(bx-ww,by-ww*.4*fl);g.quadraticCurveTo(bx-ww*.4,by-ww*.5,bx,by);g.quadraticCurveTo(bx+ww*.4,by-ww*.5,bx+ww,by-ww*.4*fl);g.stroke();}g.restore();}}
    // рамы и переплёты
    for(const x of [XL,-110,110,XR])ln3(g,cam,[x,0,ZB],[x,HC,ZB],'#262b33',7);ln3(g,cam,[XL,-34,ZB],[XR,-34,ZB],'#262b33',5);
    for(const z of [300,450,600,ZB])ln3(g,cam,[XR,0,z],[XR,HC,z],'#262b33',7);ln3(g,cam,[XR,-34,300],[XR,-34,ZB],'#262b33',5);
    // комната: потолок с линейными светильниками, ковролин, левая стена — матовое стекло в коридор
    const lamp=z=>lampSum(z,[160,360,560],90);
    corridor(g,cam,{z0:camz+20,z1:ZB,n:60,xl:XL,xr:XR,h:-HC,
      floor:z=>s3(m3(h3('#22262c'),h3('#4c525a'),.25+.35*z/ZB)),ceil:z=>s3(m3(h3('#2a2e34'),h3('#7d838a'),.1+.4*lamp(z)+.2*z/ZB)),
      wallL:z=>s3(m3(h3('#8d969f'),h3('#c9d0d6'),.3+.5*z/ZB),.96)});
    fq(g,cam,[[XR,0,camz+20],[XR,0,300],[XR,HC,300],[XR,HC,camz+20]],'#b5aa9c');
    for(const z of [160,360,560]){fq(g,cam,[[-140,HC+1,z],[140,HC+1,z],[140,HC+1,z+14],[-140,HC+1,z+14]],'rgba(255,253,246,.98)');glow3(g,cam,[0,HC+4,z],170,'#fffaf0',.22);}
    // за матовым стеклом коридора: силуэты идут, огни
    g.save();const wl=pj(cam,[[XL,0,camz+20],[XL,0,ZB],[XL,HC,ZB],[XL,HC,camz+20]]);if(wl){PP(g,wl);g.clip();
      for(let i=0;i<3;i++){const z=((t*55*(i%2?1:-1)+i*330)%900+900)%900+60,p=cam.P(XL-60,0,z);pers3(g,p[0],p[1],172*p[3],{col:'rgba(60,66,76,.45)'});}
      g.fillStyle='rgba(225,232,238,.5)';g.fillRect(0,0,W,H);
      g.fillStyle='rgba(255,255,255,.35)';const b1=cam.P(XL,-150,camz+20),b2=cam.P(XL,-150,ZB);g.beginPath();g.moveTo(b1[0],b1[1]-30*b1[3]);g.lineTo(b2[0],b2[1]-30*b2[3]);g.lineTo(b2[0],b2[1]+30*b2[3]);g.lineTo(b1[0],b1[1]+30*b1[3]);g.fill();}g.restore();
  });
  // --- средний план: люди, стол, вещи (резко)
  const lean=e=>eio(cl((t-e)/.7)),lk=[lean(2.2),lean(2.35),lean(2.5)];
  const tl=[[2.25,3.0],[3.4,4.3]],tc=[[2.2,2.95],[3.05,3.9]],tr=[[2.5,3.35],[3.95,4.6]];
  // дальний: у окна во главе стола, против света — контур от окна
  chair8(c,cam,0,TZ1+46,{w:34,top:-160,col:'#141418',hi:'rgba(255,250,240,.3)'});
  {const q=cam.P(0,-76,TZ1+30);c.save();clipAbove(c,q[1]);man8(c,cam,0,-123,TZ1+30-14*lk[0],c2person,P7C({open:.42*c1blink(t,.4),dx:.15,look:.04,talk:c2talk(t,tc,1),nod:.4*lk[0],ty:70,F:{...FD7.day,rim:'#fff7e6'}}));c.restore();}
  // справа посередине стола
  chair8(c,cam,TX+40,420,{w:26,top:-150,col:'#1a1a1f'});
  {const q=cam.P(TX+24,-76,410);c.save();clipAbove(c,q[1]);man8(c,cam,TX+22-10*lk[2],-121,410,c2person,P7R({open:.46*c1blink(t,2.6),dx:-.9,look:-.24,talk:c2talk(t,tr,3),nod:.4*lk[2],tilt:-.04*lk[2],ty:70,wide:.88}));c.restore();}
  // стол: орех, торец, отражение окна, солнечные полосы
  texPlane(c,cam,walnut10(),[-TX,TY,TZ1],[2*TX,0,0],[0,0,-(TZ1-TZ0)],6,26);
  {const a=pj(cam,[[-TX,TY,TZ1],[TX,TY,TZ1],[TX,TY,TZ0],[-TX,TY,TZ0]]);if(a){c.save();PP(c,a);c.clip();c.globalCompositeOperation='screen';
    const f=cam.P(0,TY,TZ1),n=cam.P(0,TY,TZ0+150);c.fillStyle=LG(c,0,f[1],0,n[1],[[0,'rgba(220,232,245,.5)'],[.5,'rgba(220,232,245,.12)'],[1,'rgba(220,232,245,0)']]);c.fillRect(0,0,W,H);
    // солнце из правого окна ложится косыми полосами
    for(let i=0;i<4;i++){const z0=330+i*120,s=[[TX,TY,z0],[-TX,TY,z0-70],[-TX,TY,z0-40],[TX,TY,z0+30]];const sq=pj(cam,s);if(sq){PP(c,sq);c.fillStyle='rgba(255,236,200,.13)';c.fill();}}
    c.restore();}}
  box3(c,cam,[-TX,TX,TY+5,TY,TZ0,TZ1],{front:'#1d110a',left:'#28170d',right:'#28170d'});
  // левый: ближе к тебе
  chair8(c,cam,-TX-42,320,{w:28,top:-152,col:'#18181c'});
  {const q=cam.P(-TX-24,-76,312);c.save();clipAbove(c,q[1]);man8(c,cam,-TX-24+12*lk[1],-121,312,c2person,P7L({open:.46*c1blink(t,1.7),dx:.8,look:.22,talk:c2talk(t,tl,2),nod:.45*lk[1],tilt:.04*lk[1],ty:70,wide:.9}));c.restore();}
  // вещи на столе: блокноты, стаканы, телефоны (на месте каждого)
  for(const [x,z,a,col] of [[-50,350,.12,'#1f2a3e'],[52,440,-.2,'#2a2a2e'],[-14,500,.05,'#22324a']])sheet8(c,cam,K7.paper('pad'+z,300,420,'#f1ece0'),x,z,20,28,a);
  for(const [x,z,s] of [[-58,385,1],[60,470,1],[24,505,.9]]){const p=cam.P(x,TY,z);K7.tumbler(c,{x:p[0],yb:p[1],R:3.5*p[3]*s,h:10*p[3]*s,lvl:.55,t,ey:.24,light:1,tint:'#cfe3f2'});}
  // три бумаги едут к тебе: каждый двигает свою (рук не видно — край кадра/стол)
  const D=[{k:'a',t0:2.25,ti:'КРЕДИТНЫЙ ДОГОВОР',tab:['ПОДПИСЬ','#ffd84a'],a:[-56,318,.6],b:[-6,140,.14]},{k:'b',t0:2.42,ti:'ОТЧЁТ ЗА КВАРТАЛ',tab:['СРОЧНО','#ff5a4a'],a:[56,412,-.5],b:[44,170,-.25]},
    {k:'c',t0:2.6,ti:'СЛУЖЕБНАЯ ЗАПИСКА',tab:['СОГЛАСОВАТЬ','#7cc4ff'],a:[4,520,.05],b:[4,170,-.03]}];
  for(let i=D.length-1;i>=0;i--){const d=D[i],e=eo(cl((t-d.t0)/1.05)),x=lp(d.a[0],d.b[0],e),z=lp(d.a[1],d.b[1],e),a=lp(d.a[2],d.b[2],e),mv=e>0&&e<1?Math.sin(Math.PI*e):0;
    sheet8(c,cam,K7.doc(d.k,d.ti,{stamp:d.k==='b'?'СРОЧНО':null,sig:d.k==='a'?'Кредитный инспектор:':'Подпись:'}),x,z,21,29.7,a,TY-.25,mv*.8);
    const ca=Math.cos(a),sa=Math.sin(a),tx0=x+10.3*ca-12*sa,tz0=z+10.3*sa+12*ca;texPlane(c,cam,K7.tab(d.k,d.tab[0],d.tab[1]),[tx0,TY-.3-mv*.8,tz0],[ca*6,0,sa*6],[-sa*1.6,0,-ca*1.6],2,1);}
  // твой телефон: на «хотят» загорается пушами и дрожит
  {const on=t>3.05,n=t<3.05?0:t<3.45?1:t<3.85?2:3,bz=on&&t<4.4?Math.sin(t*95)*.25:0;
    const face=K7.phoneFace('m8'+n,(x,sx,sy,sw,sh)=>{if(!on){x.fillStyle='#030304';x.fillRect(sx,sy,sw,sh);return;}K7.lockBg(x,sx,sy,sw,sh,'#14325a','#060a14');K7.status(x,sx,sy,sw,'#fff','09:14');
      tx(x,'09:14',sx+sw/2,sy+sh*.2,{f:'M',w:200,s:sw*.25,c:'#fff'});const L=[{a:'Шеф',b:'Зайди ко мне. Срочно.',ic:'#2bb34a'},{a:'Миша',b:'Брат, надо поговорить',ic:'#2bb34a'},{a:'Вадим',b:'Ну что, ты в деле?',ic:'#2bb34a'}];
      for(let j=0;j<n;j++)K7.notif(x,sx,sy+sh*.32+j*sw*.21,sw,L[j]);});
    const p=cam.P(-14+bz,TY,98);if(on)K7.screenGlow(c,p[0],p[1]-6,190,'#6aa2ff',.25);K7.phone3(c,cam,{x:-14+bz,z:98,w:6.2,a:-.32,face,sheenK:.35,Y:TY});}
  cup8(c,cam,t,34,112);
  // солнечные лучи из правого окна и пыль в них
  {beam(c,W+60,180,.95,.42,2300,'#ffe7bf',.7);beam(c,W+40,520,1.05,.26,1900,'#ffe7bf',.3);dust(c,t,W+60,180,.95,.42,2200,190,7,.95);glowDot(c,W-40,320,700,'#fff0d0',.28);}
  // --- передний план: край стола, стакан с водой и ручка — сильно размыты
  lay8(c,'mnb',20,g=>{g.translate(-150,170);g.scale(1.05,1.05);// сосед слева совсем близко: затылок и плечо со спины, он смотрит на шефа
    g.fillStyle='#14171d';g.beginPath();g.moveTo(-80,H);g.lineTo(-80,1010);g.bezierCurveTo(20,960,150,955,215,1010);g.bezierCurveTo(260,1060,285,1180,290,H);g.closePath();g.fill();
    g.fillStyle='#1d140f';g.beginPath();g.ellipse(95,880,112,138,.12,0,TAU);g.fill();g.fillStyle='#e9eef5';g.beginPath();g.moveTo(40,990);g.quadraticCurveTo(110,1010,175,985);g.lineTo(170,1004);g.quadraticCurveTo(110,1028,44,1008);g.closePath();g.fill();
    g.strokeStyle='rgba(255,236,206,.55)';g.lineWidth=7;g.beginPath();g.ellipse(95,880,112,138,.12,-1.0,.5);g.stroke();g.beginPath();g.moveTo(208,1006);g.bezierCurveTo(250,1050,276,1170,282,1300);g.stroke();});
  lay8(c,'mfg',16,g=>{const p=cam.P(-22,TY,64),q=p[3];g.fillStyle=LG(g,0,H-260,0,H,[[0,'rgba(30,18,10,0)'],[1,'rgba(14,8,4,.85)']]);g.fillRect(0,H-260,W,260);
    g.save();g.translate(p[0]-40,p[1]+40);g.fillStyle='rgba(205,225,245,.35)';RR(g,-70,-330,150,340,16);g.fill();g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=7;g.stroke();g.fillStyle='rgba(170,205,235,.4)';g.fillRect(-62,-200,134,196);g.fillStyle='rgba(255,255,255,.55)';g.fillRect(-48,-310,14,280);g.restore();
    g.save();g.translate(W-120,H-140);g.rotate(-.5);g.fillStyle='#14141a';RR(g,-260,-12,520,24,12);g.fill();g.fillStyle='#d6b46a';g.fillRect(150,-12,60,24);g.restore();});
  // открыть глаза: веки и фокус
  if(o.wake){const op=c2k(t,[[0,0],[.55,0],[.72,.4],[.84,.08],[.96,.08],[1.4,1],[9,1]]),foc=c2k(t,[[.6,22],[1.1,14],[1.7,2],[2,0]]);
    if(foc>.3){const g=L8('wk');g.drawImage(c.canvas,0,0);c.save();reset(c);c.filter=`blur(${foc.toFixed(1)}px) brightness(${(1+.2*foc/22).toFixed(2)})`;c.drawImage(g.canvas,0,0);c.restore();}
    c7lids(c,op,16);}
}

/* ================= 3. ШЕФ: вечер, большой кабинет, через твоё плечо. Шеф подаётся вперёд, договор едет к тебе ================= */
function nightCity8(c,hy,t,seed){c1city(c,hy,false,seed);
  // авиаогни на крышах мигают, машины ползут по набережной
  const r=rng(seed+3);for(let i=0;i<9;i++){const x=C1TW[i][0],y=hy-C1TW[i][2]-6;if(Math.sin(t*3+i*1.7)>.2)glowDot(c,x,y,22,'#ff2a20',.95);}
  for(let k=0;k<2;k++){const yy=hy+22+k*18;for(let i=0;i<26;i++){const x=((r()*W+t*(k?-60:80))%W+W)%W;glowDot(c,x,yy,7,k?'#ff3a2a':'#fff2c8',.9);}}}
const B8={TY:-76,DX:125,DZ0:105,DZ1:190,WZ:430};
function boss8(c,t,o={}){const u=eio(cl(t/3.4)),hh=hh8(t,.45),{TY,DX,DZ0,DZ1,WZ}=B8;
  const E=[-26+hh[0]*.5,-116+hh[1]*.4,lp(-34,4,u)],T=[lp(6,0,u),-84,330],cam=C3(E,T,1560,hh[2]*.5),hy=cam.P(E[0],E[1],1e6)[1];
  const lean=eio(cl((t-.35)/.8)),tk=[[.5,1.3],[1.6,2.6]];
  // дальний план: панорамное окно, ночная Москва, дождь на стекле, отражение лампы
  lay8(c,'bbg',3,g=>{g.fillStyle='#0d0f15';g.fillRect(0,0,W,H);
    window8(g,cam,[[-330,0,WZ],[330,0,WZ],[330,-300,WZ],[-330,-300,WZ]],(x)=>{x.save();x.translate(-E[0]*.3,0);nightCity8(x,hy+50,t,6);x.restore();
      // капли на стекле
      x.save();x.globalCompositeOperation='screen';for(let i=0;i<110;i++){const px=H1(i*3.1)*W,py=H1(i*7.7)*H,r=2+5*H1(i*1.3);x.fillStyle=`rgba(200,215,255,${.08+.12*H1(i*5.1)})`;x.beginPath();x.ellipse(px,py,r*.8,r,0,0,TAU);x.fill();}
      for(let i=0;i<7;i++){const px=H1(i*9.3+1)*W,py=((H1(i*4.4)*H+t*(120+80*H1(i)))%H);x.strokeStyle='rgba(200,215,255,.18)';x.lineWidth=2.5;x.beginPath();x.moveTo(px,py-120);x.lineTo(px+4,py);x.stroke();}x.restore();});
    for(const x of [-330,-110,110,330])ln3(g,cam,[x,0,WZ],[x,-300,WZ],'#07080b',8);
    // стены кабинета: тёмные панели дерева, книжный шкаф слева
    corridor(g,cam,{z0:E[2]+30,z1:WZ,n:40,xl:-330,xr:330,h:300,floor:z=>s3(m3(h3('#120c08'),h3('#2a1c12'),z/WZ*.6)),ceil:z=>s3(m3(h3('#0a0806'),h3('#1c1510'),z/WZ*.5)),
      wallL:z=>s3(m3(h3('#140d08'),h3('#3a2414'),.3+.4*z/WZ)),wallR:z=>s3(m3(h3('#120c08'),h3('#30200f'),.25+.3*z/WZ))});
    for(let s=0;s<5;s++)for(let b=0;b<7;b++){const y=-40-s*48,z=150+b*36;box3(g,cam,[-330,-326+3*H1(s*9+b),y,y-22-14*H1(s*7+b*3),z,z+20+10*H1(b*5+s)],{right:['#5a2a1a','#2a3a4a','#4a3a1a','#1a2a1a'][((s*7+b)%4)]});}
  });
  // средний план: кресло шефа, шеф (подаётся вперёд и говорит), стол, лампа, договор
  chair8(c,cam,0,DZ1+70,{w:40,top:-176,col:'#1a120c',hi:'rgba(255,190,120,.22)'});
  {const q=cam.P(0,TY,DZ1+40);c.save();clipAbove(c,q[1]);man8(c,cam,0,-124+4*lean,DZ1+44-26*lean,c2person,P7BOSS(t,{open:.38*c1blink(t,1.2),dx:.25,look:.06,talk:c2talk(t,tk,2),nod:.5*lean,ty:74,F:{...FD7.warm,rim:'#ffcf96'}}));c.restore();}
  // стол: тёмный орех, кожаный бювар, лампа-банкир
  texPlane(c,cam,walnut10(),[-DX,TY,DZ1],[2*DX,0,0],[0,0,-(DZ1-DZ0)],6,10);box3(c,cam,[-DX,DX,TY+7,TY,DZ0,DZ1],{front:'#140b06'});
  fq(c,cam,[[-42,TY-.1,DZ1-14],[42,TY-.1,DZ1-14],[42,TY-.1,DZ0+20],[-42,TY-.1,DZ0+20]],'#1d2a22');
  // лампа: латунь, зелёный абажур, тёплое пятно на столе
  const lx=-64,lz=168;{const b=cam.P(lx,TY,lz),top=cam.P(lx,TY-34,lz),q=b[3];pool(c,b[0]+20*q,b[1]+4*q,90*q,26*q,'#ffcf8a',.55);
    c.fillStyle='#8a6a2a';c.fillRect(b[0]-1.2*q,top[1],2.4*q,b[1]-top[1]);c.fillStyle=LG(c,b[0]-8*q,0,b[0]+8*q,0,[[0,'#6a4a1a'],[.4,'#e8c46a'],[1,'#5a3a10']]);c.beginPath();c.ellipse(b[0],b[1],8*q,2.6*q,0,0,TAU);c.fill();
    const sx=top[0],sy=top[1];c.fillStyle=LG(c,sx-16*q,0,sx+16*q,0,[[0,'#0b2a16'],[.35,'#2f8a4a'],[.55,'#5ac47a'],[1,'#0a2414']]);c.beginPath();c.moveTo(sx-17*q,sy+5*q);c.quadraticCurveTo(sx,sy-9*q,sx+17*q,sy+5*q);c.closePath();c.fill();
    glowDot(c,sx,sy+6*q,120*q,'#ffd79a',.6);c.fillStyle='rgba(255,240,200,.9)';c.fillRect(sx-15*q,sy+4.5*q,30*q,1.4*q);}
  // папки, ручка, табличка
  sheet8(c,cam,K7.paper('bk1',300,420,'#e8e1cf'),66,165,24,32,-.15);sheet8(c,cam,K7.paper('bk2',300,420,'#efe9da'),68,163,24,32,-.08,TY-.6);
  {const p=cam.P(26,TY,180),q=p[3];c.fillStyle='#0e0e10';c.save();c.translate(p[0],p[1]);c.beginPath();c.moveTo(-14*q,0);c.lineTo(14*q,0);c.lineTo(12*q,-5*q);c.lineTo(-12*q,-5*q);c.closePath();c.fill();c.fillStyle='#c9a24a';c.fillRect(-11*q,-4*q,22*q,3*q);c.restore();}
  // договор: едет по столу к тебе (его толкает шеф — рук не видно, лист выходит из-под бювара)
  {const e=eo(cl((t-.7)/1.1)),z=lp(165,118,e),x=lp(0,-6,e),a=lp(.04,-.06,e);sheet8(c,cam,contractTex10(0),x,z,21,29.7,a,TY-.3,Math.sin(Math.PI*e)*.8);
    // ручка рядом
    const pz=lp(158,112,e),p0=cam.P(x+16,TY-.8,pz),p1=cam.P(x+15,TY-.8,pz-14),qq=p0[3];c.strokeStyle='#121218';c.lineWidth=1.3*qq;c.lineCap='round';c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(p1[0],p1[1]);c.stroke();c.strokeStyle='#d6b46a';c.lineWidth=1.3*qq;c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(lp(p0[0],p1[0],.18),lp(p0[1],p1[1],.18));c.stroke();}
  // передний план: твоё плечо и затылок (силуэт), спинка кресла — сильно размыты
  lay8(c,'bfg',22,g=>{g.fillStyle='#050403';g.beginPath();g.moveTo(-60,H+40);g.lineTo(-60,1250);g.bezierCurveTo(60,1190,190,1170,260,1230);g.bezierCurveTo(300,1300,330,1420,330,H+40);g.closePath();g.fill();
    g.beginPath();g.ellipse(120,1110,150,180,-.2,0,TAU);g.fill();g.strokeStyle='rgba(255,190,120,.25)';g.lineWidth=10;g.beginPath();g.ellipse(120,1110,150,180,-.2,-1.2,.2);g.stroke();},1);
  // свет лампы на лице шефа — тёплое пятно поверх
  {const p=cam.P(0,-134,DZ1+20);glowDot(c,p[0]-60,p[1]+40,340,'#ffb96a',.18);}
}

/* ================= 8. «до открытия его клуба месяц» — клуб ещё стройка: пролёт через зал ================= */
const C8={XL:-520,XR:520,HC:-560,Z1:1500};
function plastic8(c,cam,b,t,seed){// мебель под плёнкой: тёмная форма, поверх полупрозрачная плёнка с бликами и складками
  const [x0,x1,y0,y1,z0,z1]=b;box3(c,cam,b,{front:'#2a1a20',top:'#3a242c',left:'#20141a',right:'#20141a'});
  const q=pj(cam,[[x0-4,y0,z0-3],[x1+4,y0,z0-3],[x1+2,y1-6,z0-1],[x0-2,y1-6,z0-1]]);if(!q)return;c.save();PP(c,q);c.fillStyle='rgba(220,226,235,.18)';c.fill();c.clip();
  c.globalCompositeOperation='screen';for(let i=0;i<5;i++){const k=H1(seed+i*3.3),xx=lp(q[0][0],q[1][0],k);c.strokeStyle=`rgba(240,245,255,${.18+.25*H1(seed+i)})`;c.lineWidth=2+4*H1(i+seed*2);c.beginPath();c.moveTo(xx,q[3][1]);c.quadraticCurveTo(xx+20*Math.sin(t+i),lp(q[3][1],q[0][1],.5),xx-10,q[0][1]);c.stroke();}c.restore();}
function site8(c,t,o={}){const u=eio(cl(t/3.4)),hh=hh8(t,.6),{XL,XR,HC,Z1}=C8;
  const E=[lp(-60,40,u)+hh[0]*.6,lp(-190,-150,u)+hh[1]*.5,lp(-260,260,u)],T=[lp(-20,40,u),lp(-200,-185,u),1500],cam=C3(E,T,1000,hh[2]*.6+lp(.03,-.02,u)),camz=E[2],FOG=h3('#0f0d0b'),D=2600;
  const weld=.55+.45*Math.max(0,Math.sin(t*37)*Math.sin(t*11.3+1)),L=[[-300,-300,640],[300,-320,980],[0,-300,330]];
  const lamp=z=>lampSum(z,[330,640,980],220);
  // зал: бетон, колонны, потолок с коробами
  c.fillStyle='#0b0a09';c.fillRect(0,0,W,H);
  corridor(c,cam,{z0:camz+30,z1:Z1,n:70,xl:XL,xr:XR,h:-HC,floor:z=>s3(surf(h3('#0e0d0c'),h3('#4a443a'),.03+.42*lamp(z),z,camz,FOG,D)),
    ceil:z=>s3(surf(h3('#070706'),h3('#221f1b'),.06+.2*lamp(z),z,camz,FOG,D)),wallL:z=>s3(surf(h3('#0e0d0c'),h3('#3a362f'),.03+.3*lamp(z),z,camz,FOG,D)),
    wallR:z=>s3(surf(h3('#0e0d0c'),h3('#3a362f'),.03+.3*lamp(z),z,camz,FOG,D)),end:'#0a0907'});
  // пятна на бетоне
  c.save();c.globalAlpha=.3;for(let i=0;i<30;i++){const z=200+1250*H1(i*3.3),y=-60-460*H1(i*7.7),sd=H1(i)>.5?1:-1;glow3(c,cam,[sd*(XR-1),y,z],50+80*H1(i*5),'#000000',.55);}c.restore();
  // короба вентиляции под потолком
  for(const x of [-260,240]){box3(c,cam,[x-40,x+40,HC+70,HC+20,camz+40,Z1],{front:'#2a2824',left:'#3a3630',right:'#1c1a17'});}
  // дальняя стена: неоновая вывеска ещё не горит, провода висят; маркером «до открытия 30 дней»
  {const p=cam.P(0,-330,Z1-1),q=p[3];c.save();c.translate(p[0],p[1]);c.scale(q,q);K7.neonText(c,'Misha',0,0,{font:'700 150px Cav',col:'#ff3fa8',lw:9,on:0});
    K7.neonText(c,'CLUB',0,120,{font:'300 66px Osw',col:'#7fdcff',lw:5,on:0,ls:20});c.strokeStyle='rgba(10,10,10,.85)';c.lineWidth=2.5;for(let i=0;i<5;i++){c.beginPath();c.moveTo(-180+i*90,40);c.quadraticCurveTo(-170+i*90,260,-120+i*70,330);c.stroke();}c.restore();}
  {const p=cam.P(250,-160,Z1-1),q=p[3];c.save();c.translate(p[0],p[1]);c.scale(q,q);c.rotate(-.04);tx(c,'ОТКРЫТИЕ',0,0,{f:'C',w:700,s:46,c:'rgba(235,235,230,.85)'});
    tx(c,'через 30 дней!',0,52,{f:'C',w:700,s:40,c:'rgba(255,90,80,.9)'});c.strokeStyle='rgba(255,90,80,.85)';c.lineWidth=3;c.beginPath();c.ellipse(0,20,150,70,-.05,0,TAU*.96);c.stroke();
    // зачёркнутые дни
    for(let i=0;i<6;i++){const xx=-120+i*22;c.strokeStyle='rgba(235,235,230,.7)';c.lineWidth=2.5;c.beginPath();c.moveTo(xx,90);c.lineTo(xx+4,130);c.stroke();}c.beginPath();c.moveTo(-128,118);c.lineTo(-6,102);c.stroke();c.restore();}
  // колонны
  for(let z=380;z<Z1;z+=380)for(const x of [-330,330])box3(c,cam,[x-26,x+26,0,HC,z-26,z+26],{front:s3(surf(h3('#141210'),h3('#5e584b'),.08+.42*lamp(z),z,camz,FOG,D)),left:s3(surf(h3('#121110'),h3('#5a5448'),.1+.35*lamp(z),z,camz,FOG,D)),right:s3(surf(h3('#121110'),h3('#5a5448'),.1+.35*lamp(z),z,camz,FOG,D))});
  // мебель под плёнкой, барная стойка, зеркальный шар в плёнке на полу, стремянка, бухты кабеля
  plastic8(c,cam,[-300,-120,0,-80,1100,1180],t,1);plastic8(c,cam,[120,300,0,-80,1120,1200],t,2);plastic8(c,cam,[330,500,0,-110,600,900],t,3);
  {const p=cam.P(-90,-30,860),q=p[3];c.fillStyle=RG(c,p[0]-8*q,p[1]-10*q,0,32*q,[[0,'#d8dde6'],[.5,'#6a7080'],[1,'#22252c']]);c.beginPath();c.arc(p[0],p[1],30*q,0,TAU);c.fill();
    c.fillStyle='rgba(230,236,245,.25)';c.beginPath();c.arc(p[0],p[1],34*q,0,TAU);c.fill();for(let i=0;i<14;i++){const a=H1(i)*TAU,r=H1(i*3)*24*q;c.fillStyle='rgba(255,255,255,.7)';c.fillRect(p[0]+Math.cos(a)*r,p[1]+Math.sin(a)*r,2*q,2*q);}}
  {const st=[[-200,0,760],[-150,0,760],[-175,-230,700]];ln3(c,cam,st[0],st[2],'#8a8a86',5);ln3(c,cam,st[1],st[2],'#8a8a86',5);ln3(c,cam,[-200,0,640],st[2],'#6a6a66',4);}
  // кабели по полу
  c.strokeStyle='rgba(8,8,8,.9)';c.lineWidth=3;for(let i=0;i<3;i++){const a=cam.P(-400+i*120,0,camz+60),b=cam.P(-80+i*90,0,900),m=cam.P(-300+i*150,0,500);if(a[2]>3){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(m[0],m[1],b[0],b[1]);c.stroke();}}
  // лужи на бетоне — отражают переноски
  for(const l of L)refl3(c,cam,[l[0],l[1],l[2]+10],70,'#ffe0a8',.4,4);
  // леса слева: трубы и доски; на верху сварщик — сноп искр падает
  const SX0=-470,SX1=-250,SZ0=420,SZ1=620,lev=[-140,-280];
  for(const x of [SX0,SX1])for(const z of [SZ0,SZ1])ln3(c,cam,[x,0,z],[x,-380,z],'#9a968c',4);
  for(const y of lev){box3(c,cam,[SX0,SX1,y,y-6,SZ0,SZ1],{top:'#6a5236',front:'#3a2c1c'});ln3(c,cam,[SX0,y-60,SZ0],[SX1,y-60,SZ0],'#9a968c',3);ln3(c,cam,[SX0,y,SZ0],[SX1,y-60,SZ0],'#7a766c',2.5);}
  {const p=cam.P(-360,-286,SZ0+60);pers3(c,p[0],p[1],170*p[3],{col:'#0a0908',rim:'#9ad0ff',ra:.6*weld,sd:1});
    const wp=cam.P(-320,-380,SZ0+50);glowDot(c,wp[0],wp[1],70*wp[3]*weld,'#cfe6ff',.9*weld);glowDot(c,wp[0],wp[1],360*wp[3],'#7fb8ff',.25*weld);
    // искры: летят и падают по дуге
    c.save();c.globalCompositeOperation='screen';for(let i=0;i<70;i++){const life=.9,age=((t/life+H1(i*1.7))%1),vx=(H1(i*3.1)-.5)*120,vy=-40-60*H1(i*5.3);
      const x=-320+vx*age,y=-380+vy*age+380*age*age,z=SZ0+50+(H1(i*7.7)-.5)*30,q=cam.P(x,y,z),q2=cam.P(x-vx*.03,y-(vy+760*age)*.03,z);
      if(q[2]<=3||y>0)continue;c.strokeStyle=`rgba(255,${200+50*H1(i)|0},140,${(1-age)*.95})`;c.lineWidth=Math.max(1,1.6*q[3]);c.beginPath();c.moveTo(q2[0],q2[1]);c.lineTo(q[0],q[1]);c.stroke();}c.restore();
    // отсвет сварки на стене и полу
    glow3(c,cam,[-470,-250,SZ0+50],420,'#8ac0ff',.15*weld);}
  // переноски на штативах: лампа, конус света сквозь пыль
  for(const [x,y,z] of L){const p=cam.P(x,y,z),f=cam.P(x,0,z),q=p[3];if(p[2]<=3)continue;ln3(c,cam,[x,0,z],[x,y,z],'#2a2824',3);ln3(c,cam,[x-30,0,z+20],[x,y+120,z],'#2a2824',2);ln3(c,cam,[x+30,0,z+20],[x,y+120,z],'#2a2824',2);
    c.fillStyle='#e9a640';c.fillRect(p[0]-12*q,p[1]-9*q,24*q,18*q);glowDot(c,p[0],p[1],50*q,'#fff4d8',1);glowDot(c,p[0],p[1],300*q,'#ffcf86',.16);
    const ang=x<0?-.9:x>0?.9:0;beam(c,p[0],p[1],ang,.7,Math.min(2400,Math.max(300,Math.round(1430*q/300)*300)),'#ffe2a8',.17);dust(c,t,p[0],p[1],ang,.7,900*q*1.3,110,x+7,.9);}
  // лампочки на проводе под потолком — качаются
  for(let i=0;i<9;i++){const z=300+i*130,x=lp(-200,220,H1(i*3.7)),sw=Math.sin(t*1.6+i)*6,y=HC+120+30*H1(i);ln3(c,cam,[x,HC,z],[x+sw,y,z],'#0e0d0c',1.2);glow3(c,cam,[x+sw,y,z],24,'#fff0c8',.95);glow3(c,cam,[x+sw,y,z],110,'#ffcf86',.1);}
  haze3(c,cam,900,-260,.045,'#e8d2a8',10,3,t);
  // Миша вдалеке: стоит спиной у вывески, смотрит на неё (силуэт в контровом свете)
  {const p=cam.P(30,0,Z1-260);pers3(c,p[0],p[1],178*p[3],{col:'#080706',rim:'#ffcf86',ra:.55,sd:-1});}
  // плёнка-занавес от потолка до пола: полосы качаются, камера проходит сквозь неё
  lay8(c,'scur',lp(2,10,cl((t-1.2)/1.2)),g=>{const zc=140;for(let i=0;i<14;i++){const x0=-460+i*66,sw=Math.sin(t*1.3+i*.9)*8,part=Math.abs(x0-E[0]+30)<70?1:0;
    const off=part?(x0<E[0]?-1:1)*60*cl((t-1.4)/.9):0,q=pj(cam,[[x0+off,HC+20,zc],[x0+62+off,HC+20,zc],[x0+62+off+sw,0,zc+sw],[x0+off+sw,0,zc+sw]]);if(!q)continue;
    PP(g,q);g.fillStyle='rgba(200,205,214,.10)';g.fill();g.strokeStyle='rgba(240,236,226,.28)';g.lineWidth=2;g.stroke();
    g.save();PP(g,q);g.clip();g.globalCompositeOperation='screen';g.fillStyle=LG(g,q[0][0],0,q[1][0],0,[[0,'rgba(255,240,210,0)'],[.4,'rgba(255,240,210,.16)'],[.55,'rgba(255,240,210,0)']]);g.fillRect(0,0,W,H);g.restore();}});
  // передний план: трубы лесов проносятся мимо камеры — сильно размыты
  lay8(c,'sfg',14,g=>{for(const [x,z] of [[-140,-40],[150,120],[-170,260]]){const a=cam.P(x,30,z),b=cam.P(x,-500,z);if(a[2]<=20)continue;g.strokeStyle='#1d1b18';g.lineWidth=Math.min(260,7*a[3]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
    g.strokeStyle='rgba(255,210,150,.25)';g.lineWidth=Math.min(60,1.6*a[3]);g.beginPath();g.moveTo(a[0]+(x<0?1:-1)*2.4*a[3],a[1]);g.lineTo(b[0]+(x<0?1:-1)*2.4*b[3],b[1]);g.stroke();}});
}

/* ================= сборка ================= */
const S8FIN={meet:{warm:'#ffe4c4',cool:'#4f6f94',ga:.15,vig:.5,bloom:.18},boss:{warm:'#ff9a52',cool:'#24304e',ga:.17,vig:.62,bloom:.24},site:{warm:'#ffb062',cool:'#16243a',ga:.18,vig:.78,bloom:.2}};
function s8scene(c,name,t){if(name==='meet')meet8(c,t,{wake:1});else if(name==='boss')boss8(c,t);else site8(c,t);}
CLIP.draw=(c,t)=>{const st=Q.get('style')||'all';let name=st,lt=t;
  if(st==='all'){let a=0;name='site';for(const n of S8ORD){const d=S8L[n][0];if(t<a+d){name=n;break;}a+=d;}a=0;for(const n of S8ORD){if(n===name)break;a+=S8L[n][0];}lt=t-a;}
  const [dur,g0,loc]=S8L[name];c.fillStyle='#000';c.fillRect(0,0,W,H);s8scene(c,name,lt);
  punch(c,name==='site'?1.16:1.06,1.04);fin10(c,lt,{...S8FIN[name],gr:.032});
  // монтаж: короткий наезд-рывок на склейке
  if(st==='all'&&lt<.14&&name!=='meet'){const g=L8('cut');g.drawImage(c.canvas,0,0);const z=1+.07*Math.pow(1-lt/.14,2);c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(g.canvas,0,0);c.restore();}
  const gt=g0+Math.min(lt,dur-.01)*(name==='meet'?1:Math.min(1,(name==='boss'?1.1:1.94)/dur));
  c1hud(c,gt,loc);c1subs(c,gt);};
CLIP.init=async()=>{};
