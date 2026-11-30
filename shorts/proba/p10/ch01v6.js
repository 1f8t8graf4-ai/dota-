"use strict";
/* «Духless», глава 01 v6 (30.11; Андрей: «картинка простая, но сказанное всегда в кадре — это важно», «руки можешь лучше»,
   «лица — те, что сейчас, но ближе к актёрам», «1 цвет мы не делаем»; подача «Династии» — dyn-разбор-30.11.md).
   - Кадр на каждую фразу (16 кадров на 26 с, ~1,6 с): глаз открывается → переговорная (все тянут к тебе бумаги) → шеф двигает договор →
     календарь «пенсия» → нырок в белый макет «Рая миллионеров» (машинки, птицы) → подпись от первого лица, на «не глядя» веки закрываются →
     Миша двигает телефон → на телефоне «до открытия 30 дней» → пустой сейф → «−600 000 $» → Вадим со стаканом → чокаются →
     два перевода по 300 000 $ → «все»: шеф, Миша, Вадим → чёрная карта, «ОПЛАЧЕНО» → списания в 03:47.
   - Свой цвет у каждой сцены, соседние спорят (день — лампа — солнце макета — вип фиолетовый — розовый неон — красный сейф — янтарь — синий экран).
   - Люди — face6.js (nightB, ближе к актёрам), руки — hand6.js (хваты «сэндвичем»), предметы — prop6.js.
   - Текст и время слов — как в ch01.js (2,8 слова/с, под голос подгоним потом). t = 0 — удар «Кашалота» после карусели.
   N=777 node render.mjs ch01v6 vip out.mp4 */
const C6={},S6={ol:'#0c0f17',lw:2.3,flat:true};
const C6SH=[[0,2.1,'eye','09:14 · МОСКВА-СИТИ'],[2.1,4.8,'meet','09:14 · МОСКВА-СИТИ'],[4.8,5.9,'boss','19:05 · КАБИНЕТ ШЕФА'],[5.9,7.3,'pension','19:05 · КАБИНЕТ ШЕФА'],
  [7.3,8.6,'paradise','19:06 · КАБИНЕТ ШЕФА'],[8.6,10.4,'sign','19:06 · КАБИНЕТ ШЕФА'],[10.4,12.06,'misha','23:40 · КЛУБ МИШИ, ВИП'],[12.06,14,'opening','23:41 · КЛУБ МИШИ, ВИП'],
  [14,15.49,'safe','23:52 · КЛУБ МИШИ'],[15.49,16.8,'hole','23:52 · КЛУБ МИШИ'],[16.8,18.13,'vadim','23:58 · КЛУБ МИШИ, ВИП'],[18.13,19.4,'clink','23:58 · КЛУБ МИШИ, ВИП'],
  [19.4,21.6,'transfer','00:04 · КЛУБ МИШИ, ВИП'],[21.6,22.94,'all','00:30 · МОСКВА'],[22.94,24.48,'card','01:20 · БАР VELVET'],[24.48,25.9,'pay','03:47 · ТВЕРСКАЯ']];
const C6TR={2.1:'whip',4.8:'whip',5.9:'cut',7.3:'cut',8.6:'flash',12.06:'cut',14:'whipv',15.49:'flash',16.8:'whip',18.13:'cut',19.4:'whipv',21.6:'flash',22.94:'whip',24.48:'flash'};
// цвет: тёплое / холодное по сценам (fin10 из v10.js)
const C6FIN={eye:{warm:'#ffdcb4',cool:'#4f6c8c',ga:.12,vig:.55,bloom:.16},meet:{warm:'#ffcf9a',cool:'#5c7896',ga:.14,vig:.42,bloom:.16},boss:{warm:'#ff9a5a',cool:'#2a2a4a',ga:.16,vig:.6,bloom:.2},
  pension:{warm:'#ffb070',cool:'#3a2a3a',ga:.15,vig:.58,bloom:.18},paradise:{warm:'#fff0c4',cool:'#5d93c4',ga:.1,vig:.3,bloom:.14},sign:{warm:'#ffc58a',cool:'#3a4a6a',ga:.16,vig:.55,bloom:.18},
  misha:{warm:'#ff7fd0',cool:'#3a3a8a',ga:.16,vig:.55,bloom:.22},opening:{warm:'#ff4fae',cool:'#2a1a5a',ga:.18,vig:.55,bloom:.26},safe:{warm:'#ff4a3a',cool:'#20304a',ga:.16,vig:.65,bloom:.2},
  hole:{warm:'#ff3a2a',cool:'#1a1420',ga:.18,vig:.62,bloom:.24},vadim:{warm:'#ffb35a',cool:'#2a4a8a',ga:.16,vig:.55,bloom:.2},clink:{warm:'#ffb050',cool:'#3a2440',ga:.18,vig:.5,bloom:.28},
  transfer:{warm:'#9fd0ff',cool:'#14305a',ga:.14,vig:.55,bloom:.2},all:{warm:'#ffb070',cool:'#30306a',ga:.12,vig:.45,bloom:.16},card:{warm:'#ff5ab4',cool:'#2a1040',ga:.17,vig:.55,bloom:.24},
  pay:{warm:'#7fb6ff',cool:'#0e1a34',ga:.15,vig:.6,bloom:.2}};
const C6HH={eye:.35,meet:.75,boss:.7,pension:.5,paradise:.3,sign:.5,misha:1,opening:.55,safe:.8,hole:.6,vadim:1,clink:.6,transfer:.5,all:.3,card:.7,pay:.6};
const C6Z={eye:.07,meet:.06,boss:.07,pension:.08,paradise:0,sign:.05,misha:.06,opening:.12,safe:.07,hole:.05,vadim:.06,clink:.06,transfer:.06,all:.03,card:.07,pay:.08};
const C6SHK=[[7.3,10],[15.49,22],[18.62,14],[23.62,10],[24.48,8]];
// кожа по свету сцены (лица): sk — свет, ss — тень, sd — глубокая тень, rim — контровой
const FC6={day:{sk:'#d8ad99',ss:'#8e6c6a',sd:'#5e4749',rim:'#eef4ff'},dayW:{sk:'#ddb39d',ss:'#93716d',sd:'#61494b',rim:'#eef4ff'},olive:{sk:'#cba58a',ss:'#856451',sd:'#56403a',rim:'#eef4ff'},
  warm:{sk:'#dca68c',ss:'#8c5c50',sd:'#5c3a34',rim:'#ffd2a6'},vip:{sk:'#c9a6a0',ss:'#7d6170',sd:'#4e3f4e',rim:'#e9ddff'},vipB:{sk:'#c2a39e',ss:'#6e5f74',sd:'#463e52',rim:'#d6e6ff'}};
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','700 40px Cav'];

/* ---------- общее ---------- */
const c6e=(t,a,d)=>c1io(c1cl((t-a)/d));
const persAt=(c,p,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);F6.person(c,{...S6,s:p[3]},P);c.restore();};
const toPx=(p,q)=>[p[0]+q[0]*p[3],p[1]+q[1]*p[3]];
// рука человека напротив: плечо/локоть в его единицах, кисть — в пикселях (на предмете)
function armTo(c,p,k,ty,W,o){const E=toPx(p,[k*18.5,ty-1]),M=toPx(p,[k*15,ty+5]),w=[lp(M[0],W[0],.35),lp(M[1],W[1],.35)];
  return H6.arm(c,{pts:[E,w,W],ws:[10.6*p[3],9.6*p[3],8*p[3]],hs:(o.hs||16)*p[3],hand:o.hand||H6.top({spread:.18,curl:[.08,.08,.12,.18]}),side:k<0?1:-1,pal:o.pal,light:o.light,
    cloth:o.cloth,cuff:o.cuff,cast:o.cast===false?null:{dx:.05,dy:.08,a:.32},wrist:o.wrist||0,lw:2.1,obj:o.obj,clip:o.clip});}
// время говорения → рот
const c6talk=(t,segs,seed)=>c2talk(t,segs,seed);
// стрелка-лист в перспективе с текстом договора
function c6contract(c,cam,cx,cz,y,a,o={}){const w=21,h=29.7,ca=Math.cos(a),sa=Math.sin(a),pt=(u,v)=>cam.P(cx+u*ca-v*sa,y,cz+u*sa+v*ca);
  const q=[pt(-w/2,-h/2),pt(w/2,-h/2),pt(w/2,h/2),pt(-w/2,h/2)];c.save();c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=10;c.shadowOffsetY=6;PP(c,q);c.fillStyle=o.col||'#f1ede4';c.fill();c.restore();
  PP(c,q);c.strokeStyle='#1a1d24';c.lineWidth=1.4;c.stroke();
  const L=(u0,u1,v,col,lw)=>{const A=pt(u0,v),B=pt(u1,v);c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.strokeStyle=col;c.lineWidth=lw*A[3]/4;c.stroke();};
  L(-7,4,-12,'#2a2f3a',3.2);for(let i=0;i<9;i++)L(-8,lp(6,8,(i*37%10)/10),-8.6+i*1.9,'#8f949c',1.6);L(-8,-1,10.6,'#2a2f3a',1.8);L(1,8,10.6,'#2a2f3a',1.8);
  return pt;}

/* ===================== 1. ГЛАЗ: «Ты открываешь глаза» — глаз Макса во весь кадр ===================== */
C6.eye=(c,t,u)=>{const op=c2k(t,[[0,0],[1.1,0],[1.27,.42],[1.38,.1],[1.5,.1],[1.9,1],[2.2,1]]),pc=c2k(t,[[1.85,0],[2.1,1]]);
  const ink='#2a1c1c',sk='#d8ab96',sh='#a87b6b',sd='#7e5a52',cx=540,cy=990;
  c.fillStyle=sk;c.fillRect(-200,-200,W+400,H+400);
  // тени по форме: висок справа, глазница под бровью, переносица слева
  c.fillStyle=sh;c.beginPath();c.moveTo(1300,-200);c.lineTo(860,-200);c.bezierCurveTo(960,400,1010,800,930,1150);c.bezierCurveTo(880,1400,960,1700,1100,2200);c.lineTo(1300,2200);c.fill();
  c.fillStyle=rgba(sd,.55);c.beginPath();c.moveTo(1300,-200);c.lineTo(1010,-200);c.bezierCurveTo(1080,500,1080,900,1040,1200);c.lineTo(1300,2200);c.fill();
  c.fillStyle=rgba(sh,.75);c.beginPath();c.moveTo(150,760);c.bezierCurveTo(330,700,700,690,960,760);c.bezierCurveTo(900,830,760,860,540,860);c.bezierCurveTo(360,860,230,840,150,760);c.fill();
  c.fillStyle=rgba(sh,.6);c.beginPath();c.moveTo(-200,700);c.bezierCurveTo(60,760,120,980,90,1300);c.lineTo(-200,1500);c.fill();
  // мешок под глазом
  c.fillStyle=rgba(sd,.32);c.beginPath();c.moveTo(220,1075);c.bezierCurveTo(380,1195,700,1190,880,1050);c.bezierCurveTo(700,1120,400,1130,220,1075);c.fill();
  // бровь — тяжёлая, прямая, внутренний край ниже
  const brow=[[120,712],[180,668],[520,624],[930,606],[960,640],[540,676],[200,728]];c.fillStyle='#2a201d';c.beginPath();c.moveTo(120,742);c.bezierCurveTo(250,620,620,570,955,578);c.lineTo(975,650);c.bezierCurveTo(640,662,330,700,150,782);c.closePath();c.fill();
  c.strokeStyle='#433430';c.lineWidth=3;c.lineCap='round';const r=rng(9);for(let i=0;i<60;i++){const x=160+r()*780,y=lp(718,615,(x-140)/820)+r()*26;c.beginPath();c.moveTo(x,y+10);c.lineTo(x+16,y-6);c.stroke();}
  // складка верхнего века
  c.strokeStyle=rgba(sd,.9);c.lineWidth=5;c.beginPath();c.moveTo(240,905);c.bezierCurveTo(380,820,700,808,850,880);c.stroke();
  // глаз: верхнее веко по открытости
  const uy=k=>lp(1035,k,op),E=()=>{c.beginPath();c.moveTo(210,995);c.bezierCurveTo(360,uy(842),700,uy(830),875,968);c.bezierCurveTo(700,1080,380,1088,210,995);c.closePath();};
  if(op>.02){c.save();E();c.clip();c.fillStyle='#e3d9d2';c.fillRect(0,0,W,H);c.fillStyle=rgg(c);
    const ix=cx+18,iy=cy-8,ir=128,pr=48*(1-.22*pc);c.fillStyle=rg(c,ix,iy,0,ix,iy,ir,[[0,'#6b4e34'],[.6,'#4b3526'],[1,'#2a1d17']]);c.beginPath();c.arc(ix,iy,ir,0,TAU);c.fill();
    c.strokeStyle='rgba(170,130,80,.45)';c.lineWidth=3;for(let i=0;i<24;i++){const a=i/24*TAU;c.beginPath();c.moveTo(ix+Math.cos(a)*pr*1.25,iy+Math.sin(a)*pr*1.25);c.lineTo(ix+Math.cos(a)*ir*.85,iy+Math.sin(a)*ir*.85);c.stroke();}
    c.fillStyle='#0b0808';c.beginPath();c.arc(ix,iy,pr,0,TAU);c.fill();c.lineWidth=6;c.strokeStyle='#1c1210';c.beginPath();c.arc(ix,iy,ir,0,TAU);c.stroke();
    // в зрачке отражается окно переговорной
    c.save();c.translate(ix-40,iy-46);c.rotate(-.12);c.fillStyle='rgba(255,252,240,.9)';rr(c,-26,-36,52,72,8);c.fill();c.fillStyle='rgba(60,70,90,.8)';c.fillRect(-2,-36,4,72);c.fillRect(-26,-4,52,4);c.restore();
    c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(ix+58,iy+46,9,0,TAU);c.fill();
    // тень века на глазу
    c.fillStyle='rgba(60,30,30,.35)';c.beginPath();c.moveTo(150,995);c.bezierCurveTo(360,uy(842)+36,700,uy(830)+36,900,968);c.lineTo(900,700);c.lineTo(150,700);c.fill();
    c.restore();}
  // линии век
  c.strokeStyle=ink;c.lineCap='round';c.lineWidth=9;c.beginPath();c.moveTo(205,998);c.bezierCurveTo(360,uy(842),700,uy(830),880,965);c.stroke();
  c.lineWidth=3.5;c.strokeStyle=rgba(sd,.95);c.beginPath();c.moveTo(250,1035);c.bezierCurveTo(400,1090,680,1085,850,1010);c.stroke();
  c.strokeStyle='rgba(240,205,195,.7)';c.lineWidth=3;c.beginPath();c.moveTo(270,1030);c.bezierCurveTo(410,1078,670,1074,830,1006);c.stroke();
  // свет из окна, когда глаз открыт
  if(op>.05){c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,0,W,0,[[0,`rgba(255,246,228,${.22*op})`],[.6,'rgba(255,246,228,0)']]);c.fillRect(0,0,W,H);c.restore();}};
function rgg(c){return '#e3d9d2';}

/* ===================== 2. ПЕРЕГОВОРНАЯ: «а все вокруг уже чего-то от тебя хотят» ===================== */
C6.meet=(c,t,u)=>{const S=S6,k=c1io(u),TY=-74,ZW=330,EDGE=122;
  const E=[lp(-6,5,k),-118+.5*Math.sin(t*.8),lp(-6,6,k)],cam=C3(E,[lp(-4,3,k),lp(-96,-95,k),200],1300,0),zn=Math.max(22,E[2]+30);
  const far=cam.P(0,-118,100000),hy=far[1],hx=far[0]-540,wall=pj(cam,[[-360,-300,ZW],[360,-300,ZW],[360,-12,ZW],[-360,-12,ZW]]);
  c.fillStyle='#55606c';c.fillRect(-W,-H,3*W,3*H);
  c.save();PP(c,wall);c.clip();c.translate(540+hx,0);c.scale(1.1,1);c.translate(-540,0);c1city(c,hy,true,5);c.restore();
  C2H.meetBg(c,t,cam,wall);
  {const g=cam.P(lp(-150,40,u),-160,ZW);c.save();PP(c,wall);c.clip();c.globalCompositeOperation='screen';c.translate(g[0],g[1]);c.rotate(.32);c.fillStyle=LG(c,-130,0,130,0,[[0,'rgba(255,240,222,0)'],[.5,'rgba(255,240,222,.17)'],[1,'rgba(255,240,222,0)']]);c.fillRect(-130,-1600,260,3200);c.restore();}
  for(let x=-345;x<=345;x+=75){const q=pj(cam,[[x-3,-300,ZW],[x+3,-300,ZW],[x+3,-12,ZW],[x-3,-12,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();}
  [[-300,-292],[-58,-50],[-20,-12]].forEach(([y0,y1])=>{const q=pj(cam,[[-360,y0,ZW],[360,y0,ZW],[360,y1,ZW],[-360,y1,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();});
  {const q=pj(cam,[[-360,-300,zn+10],[360,-300,zn+10],[360,-300,ZW],[-360,-300,ZW]]);if(q){PP(c,q);c.fillStyle='#6c7682';c.fill();}
    [90,170,250].forEach(z=>{const a=cam.P(-110,-299,z),b=cam.P(110,-299,z);c.strokeStyle='#dfe6ec';c.lineWidth=Math.max(3,5*a[3]/4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();});}
  const tyOf=p=>{const f=cam.P(0,TY,EDGE);return(f[1]-p[1])/p[3];};
  const ks=c6e(t,2.35,2.0),lean=c2k(t,[[2.2,0],[3,1],[4.6,1]]);
  const PC=[0,-113+1.1*lean,152-7*lean],PL=[-47+.4*Math.sin(t*.9),-110.5,136],PR=[49,-111+.3*Math.sin(t*1.1+1),140];
  c1chair(c,cam,0,152,'#1d2026');c1chair(c,cam,49,140);c1chair(c,cam,-47,136);
  const C=cam.P(...PC),L=cam.P(...PL),R=cam.P(...PR);
  const tC=[[2.25,3.05],[3.3,3.95]],tR=[[2.9,3.6],[3.95,4.6]],tL=[[2.5,3.2],[3.6,4.3]];
  const QC={ch:'shef',F:FC6.day,ty:tyOf(C),jk:{c:'#23272f',s:'#15181d',d:'#0c0e12'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#5a1a24',wide:1.1,open:c1blink(t,.4),talk:c6talk(t,tC,1),dx:c2k(t,[[2.1,.25],[2.5,0]]),nod:.6*c2bump(t,[2.9,3.9])};
  const QL={ch:'assist',F:FC6.dayW,ty:tyOf(L),jk:{c:'#2a2d36',s:'#181a20',d:'#0f1014'},blouse:'#efe9e2',blouseS:'#b9b0a6',wide:.86,open:c1blink(t,1.7),talk:c6talk(t,tL,2),dx:c2k(t,[[2.1,1.2],[2.6,.35]]),look:.2};
  const QR={ch:'garrido',F:FC6.olive,ty:tyOf(R),jk:{c:'#3c4047',s:'#24272d',d:'#16181c'},shirt:'#e9ecf0',shirtS:'#9aa2ad',tie:'#1e2433',open:c1blink(t,2.6),talk:c6talk(t,tR,3),dx:c2k(t,[[2.1,-1.3],[2.7,-.35]]),look:-.2};
  persAt(c,C,QC);persAt(c,R,QR);persAt(c,L,QL);
  const top=pj(cam,[[-150,TY,zn],[150,TY,zn],[150,TY,EDGE+2],[-150,TY,EDGE+2]]);PP(c,top);c.fillStyle='#35261d';c.fill();
  c.save();PP(c,top);c.clip();c.fillStyle=LG(c,0,top[2][1],0,H,[[0,'rgba(120,140,160,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);
    [-130,-55,20,95].forEach(x=>{const q=pj(cam,[[x,TY,EDGE+2],[x+40,TY,EDGE+2],[x+52,TY,zn+8],[x+12,TY,zn+8]]);if(q){PP(c,q);c.fillStyle='rgba(190,205,220,.09)';c.fill();}});c.restore();
  {const e=pj(cam,[[-150,TY,EDGE+2],[150,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  // каждый толкает к тебе свой лист; лист доезжает до края стола
  const SH=[{cx:-31+12*ks,cz:113-62*ks,a:.3-.22*ks,who:L,P:QL,k:1,c0:[-31,113,.3]},{cx:31-12*ks,cz:115-64*ks,a:-.28+.2*ks,who:R,P:QR,k:-1,c0:[31,115,-.28]},{cx:0,cz:120-72*ks,a:.04,who:C,P:QC,k:-1,c0:[0,120,.04]}];
  SH.forEach(s=>c6contract(c,cam,s.cx,s.cz,TY-.2,s.a));
  const pal=H6.PAL.day,ld=[-.62,-.78],kh=Math.min(ks,.36),back=c6e(t,3.9,.6);
  SH.forEach(s=>{const p=s.who,ty=s.P.ty,cx=lp(s.c0[0],s.cx,kh/Math.max(ks,1e-3)),cz=s.c0[1]+(s.cz-s.c0[1])*kh/Math.max(ks,1e-3),a=s.c0[2]+(s.a-s.c0[2])*kh/Math.max(ks,1e-3),
      ca=Math.cos(a),sa=Math.sin(a),gp=cam.P(cx+11*sa,TY-.6,cz-11*ca),rest=toPx(p,[s.k*8,ty+10]),
      grab=[lp(gp[0],rest[0],back),lp(gp[1],rest[1],back)],cl={c:s.P.jk.c,sh:s.P.jk.s,rim:'#dbe6f4'},cf={c:s.P.blouse?'#efe9e2':s.P.shirt,sh:s.P.blouse?'#b9b0a6':s.P.shirtS};
    armTo(c,p,s.k,ty,grab,{pal,light:ld,cloth:cl,cuff:cf,hs:15.5});
    const o2=toPx(p,[-s.k*8.5,ty+10.5]);armTo(c,p,-s.k,ty,o2,{pal,light:ld,cloth:cl,cuff:cf,hs:15.5,hand:H6.top({spread:.1,curl:[.3,.36,.42,.5],th:.3,thc:.2})});});
  C2H.meetFg(c,t,cam);};

/* ===================== 3. ШЕФ: «Шеф хочет твою подпись» — двигает к тебе договор ===================== */
C6.boss=(c,t,u)=>{const S=S6,k=c1io(u),TY=-76,ZW=330,EDGE=150;
  const E=[lp(-8,6,k),-117.5+.4*Math.sin(t*.7),lp(-4,14,k)],cam=C3(E,[lp(-3,2,k),lp(-104,-102,k),200],1480,0),zn=Math.max(30,E[2]+24);
  c.fillStyle='#2a1a11';c.fillRect(-W,-H,3*W,3*H);
  for(let x=-330;x<330;x+=44){const q=pj(cam,[[x,-320,ZW],[x+44,-320,ZW],[x+44,0,ZW],[x,0,ZW]]);PP(c,q);c.fillStyle=(Math.round(x/44)%2)?'#331f13':'#2d1b10';c.fill();c.strokeStyle='#170d07';c.lineWidth=2;c.stroke();}
  const wq=pj(cam,[[-92,-262,ZW-2],[92,-262,ZW-2],[92,-104,ZW-2],[-92,-104,ZW-2]]),far=cam.P(0,-150,100000),hy=far[1],hx=far[0]-540;
  c.save();PP(c,wq);c.clip();c.translate(540+hx,0);c.scale(1.15,1);c.translate(-540,0);c1city(c,hy+40,false,11);c.restore();C2H.bossBg(c,t,cam,wq);
  PP(c,wq);c.strokeStyle='#120a06';c.lineWidth=12;c.stroke();{const m=pj(cam,[[0,-262,ZW-2],[0,-104,ZW-2]]);c.beginPath();c.moveTo(m[0][0],m[0][1]);c.lineTo(m[1][0],m[1][1]);c.lineWidth=8;c.stroke();}
  {const q=pj(cam,[[-27,-160,182],[27,-160,182],[29,-84,182],[-29,-84,182]]);c.beginPath();c.moveTo(q[0][0],q[0][1]+40);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+40,q[0][1]);c.lineTo(q[1][0]-40,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+40);c.lineTo(q[2][0],q[2][1]);c.lineTo(q[3][0],q[3][1]);c.closePath();
    c.fillStyle='#24170f';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  const push=c6e(t,4.95,.75),lean=c2k(t,[[4.8,0],[5.5,1]]);
  const B=cam.P(0,-117+1.2*lean,168-8*lean),tyB=(()=>{const f=cam.P(0,TY,EDGE);return(f[1]-B[1])/B[3];})();
  const PB={ch:'shef',F:FC6.warm,ty:tyB,jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#5a1a22',wide:1.12,open:c1blink(t,1.1),talk:c6talk(t,[[4.85,5.8]],4),nod:.5*lean,dx:c2k(t,[[4.8,.2],[5.2,0]])};
  persAt(c,B,PB);
  const top=pj(cam,[[-140,TY,zn],[140,TY,zn],[140,TY,EDGE+2],[-140,TY,EDGE+2]]);PP(c,top);c.fillStyle='#3d2619';c.fill();
  c.save();PP(c,top);c.clip();for(let i=0;i<9;i++){if(30+i*14<zn)continue;const q=pj(cam,[[-140,TY,30+i*14],[140,TY,30+i*14],[140,TY,37+i*14],[-140,TY,37+i*14]]);if(!q)continue;PP(c,q);c.fillStyle=i%2?'rgba(0,0,0,.08)':'rgba(255,200,150,.03)';c.fill();}c.restore();
  {const e=pj(cam,[[-140,TY,EDGE+2],[140,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  // лампа
  {const b=cam.P(-44,TY,124),kk=b[3],sh=cam.P(-44,TY-30,124);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sh[0],b[1],0,560,[[0,'rgba(255,190,120,.32)'],[.5,'rgba(255,170,100,.08)'],[1,'rgba(255,170,100,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.fillStyle='#b08a3a';c.fillRect(b[0]-2*kk,sh[1],4*kk,b[1]-sh[1]);c.fillStyle='#6b5222';c.beginPath();c.ellipse(b[0],b[1],10*kk,3*kk,0,0,TAU);c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2;c.stroke();
    c.beginPath();c.moveTo(sh[0]-22*kk,sh[1]+6*kk);c.quadraticCurveTo(sh[0],sh[1]-10*kk,sh[0]+22*kk,sh[1]+6*kk);c.closePath();c.fillStyle='#1d5a3a';c.fill();c.stroke();c.fillStyle='rgba(255,236,190,.9)';c.beginPath();c.ellipse(sh[0],sh[1]+6*kk,20*kk,2.4*kk,0,0,TAU);c.fill();}
  // белый макет посёлка справа на столе (в следующем кадре в него ныряем)
  {const q=pj(cam,[[18,TY-1,96],[50,TY-1,96],[50,TY-1,124],[18,TY-1,124]]);PP(c,q);c.fillStyle='#ecebe6';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=1.6;c.stroke();
    for(let i=0;i<6;i++){const p=cam.P(22+(i%3)*11,TY-2.4,102+Math.floor(i/3)*12),kk=p[3];c.fillStyle='#f8f7f3';c.fillRect(p[0]-3*kk,p[1]-2.2*kk,6*kk,3*kk);c.fillStyle='#c9c7c0';c.beginPath();c.moveTo(p[0]-3.4*kk,p[1]-2.2*kk);c.lineTo(p[0],p[1]-4*kk);c.lineTo(p[0]+3.4*kk,p[1]-2.2*kk);c.fill();}}
  // договор едет к тебе под рукой шефа
  const dz=lp(116,70,push),dx=lp(14,6,push),da=lp(.2,.02,push),pt=c6contract(c,cam,dx,dz,TY-.25,da),ph=Math.min(push,.42),ptH=(u,v)=>{const z2=lp(116,70,ph),x2=lp(14,6,ph),a2=lp(.2,.02,ph),ca=Math.cos(a2),sa=Math.sin(a2);return cam.P(x2+u*ca-v*sa,TY-.6,z2+u*sa+v*ca);};
  {const a=pt(-3,-5),b=pt(5,9),kk=a[3];c.lineCap='round';c.strokeStyle='#16181e';c.lineWidth=1.8*kk;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.strokeStyle='#c9b27a';c.lineWidth=1.9*kk;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(lp(a[0],b[0],.12),lp(a[1],b[1],.12));c.stroke();}
  const pal=H6.PAL.warm,ld=[-.75,-.66],cl={c:'#1e222b',sh:'#111419',rim:'#ffcf9a'},cf={c:'#ece8df',sh:'#9c958a'};
  const gp=ptH(0,-11),rest=toPx(B,[-8,tyB+10.5]),bk=c6e(t,5.55,.35);
  armTo(c,B,-1,tyB,[lp(gp[0],rest[0],bk),lp(gp[1],rest[1],bk)],{pal,light:ld,cloth:cl,cuff:cf,hs:16});
  armTo(c,B,1,tyB,toPx(B,[9,tyB+10]),{pal,light:ld,cloth:cl,cuff:cf,hs:16,hand:H6.top({spread:.1,curl:[.32,.38,.44,.52],th:.3,thc:.2})});
  C2H.bossFg(c,t,cam);};

/* ===================== 4. «последний кредит перед пенсией» — настольный календарь, дата обведена ===================== */
C6.pension=(c,t,u)=>{c.fillStyle='#3b2416';c.fillRect(-W,-H,3*W,3*H);
  // стол: тёмный орех, полосы
  for(let i=0;i<14;i++){c.fillStyle=i%2?'rgba(0,0,0,.08)':'rgba(255,190,140,.035)';c.fillRect(-200,i*160-100,W+400,80);}
  // папка «кредитный договор» под календарём
  c.save();c.translate(420,1250);c.rotate(-.08);c.fillStyle='#16233a';rr(c,-330,-230,700,470,10);c.fill();c.strokeStyle='#0a0f18';c.lineWidth=3;c.stroke();
  txt(c,'КРЕДИТНЫЙ ДОГОВОР',0,-150,{font:'800 34px Man',fill:'#d8c08a',ls:3});c.fillStyle='#d8c08a';c.fillRect(-160,-118,320,3);
  c.save();c.translate(170,90);c.rotate(-.22);c.strokeStyle='rgba(200,40,40,.85)';c.lineWidth=6;rr(c,-150,-44,300,88,10);c.stroke();txt(c,'ПОСЛЕДНИЙ',0,4,{font:'900 44px Mont',fill:'rgba(200,40,40,.85)',ls:3});c.restore();c.restore();
  // календарь: спираль, лист «май 2012», дни зачёркнуты, одна дата обведена — «пенсия»
  const z=1+.06*c1io(u);c.save();c.translate(560,860);c.scale(z,z);c.rotate(.05);
  c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=30;c.shadowOffsetY=18;c.fillStyle='#f4efe4';rr(c,-330,-330,660,620,12);c.fill();c.restore();
  c.strokeStyle='#1c1612';c.lineWidth=3;rr(c,-330,-330,660,620,12);c.stroke();
  c.fillStyle='#b8322b';rr(c,-330,-330,660,120,12);c.fill();c.fillRect(-330,-250,660,40);
  txt(c,'МАЙ 2012',0,-262,{font:'900 64px Mont',fill:'#fff6ea',ls:4});
  for(let i=0;i<9;i++){const x=-300+i*75;c.fillStyle='#9a9a9a';rr(c,x,-352,14,46,7);c.fill();c.strokeStyle='#333';c.lineWidth=2;c.stroke();}
  const D=['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'];D.forEach((d,i)=>txt(c,d,-270+i*90,-170,{font:'700 24px Man',fill:i>4?'#b8322b':'#5a5048'}));
  const crossed=Math.floor(lp(10,25,c6e(t,5.95,.9)));
  for(let dd=1;dd<=31;dd++){const idx=dd+1,col=idx%7,row=Math.floor(idx/7),x=-270+col*90,y=-110+row*78;
    txt(c,String(dd),x,y,{font:'800 34px Man',fill:col>4?'#b8322b':'#2a241f'});
    if(dd<=crossed&&dd!==28){c.strokeStyle='rgba(30,30,40,.55)';c.lineWidth=3;c.beginPath();c.moveTo(x-18,y-16);c.lineTo(x+18,y+16);c.moveTo(x+18,y-16);c.lineTo(x-18,y+16);c.stroke();}
    if(dd===28){const k=c6e(t,6.55,.5);if(k>0){c.strokeStyle='#d42a24';c.lineWidth=7;c.lineCap='round';c.beginPath();c.ellipse(x,y,44,34,-.2,-1.2,-1.2+TAU*1.08*k);c.stroke();
      if(k>.6)txt(c,'пенсия',x+30,y+62,{font:`700 ${Math.round(40+10*(k-.6))}px Cav`,fill:'#d42a24',a:c1cl((k-.6)/.3)});}}}
  c.restore();
  // ручка-маркер, которой обводят
  {const k=c6e(t,6.5,.6),a=-1.2+TAU*1.08*k,x=560+(-270+1*90)*z+44*Math.cos(a)*z,y=860+(-110+4*78)*z+34*Math.sin(a)*z;
    if(t>6.3){P6.pen(c,[x,y],[x+330,y+300],26);}}};

/* ===================== 5. «посёлок «Рай миллионеров»» — ныряем в белый макет: оживает ===================== */
C6.paradise=(c,t,u)=>{const z=lp(.55,1.12,E.outC(c1cl(u*1.6)))+.06*u;c.fillStyle='#2a1a10';c.fillRect(-W,-H,3*W,3*H);
  c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  // основа макета
  c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=60;c.shadowOffsetY=30;c.fillStyle='#ecebe6';c.fillRect(-60,180,1200,1560);c.restore();
  c.fillStyle='#e4e8dc';c.fillRect(-40,200,1160,1520);
  // газоны, пруд, дороги
  const G='#9cc283',G2='#86b06e';c.fillStyle=G;c.fillRect(-40,200,1160,1520);
  c.fillStyle='#d9d7cf';c.fillRect(-40,900,1160,110);c.fillRect(470,200,110,1520);c.fillStyle='#f4f3ee';c.fillRect(-40,950,1160,6);c.fillRect(522,200,6,1520);
  c.fillStyle='#6fa5d1';c.beginPath();c.ellipse(830,1350,190,120,.2,0,TAU);c.fill();c.strokeStyle='#eef6ff';c.lineWidth=6;c.stroke();
  c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(800+20*Math.sin(t*1.4),1320,60,14,.2,0,TAU);c.fill();
  // дома: белые, крыши светло-серые, тени по солнцу
  const house=(x,y,w,h,r)=>{c.save();c.translate(x,y);c.rotate(r);c.fillStyle='rgba(30,40,30,.28)';c.fillRect(-w/2+16,-h/2+16,w,h);c.fillStyle='#fbfbf8';c.fillRect(-w/2,-h/2,w,h);
    c.fillStyle='#d7d6d0';c.beginPath();c.moveTo(-w/2,-h/2);c.lineTo(w/2,-h/2);c.lineTo(w/2-w*.18,0);c.lineTo(-w/2+w*.18,0);c.closePath();c.fill();c.fillStyle='#c4c3bc';c.beginPath();c.moveTo(-w/2,h/2);c.lineTo(w/2,h/2);c.lineTo(w/2-w*.18,0);c.lineTo(-w/2+w*.18,0);c.closePath();c.fill();
    c.strokeStyle='#6c6a64';c.lineWidth=2;c.strokeRect(-w/2,-h/2,w,h);c.beginPath();c.moveTo(-w/2+w*.18,0);c.lineTo(w/2-w*.18,0);c.stroke();c.fillStyle='#7ab0d8';c.fillRect(-w*.42,h*.2,w*.18,h*.16);c.restore();};
  [[180,380],[330,380],[180,560],[330,560],[180,740],[330,740],[720,380],[880,380],[720,560],[880,560],[720,740],[180,1150],[330,1150],[180,1330],[330,1330],[180,1510],[330,1510],[690,1580],[880,1600]].forEach(([x,y],i)=>house(x,y,110,86,(i%3-1)*.05));
  // деревья
  const r=rng(4);for(let i=0;i<46;i++){const x=-20+r()*1120,y=220+r()*1480;if(Math.abs(x-525)<75||Math.abs(y-955)<75)continue;if(Math.hypot(x-830,(y-1350)*1.5)<230)continue;
    c.fillStyle='rgba(30,50,25,.3)';c.beginPath();c.arc(x+10,y+10,18,0,TAU);c.fill();c.fillStyle=G2;c.beginPath();c.arc(x,y,18,0,TAU);c.fill();c.fillStyle='#bfe0a3';c.beginPath();c.arc(x-5,y-6,7,0,TAU);c.fill();c.strokeStyle='#3d5a30';c.lineWidth=2;c.beginPath();c.arc(x,y,18,0,TAU);c.stroke();}
  // машинки едут
  const car=(x,y,a,col)=>{c.save();c.translate(x,y);c.rotate(a);c.fillStyle='rgba(0,0,0,.3)';rr(c,-18,-9,40,22,6);c.fill();c.fillStyle=col;rr(c,-20,-11,40,22,6);c.fill();c.fillStyle='#24303c';c.fillRect(-6,-9,14,18);c.strokeStyle='#222';c.lineWidth=2;rr(c,-20,-11,40,22,6);c.stroke();c.restore();};
  car(((t-7.3)*380+100)%1300-80,930,0,'#c0392b');car(1200-((t-7.3)*300+300)%1300,975,Math.PI,'#2c3e50');car(500,((t-7.3)*340+500)%1600+150,Math.PI/2,'#f5f5f5');
  // табличка
  c.save();c.translate(540,1680);c.fillStyle='#c9a85a';rr(c,-230,-36,460,72,6);c.fill();c.strokeStyle='#6a5222';c.lineWidth=3;c.stroke();txt(c,'«РАЙ МИЛЛИОНЕРОВ»',0,2,{font:'800 34px Man',fill:'#2a1a0a',ls:2});c.restore();
  c.restore();
  // птицы над макетом (не масштабируются — они ближе к камере)
  for(let i=0;i<3;i++){const k=(t-7.3)*.6+i*.28,x=lp(-120,1200,k%1.2/1.2),y=600+i*140+60*Math.sin(k*4),wf=Math.sin(t*14+i*2);c.save();c.translate(x,y);c.fillStyle='rgba(0,0,0,.18)';c.beginPath();c.ellipse(60,90,30,8,0,0,TAU);c.fill();
    c.strokeStyle='#f7f7f7';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(-34,-10*wf);c.quadraticCurveTo(-14,-22*wf,0,0);c.quadraticCurveTo(14,-22*wf,34,-10*wf);c.stroke();c.strokeStyle='#333';c.lineWidth=2;c.stroke();c.restore();}};

/* ===================== 6. «Ты подписываешь не глядя» — подпись от первого лица, на «не глядя» веки закрываются ===================== */
C6.sign=(c,t,u)=>{c.fillStyle='#3a2414';c.fillRect(-W,-H,3*W,3*H);for(let i=0;i<14;i++){c.fillStyle=i%2?'rgba(0,0,0,.08)':'rgba(255,190,140,.03)';c.fillRect(-200,i*160-80,W+400,80);}
  const z=1+.05*u;c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  // договор: заголовок, текст, строка «Заёмщик»
  c.save();c.translate(500,900);c.rotate(-.06);c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=30;c.shadowOffsetY=16;c.fillStyle='#f3efe6';c.fillRect(-400,-760,800,1180);c.restore();
  c.strokeStyle='#1a1d24';c.lineWidth=2;c.strokeRect(-400,-760,800,1180);
  txt(c,'КРЕДИТНЫЙ ДОГОВОР № 4471/12',0,-680,{font:'800 30px Man',fill:'#1d222c',ls:1});txt(c,'«Мегаполис» · коттеджный посёлок «Рай миллионеров»',0,-636,{font:'600 22px Man',fill:'#3a404a'});
  for(let i=0;i<16;i++){c.fillStyle='#9aa0a8';c.fillRect(-340,-580+i*36,lp(560,680,(i*41%17)/17),7);}
  c.fillStyle='#2a2f3a';c.fillRect(-340,40,640,3);txt(c,'Заёмщик:',-335,10,{font:'700 26px Man',fill:'#2a2f3a',align:'left'});txt(c,'/ М. Андреев /',300,10,{font:'600 24px Man',fill:'#2a2f3a',align:'right'});
  // подпись пишется по времени
  const sk=c6e(t,8.85,1.15),SIG=[];for(let i=0;i<=80;i++){const q=i/80,x=-180+q*400,y=20-30*Math.sin(q*TAU*2.2)*Math.exp(-q*.6)-12*Math.sin(q*TAU*5.3);SIG.push([x,y]);}
  const n=Math.floor(SIG.length*sk);c.strokeStyle='#1c2a6a';c.lineWidth=5;c.lineCap='round';c.lineJoin='round';if(n>1){c.beginPath();SIG.slice(0,n).forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();}
  const tip=SIG[Math.max(0,n-1)];c.restore();
  // кисть с ручкой: кончик ручки — в конце подписи
  const tipS=[500+(tip[0]*Math.cos(-.06)-tip[1]*Math.sin(-.06)),900+(tip[0]*Math.sin(-.06)+tip[1]*Math.cos(-.06))];
  const Hd=H6.pen(),s=430,ang=-.5,o0={x:0,y:0,s,ang,side:1},T0=H6.pt(o0,Hd.T),o={x:tipS[0]-T0[0],y:tipS[1]-T0[1]+6*Math.sin(t*30)*(sk>0&&sk<1?1:0),s,ang,pal:H6.PAL.paper,light:[-.62,-.78]};
  H6.draw(c,Hd,{...o,layer:'b',cast:{dx:.07,dy:.09,a:.3}});P6.pen(c,H6.pt(o,Hd.T),H6.pt(o,Hd.Q),.05*s);H6.draw(c,Hd,{...o,layer:'f'});
  const Wp=H6.pt(o,[.02,.04]),dir=Math.PI/2+ang;
  H6.tube(c,[[Wp[0]-Math.cos(dir)*10,Wp[1]-Math.sin(dir)*10],[Wp[0]+Math.cos(dir)*60,Wp[1]+Math.sin(dir)*60]],[.3*s,.31*s],'#e9ecf1',{sh:'#a2abb8',rim:'#fff0d8',light:[-.62,-.78],ol:'#382620'});
  H6.tube(c,[[Wp[0]+Math.cos(dir)*50,Wp[1]+Math.sin(dir)*50],[Wp[0]+Math.cos(dir)*700,Wp[1]+Math.sin(dir)*700]],[.34*s,.42*s],'#1b1e25',{sh:'#0f1116',rim:'#ffcf9a',light:[-.62,-.78],ol:'#0c0e12',fold:[[.25,.7]]});
  c.restore();
  // «не глядя» — веки закрываются, ручка ещё пишет
  const cl=c6e(t,9.72,.6);if(cl>0)c3lids(c,1-cl);};

/* ===================== ВИП: стена-капсула, розовый свет клуба, круглый стеклянный стол ===================== */
function c6vip(c,t,o){const TY=-66,cam=C3(o.E,o.T,1520,o.roll||0);if(!C2CAM0)C2CAM0=C3([0,-122,0],[0,-95,200],1520,0);
  const LPp=cam.P(2,-130,252),L0p=C2CAM0.P(2,-130,252),L0=[L0p[0],L0p[1]],sc=LPp[3]/L0p[3];
  c.save();c.translate(LPp[0],LPp[1]);c.scale(sc,sc);c.translate(-L0[0],-L0[1]);capsuleN(c,C2CAM0,L0);c.restore();
  const bp=t>=0?Math.exp(-(t%C2BT)*6):0,pk=o.pink||'255,60,170';
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,-120,1050,0,980,[[0,`rgba(${pk},${.14+.14*bp})`],[.6,`rgba(${pk},${.05+.05*bp})`],[1,`rgba(${pk},0)`]]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  C2H.vipBg(c,t,cam,LPp);
  return {cam,TY,LPp,sc,tyOf:p=>{const f=cam.P(0,TY,114);return(f[1]-p[1])/p[3];}};}
function c6table(c,V){const {cam,TY,sc}=V,TC=[0,TY,70],TR=44,rim=[];for(let i=0;i<=72;i++){const a=i/72*TAU;rim.push(cam.P(TC[0]+Math.cos(a)*TR,TY,TC[2]+Math.sin(a)*TR));}
  PP(c,rim);c.fillStyle='#2b3f4b';c.fill();c.save();PP(c,rim);c.clip();c.fillStyle=LG(c,0,rim[54][1],0,rim[18][1],[[0,'#3c5563'],[.5,'#2b3f4b'],[1,'#1d2b35']]);c.fillRect(0,0,W,H);
  {const rl=cam.P(2,TY,100);c.save();c.translate(rl[0],rl[1]);c.scale(1.7*sc,.38*sc);c.fillStyle=RG(c,0,0,0,150,[[0,'rgba(220,238,255,.5)'],[.35,'rgba(220,238,255,.16)'],[1,'rgba(220,238,255,0)']]);c.fillRect(-160,-160,320,320);c.restore();}c.restore();
  c.strokeStyle='#8fa3b4';c.lineWidth=7;PP(c,rim);c.stroke();c.strokeStyle='rgba(226,238,248,.85)';c.lineWidth=2;c.beginPath();rim.slice(40,66).forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.stroke();c.strokeStyle='#0c0f17';c.lineWidth=2;PP(c,rim);c.stroke();return rim;}
// айфон, лежащий на столе в перспективе: угол a, экран scr(c,w,h)
function c6phoneFlat(c,cam,P0,a,scr){const ca=Math.cos(a),sa=Math.sin(a),pt=(uu,vv)=>cam.P(P0[0]+uu*ca-vv*sa,P0[1],P0[2]+uu*sa+vv*ca),q=[pt(-3.6,-7.4),pt(3.6,-7.4),pt(3.6,7.4),pt(-3.6,7.4)];
  c.save();c.shadowColor='rgba(4,10,18,.6)';c.shadowBlur=14;c.shadowOffsetY=8;PP(c,q);c.fillStyle='#b9bec6';c.fill();c.restore();PP(c,q);c.strokeStyle='#121318';c.lineWidth=2;c.stroke();
  const s2=[pt(-3.2,-5.6),pt(3.2,-5.6),pt(3.2,5.6),pt(-3.2,5.6)];PP(c,s2);c.fillStyle='#0b0d12';c.fill();
  if(scr){c.save();PP(c,s2);c.clip();scr(c,s2);c.restore();}return pt;}

/* ===================== 7. Миша: «Друг Миша хочет твои деньги» — подаётся вперёд, двигает к тебе телефон ===================== */
C6.misha=(c,t,u)=>{const k=c1io(u),V=c6vip(c,t,{E:[lp(-32,-29,k),-121,lp(-2,10,k)],T:[lp(-21,-18,k),-90,200]}),{cam,TY}=V;
  const lean=c2k(t,[[10.5,0],[11.2,1]]),MI=cam.P(-21,-101+1.2*lean,124-8*lean),ty=V.tyOf(MI);
  const PM={ch:'misha',F:FC6.vip,ty,jk:{c:'#aab4c3',s:'#5d687e',d:'#3b4256'},shirt:'#aab4c3',shirtS:'#5d687e',noLapel:1,wide:1.1,open:c1blink(t,.3),talk:c6talk(t,[[10.55,11.35],[11.55,12.0]],5),dx:c2k(t,[[10.4,.6],[10.8,0]]),nod:.4*c2bump(t,[11.0,11.7]),tilt:.03*Math.sin(t*6)};
  persAt(c,MI,PM);c6table(c,V);
  const push=c6e(t,10.9,.8),P0=[lp(-26,-21,push),TY-.4,lp(108,94,push)],phh=Math.min(push,.55),PH0=[lp(-26,-21,phh),TY-.4,lp(108,94,phh)],aH=lp(-.3,-.04,phh);
  const ppt=c6phoneFlat(c,cam,P0,lp(-.3,-.04,push),(cc,q)=>{const g=c1cl(1-Math.abs(t-11.75)/.6);cc.fillStyle=LG(cc,q[0][0],q[0][1],q[2][0],q[2][1],[[0,'#28344a'],[1,'#0e1420']]);cc.fillRect(0,0,W,H);
    if(g>0){cc.fillStyle=`rgba(120,210,140,${.5*g})`;cc.fillRect(0,0,W,H);}});
  const pal=H6.PAL.vip,ld=[-.5,-.86],cl={c:'#aab4c3',sh:'#5d687e',rim:'#efe2ff'};
  const bkM=c6e(t,11.55,.4),gq=(()=>{const ca=Math.cos(aH),sa=Math.sin(aH);return cam.P(PH0[0]+0*ca+6.2*sa,PH0[1],PH0[2]+0*sa-6.2*ca);})(),rM=toPx(MI,[-8,ty+10]),
    gp=[lp(gq[0],rM[0],bkM),lp(gq[1],rM[1],bkM)];armTo(c,MI,-1,ty,gp,{pal,light:ld,cloth:cl,cuff:false,hs:16.5,hand:H6.top({spread:.2,curl:[.1,.1,.14,.2],th:.45})});
  armTo(c,MI,1,ty,toPx(MI,[15,ty+7]),{pal,light:ld,cloth:cl,cuff:false,hs:16.5,hand:H6.top({spread:.12,curl:[.3,.36,.42,.5],th:.3,thc:.2})});
  C2H.vipFg(c,t,cam,V.LPp,MI,MI);
  const op=c6e(t,10.4,.3);if(op<1)c3lids(c,op);};

/* ===================== 8. «до открытия его клуба месяц» — на телефоне: «Открытие через 30 дней» ===================== */
C6.opening=(c,t,u)=>{c.fillStyle='#1a1d2a';c.fillRect(-W,-H,3*W,3*H);
  c.fillStyle=LG(c,0,0,0,H,[[0,'#2c3a48'],[1,'#141c26']]);c.fillRect(-W,-H,3*W,3*H);
  c3bokeh(c,t,{n:14,r0:40,r1:120,cols:['#ff4fb0','#a46bff','#ffffff'],a:.16,y0:0,h:H,seed:61,dx:50,vx:-8});
  const z=1+.1*c1io(u);c.save();c.translate(540,980);c.scale(z,z);c.rotate(.05);
  P6.iphone(c,0,0,560,0,(cc,sx,sy,sw,sh)=>{cc.fillStyle=LG(cc,0,sy,0,sy+sh,[[0,'#2a0a2e'],[1,'#0c0414']]);cc.fillRect(sx,sy,sw,sh);
    // неоновая вывеска клуба
    const fl=Math.sin(t*23)*Math.sin(t*7)>.9?.4:1;txt(cc,'MISHA',0,sy+sh*.15,{font:'900 92px Mont',fill:'#ff5cc8',shadow:'#ff3fb0',sb:24,a:fl});txt(cc,'CLUB',0,sy+sh*.25,{font:'800 44px Mont',fill:'#ffd0f0',ls:14,a:fl});
    txt(cc,'СКОРО ОТКРЫТИЕ',0,sy+sh*.38,{font:'800 34px Man',fill:'#ffffff',ls:3});
    const days=t<12.75?31:30,fk=c1cl((t-12.75)/.25);
    cc.save();cc.translate(0,sy+sh*.6);cc.fillStyle='#1a0c20';rr(cc,-150,-120,300,240,20);cc.fill();cc.strokeStyle='#ff5cc8';cc.lineWidth=4;cc.stroke();
    cc.save();cc.scale(1,fk<1&&t>=12.75?lp(.2,1,fk):1);txt(cc,String(days),0,-6,{font:'900 170px Mont',fill:'#ffffff'});cc.restore();txt(cc,'ДНЕЙ',0,92,{font:'800 34px Man',fill:'#ff9ae0',ls:6});cc.restore();
    txt(cc,'до открытия · 14 июня',0,sy+sh*.86,{font:'600 30px Man',fill:'rgba(255,255,255,.7)'});});
  c.restore();};

/* ===================== 9–10. «а в кассе дыра в шестьсот тысяч долларов» — пустой сейф, потом цифра ===================== */
function c6safe(c,t,open,dark){c.fillStyle='#10141c';c.fillRect(-W,-H,3*W,3*H);
  for(let i=0;i<22;i++){c.fillStyle=i%2?'#151a24':'#121722';c.fillRect(-200,i*96-40,W+400,96);}
  // сейф в стене
  c.save();c.translate(540,960);c.fillStyle='#2a3240';rr(c,-380,-460,760,920,26);c.fill();c.strokeStyle='#0a0d12';c.lineWidth=5;c.stroke();
  c.fillStyle='#0d1118';rr(c,-330,-410,660,820,14);c.fill();
  // внутри: полки пустые, одна резинка, пыль
  c.fillStyle='#1a212c';c.fillRect(-310,-80,620,16);c.fillRect(-310,170,620,16);c.fillStyle='rgba(160,180,210,.12)';c.fillRect(-310,-80,620,4);c.fillRect(-310,170,620,4);
  c.strokeStyle='#a8743a';c.lineWidth=5;c.beginPath();c.ellipse(-60,150,44,14,.15,0,TAU);c.stroke();
  // дверь на петлях справа: открывается
  const a=open;if(a<1){const wv=660*(1-a)*(1-.15*a);c.save();c.translate(330,0);c.fillStyle='#3a4454';rr(c,-wv,-410,wv,820,10);c.fill();c.strokeStyle='#0a0d12';c.lineWidth=4;c.stroke();
    if(wv>140){c.translate(-wv/2,0);c.scale(Math.max(.15,1-a),1);c.fillStyle='#5a6678';c.beginPath();c.arc(0,0,90,0,TAU);c.fill();c.strokeStyle='#1a1f28';c.lineWidth=6;c.stroke();
      for(let i=0;i<12;i++){const aa=i/12*TAU+t*.4;c.beginPath();c.moveTo(Math.cos(aa)*60,Math.sin(aa)*60);c.lineTo(Math.cos(aa)*86,Math.sin(aa)*86);c.stroke();}
      c.fillStyle='#8f9bb0';c.beginPath();c.arc(0,0,26,0,TAU);c.fill();}c.restore();}
  c.restore();
  // красная лампа тревоги мигает, холодный луч фонаря
  const rb=.5+.5*Math.sin(t*9);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,980,180,0,900,[[0,`rgba(255,40,30,${.35*rb})`],[1,'rgba(255,40,30,0)']]);c.fillRect(-W,-H,3*W,3*H);c.restore();
  c3dust(c,t,{n:70,a:.5,seed:83,col:'#dce8ff',clip:cc=>{cc.beginPath();cc.arc(540,980,620,0,TAU);}});
  if(dark){c.fillStyle=`rgba(0,0,0,${dark})`;c.fillRect(-W,-H,3*W,3*H);}}
C6.safe=(c,t,u)=>{c6safe(c,t,c6e(t,14.1,.9),0);};
C6.hole=(c,t,u)=>{c6safe(c,t,1,.45);const k=c1cl((t-15.49)/.16),s=lp(1.6,1,E.outB(k)),sh=t-15.49<.4?8*Math.exp(-(t-15.49)*10)*Math.sin(t*90):0;
  c.save();c.translate(540+sh,900);c.scale(s,s);txt(c,'−600 000 $',0,0,{font:'900 150px Mont',fill:'#ff3b30',sw:18,stroke:'rgba(20,6,6,.9)',shadow:'rgba(255,40,30,.6)',sb:40});c.restore();
  txt(c,'В КАССЕ КЛУБА',540,1010,{font:'800 40px Man',fill:'rgba(255,255,255,.85)',ls:8,a:c1cl((t-15.7)/.2)});};

/* ===================== 11. Вадим: «Лучший друг Вадим хочет» — со стаканом виски ===================== */
C6.vadim=(c,t,u)=>{const k=c1io(u),V=c6vip(c,t,{E:[lp(30,24,k),-120,lp(-4,10,k)],T:[lp(22,18,k),-99,200],pink:'110,150,255'}),{cam,TY}=V;
  const VA=cam.P(25,-102,132),ty=V.tyOf(VA);
  const PV={ch:'vadim',F:FC6.vipB,ty,jk:{c:'#1c2232',s:'#10141e',d:'#0a0d14'},shirt:'#8ea6c6',shirtS:'#5d7394',tie:'#1d2235',open:c1blink(t,1.3),talk:c6talk(t,[[17.0,17.7]],6),dx:c2k(t,[[16.8,-.8],[17.2,-.2]]),look:c2k(t,[[16.8,-.5],[17.3,0]]),nod:.4*c2bump(t,[17.8])};
  persAt(c,VA,PV);c6table(c,V);
  const lift=c6e(t,17.55,.5),gx=VA[0]-3*VA[3],gy=VA[1]+(ty-7-9*lift)*VA[3],s=20*VA[3];
  const Hd=H6.glassF({R:.23}),o={x:gx,y:gy,s,side:1,pal:H6.PAL.cold,light:[-.5,-.86]};
  H6.draw(c,Hd,{...o,layer:'b'});P6.glass(c,gx,gy+.26*s,.23*s,.52*s,{cast:false});H6.draw(c,Hd,{...o,layer:'f'});
  const Wp=H6.pt(o,[-.23-.25,.37]),EL=toPx(VA,[-18,ty+4]);
  H6.tube(c,[[Wp[0]+3,Wp[1]-2],[lp(Wp[0],EL[0],.18),lp(Wp[1],EL[1],.18)]],[.29*s,.3*s],'#a9c2e2',{sh:'#7088aa',rim:'#d6e6ff',light:o.light,ol:'#221f2b'});
  H6.tube(c,[[lp(Wp[0],EL[0],.14),lp(Wp[1],EL[1],.14)],EL],[.33*s,.4*s],'#1c2232',{sh:'#10141e',rim:'#d6e6ff',light:o.light,ol:'#0c0e14',fold:[[.4,.7]]});
  C2H.vipFg(c,t,cam,V.LPp,VA,VA);};

/* ===================== 12. «того же, что и ты» — чокаются (сбоку): Вадим слева, ты справа ===================== */
C6.clink=(c,t,u)=>{c.fillStyle='#24140c';c.fillRect(-W,-H,3*W,3*H);c.fillStyle=LG(c,0,0,0,H,[[0,'#3a2214'],[.6,'#24140c'],[1,'#120a06']]);c.fillRect(-W,-H,3*W,3*H);
  c3bokeh(c,t,{n:16,r0:40,r1:130,cols:['#ffb060','#ff7a3a','#ffe0a0'],a:.2,y0:0,h:1300,seed:71,dx:40,vx:-10});
  const ap=c6e(t,18.15,.45),hit=t>=18.62,bk=hit?c1io(c1cl((t-18.62)/.5))*.18:0,pal=H6.PAL.amber,ld=[-.2,-.98],s=470;
  const gl=(gx,gy,side,cloth,cuff)=>{const Hd=H6.glassF({R:.23}),o={x:gx,y:gy,s,side,pal,light:ld};H6.draw(c,Hd,{...o,layer:'b'});P6.glass(c,gx,gy+.26*s,.23*s,.52*s,{cast:false,tilt:side*-.08});H6.draw(c,Hd,{...o,layer:'f'});
    const W0=H6.pt(o,[-.23-.25,.37]),dir=side>0?2.35:Math.PI-2.35;H6.tube(c,[[W0[0],W0[1]],[W0[0]+Math.cos(dir)*.28*s,W0[1]+Math.sin(dir)*.28*s]],[.29*s,.3*s],cuff.c,{sh:cuff.sh,rim:'#ffcf8a',light:ld,ol:pal.ol});
    H6.tube(c,[[W0[0]+Math.cos(dir)*.22*s,W0[1]+Math.sin(dir)*.22*s],[W0[0]+Math.cos(dir)*900,W0[1]+Math.sin(dir)*900]],[.34*s,.44*s],cloth.c,{sh:cloth.sh,rim:'#ffcf8a',light:ld,ol:'#0c0e14'});};
  const x1=lp(170,382,ap)-30*bk,x2=lp(910,698,ap)+30*bk,y=960;
  gl(x1,y,1,{c:'#1d2334',sh:'#10141e'},{c:'#a9c2e2',sh:'#7088aa'});gl(x2,y-10,-1,{c:'#1b1e25',sh:'#0f1116'},{c:'#e9ecf1',sh:'#a2abb8'});
  if(hit){const d=t-18.62,cx=540,cy=y-.24*s;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,cx,cy,0,260,[[0,`rgba(255,240,200,${.9*Math.exp(-d*5)})`],[1,'rgba(255,240,200,0)']]);c.fillRect(0,0,W,H);c.restore();
    const r=rng(3);for(let i=0;i<14;i++){const a=-Math.PI/2+(r()-.5)*2.4,v=300+r()*500,x=cx+Math.cos(a)*v*d,yy=cy+Math.sin(a)*v*d+900*d*d;c.fillStyle='rgba(240,160,60,.9)';c.beginPath();c.ellipse(x,yy,6,9,a,0,TAU);c.fill();}}};

/* ===================== 13. «и вы вкладываете по триста тысяч» — два перевода на экране ===================== */
C6.transfer=(c,t,u)=>{c.fillStyle=LG(c,0,0,0,H,[[0,'#22333e'],[1,'#121c24']]);c.fillRect(-W,-H,3*W,3*H);c3beams(c,t,C3CLUB,.4);
  c3bokeh(c,t,{n:11,r0:28,r1:90,cols:['#5f8fff','#ffffff','#ff4fb0'],a:.11,seed:91,dx:70,vx:-10});
  const bz=t=>[19.85,20.87].reduce((s,x)=>{const d=t-x;return d<0||d>.35?s:s+5*Math.exp(-d*9)*Math.sin(d*96);},0),z=1+.06*c1io(u);
  c.save();c.translate(540+bz(t),930);c.scale(z,z);c.rotate(-.06);
  P6.iphone(c,0,0,600,0,(cc,sx,sy,sw,sh)=>{cc.fillStyle='#0f1622';cc.fillRect(sx,sy,sw,sh);cc.fillStyle='#16243a';cc.fillRect(sx,sy,sw,sh*.17);
    txt(cc,'Мегаполис',sx+30,sy+sh*.06,{font:'800 40px Man',fill:'#ffffff',align:'left'});txt(cc,'Переводы',sx+30,sy+sh*.12,{font:'600 26px Man',fill:'rgba(255,255,255,.6)',align:'left'});
    const row=(i,who,a0)=>{const k=c1cl((t-a0)/.25);if(k<=0)return;const y=sy+sh*(.24+i*.24);cc.save();cc.globalAlpha=k;cc.translate(0,(1-k)*40);cc.fillStyle='#1b2a40';rr(cc,sx+22,y,sw-44,sh*.2,20);cc.fill();
      txt(cc,who,sx+50,y+sh*.05,{font:'600 26px Man',fill:'rgba(255,255,255,.65)',align:'left'});txt(cc,'→ Клуб Миши',sx+50,y+sh*.095,{font:'700 30px Man',fill:'#fff',align:'left'});
      txt(cc,'−300 000 $',sx+50,y+sh*.155,{font:'900 50px Mont',fill:'#ffffff',align:'left'});cc.fillStyle='#34c759';cc.beginPath();cc.arc(sx+sw-80,y+sh*.1,30,0,TAU);cc.fill();
      cc.strokeStyle='#fff';cc.lineWidth=7;cc.lineCap='round';cc.beginPath();cc.moveTo(sx+sw-94,y+sh*.1);cc.lineTo(sx+sw-82,y+sh*.1+12);cc.lineTo(sx+sw-62,y+sh*.1-12);cc.stroke();cc.restore();};
    row(0,'Ты',19.85);row(1,'Вадим',20.87);});
  c.restore();
  const kk=c1cl((t-20.95)/.2);if(kk>0)txt(c,'2 × 300 000 $',540,250,{font:'900 96px Mont',fill:'#ffd23f',sw:14,stroke:'rgba(6,8,12,.9)',a:kk});};

/* ===================== 14. «Все чего-то хотят» — тройка: шеф, Миша, Вадим смотрят на тебя ===================== */
C6.all=(c,t,u)=>{c.fillStyle='#0c0e14';c.fillRect(-W,-H,3*W,3*H);
  const L=[['shef',FC6.warm,'#3a2214',{jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#5a1a22',wide:1.12}],
    ['misha',FC6.vip,'#2c2440',{jk:{c:'#aab4c3',s:'#5d687e',d:'#3b4256'},shirt:'#aab4c3',shirtS:'#5d687e',noLapel:1,wide:1.1}],
    ['vadim',FC6.vipB,'#1a2640',{jk:{c:'#1c2232',s:'#10141e',d:'#0a0d14'},shirt:'#8ea6c6',shirtS:'#5d7394',tie:'#1d2235'}]];
  L.forEach(([ch,F,bg,o],i)=>{const a0=21.6+i*.14,k=E.outC(c1cl((t-a0)/.22)),x0=i*360,lean=c6e(t,22.4,.3);
    c.save();c.beginPath();c.rect(x0+2,0,356,H);c.clip();c.translate(0,(1-k)*(i%2?-H:H));c.fillStyle=bg;c.fillRect(x0,0,360,H);
    c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x0+180,700,0,700,[[0,'rgba(255,255,255,.12)'],[1,'rgba(255,255,255,0)']]);c.fillRect(x0,0,360,H);c.restore();
    const s=lp(12.5,13.6,lean);c.translate(x0+190,1180);c.scale(s,s);F6.person(c,{...S6,s},{ch,F,ty:40,...o,open:c1blink(t,i*.7),talk:i===0?c6talk(t,[[21.7,22.4]],7):0,look:(1-i)*.15});c.restore();
    c.fillStyle='#000';c.fillRect(x0+356,0,4,H);});};

/* ===================== 15. «и ты за всё платишь» — чёрная карта к терминалу, «ОПЛАЧЕНО» ===================== */
C6.card=(c,t,u)=>{c.fillStyle='#120d14';c.fillRect(-W,-H,3*W,3*H);
  c.fillStyle=LG(c,0,0,0,H,[[0,'#1d1420'],[.55,'#2a1a1c'],[1,'#120a0c']]);c.fillRect(-W,-H,3*W,3*H);
  for(let i=0;i<9;i++){c.fillStyle=i%2?'rgba(255,170,120,.05)':'rgba(0,0,0,.1)';c.fillRect(-200,1100+i*110,W+400,55);}
  c3bokeh(c,t,{n:14,r0:20,r1:70,cols:['#ff4fb0','#ffb060','#ffffff'],a:.13,y0:120,h:900,seed:99,dx:50});
  c3beams(c,t,[[200,-200,.25,.18,.7,0,380,'#ff3fa4',.22],[880,-200,-.25,.18,.65,2,380,'#7f5bff',.2]],.8);
  // терминал на стойке
  const ok=t>=24.03,z=1+.05*c1io(u);c.save();c.translate(470,820);c.scale(z,z);c.rotate(-.08);
  c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=40;c.shadowOffsetY=20;c.fillStyle='#24202a';rr(c,-210,-300,420,600,36);c.fill();c.restore();c.strokeStyle='#0a080c';c.lineWidth=4;rr(c,-210,-300,420,600,36);c.stroke();
  c.fillStyle=ok?'#0e2a18':'#0d1218';rr(c,-160,-250,320,210,16);c.fill();
  if(ok){txt(c,'ОПЛАЧЕНО',0,-170,{font:'900 50px Mont',fill:'#5dff9e',shadow:'#3dff8a',sb:20});c.strokeStyle='#5dff9e';c.lineWidth=10;c.lineCap='round';c.beginPath();c.moveTo(-40,-110);c.lineTo(-10,-80);c.lineTo(50,-140);c.stroke();}
  else{txt(c,'48 500 ₽',0,-180,{font:'900 50px Mont',fill:'#fff'});txt(c,'приложите карту',0,-110,{font:'600 26px Man',fill:'rgba(255,255,255,.6)'});}
  for(let j=0;j<4;j++)for(let i=0;i<3;i++){c.fillStyle='#3a3442';rr(c,-120+i*90,10+j*66,70,50,10);c.fill();}
  c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=4;for(let i=1;i<=3;i++){c.beginPath();c.arc(150,-280,i*16,Math.PI*.6,Math.PI*1.4);c.stroke();}
  c.restore();
  if(ok){const d=t-24.03;c3flare(c,470,640,1.2,'#7dffb0',.8*Math.exp(-d*3));}
  // рука с картой от первого лица: подносит и касается
  const k=c6e(t,23.05,.55),tap=c2bump(t,[23.62],.07),Hd=H6.card(),s=420,ang=-.45,o={x:lp(1250,770,k),y:lp(1700,1240,k)-18*tap,s,ang,pal:H6.PAL.club,light:[-.5,-.86]};
  H6.draw(c,Hd,{...o,layer:'b'});const C=H6.pt(o,Hd.C);P6.card(c,C[0],C[1],.45*s,.285*s,Hd.Ca+ang+Math.PI);H6.draw(c,Hd,{...o,layer:'f'});
  const Wp=H6.pt(o,[.02,.03]),dir=Math.PI/2+ang;
  H6.tube(c,[[Wp[0]-Math.cos(dir)*8,Wp[1]-Math.sin(dir)*8],[Wp[0]+Math.cos(dir)*60,Wp[1]+Math.sin(dir)*60]],[.3*s,.31*s],'#e9ecf1',{sh:'#a2abb8',rim:'#ffc2e6',light:o.light,ol:'#2a1a26'});
  H6.tube(c,[[Wp[0]+Math.cos(dir)*50,Wp[1]+Math.sin(dir)*50],[Wp[0]+Math.cos(dir)*700,Wp[1]+Math.sin(dir)*700]],[.34*s,.42*s],'#16181d',{sh:'#0c0d10',rim:'#ffc2e6',light:o.light,ol:'#0a0a0e'});};

/* ===================== 16. «не глядя» — телефон в держателе: списания сыплются в 03:47 ===================== */
C6.pay=(c,t,u)=>{c.fillStyle='#0b1220';c.fillRect(-W,-H,3*W,3*H);
  // ночная Тверская сквозь лобовое: огни плывут
  const r=rng(5);for(let i=0;i<26;i++){const x=(r()*1400-160+(t-24.48)*(260+r()*300))%1500-200,y=200+r()*700,s=30+r()*90;c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,y,0,s,[[0,`rgba(${r()>.5?'255,190,110':'130,170,255'},.5)`],[1,'rgba(0,0,0,0)']]);c.fillRect(x-s,y-s,2*s,2*s);c.restore();}
  c.fillStyle='#07090f';c.beginPath();c.moveTo(-200,1250);c.bezierCurveTo(300,1150,800,1150,1300,1230);c.lineTo(1300,2200);c.lineTo(-200,2200);c.fill();
  // держатель и телефон
  const z=1+.08*c1io(u);c.save();c.translate(540,1010);c.scale(z,z);c.rotate(.03);
  c.fillStyle='#1c1f26';rr(c,-60,330,120,260,20);c.fill();c.strokeStyle='#05060a';c.lineWidth=4;c.stroke();
  P6.iphone(c,0,0,520,0,(cc,sx,sy,sw,sh)=>{cc.fillStyle=LG(cc,0,sy,0,sy+sh,[[0,'#152238'],[1,'#070b14']]);cc.fillRect(sx,sy,sw,sh);
    txt(cc,'03:47',0,sy+sh*.13,{font:'200 120px Man',fill:'#fff'});txt(cc,'суббота, 14 апреля',0,sy+sh*.21,{font:'600 26px Man',fill:'rgba(255,255,255,.75)'});
    const N=[['Такси','−2 900 ₽'],['VELVET','−48 500 ₽'],['Бутик на Петровке','−212 000 ₽'],['Клуб Миши','−300 000 $'],['Ресторан','−31 800 ₽'],['VELVET','−65 000 ₽']];
    N.forEach(([a,b],i)=>{const k=c1cl((t-(24.55+i*.18))/.14);if(k<=0)return;const y=sy+sh*(.27+i*.11);cc.save();cc.globalAlpha=k;cc.translate(0,-(1-k)*30);cc.fillStyle='rgba(30,40,60,.85)';rr(cc,sx+18,y,sw-36,sh*.095,16);cc.fill();
      cc.fillStyle='#c0392b';rr(cc,sx+34,y+sh*.022,44,44,10);cc.fill();txt(cc,'M',sx+56,y+sh*.022+23,{font:'900 26px Mont',fill:'#fff'});
      txt(cc,a,sx+96,y+sh*.032,{font:'700 24px Man',fill:'#fff',align:'left'});txt(cc,'Списание '+b,sx+96,y+sh*.068,{font:'600 22px Man',fill:'rgba(255,255,255,.7)',align:'left'});cc.restore();});});
  c.restore();};

/* ---------- монтаж: кадр со своей камерой → переход → цвет → HUD, плашка главы, субтитры ---------- */
function c6shake(t){let x=0,y=0;for(const [te,a] of C6SHK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*10);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te);}return [x,y];}
function c6shot(c,i,t){const [a,b,name]=C6SH[i],u=c1cl((t-a)/(b-a)),h=c2hh(t,C6HH[name]??.6),sk=c6shake(t),bp=t>=0?Math.exp(-(t%C2BT)*14):0,z=(1+(C6Z[name]||0)*c1io(u))*(1+.004*bp);
  c.save();c.translate(540+h[0]+sk[0],960+h[1]+sk[1]);c.rotate((h[2]||0)*.5);c.scale(z,z);c.translate(-540,-960);c.fillStyle='#0b0e13';c.fillRect(-W,-H,3*W,3*H);c1nofin(()=>C6[name](c,t,u));c.restore();}
function c6whip(c,i0,t,tc,vert){const d=.13,p=c1cl((t-(tc-d))/(2*d)),D=vert?H:W,s=D*eio(p),v=D*(eio(c1cl(p+.02))-eio(c1cl(p-.02)))/.04/(2*d),A=c2buf(0),B=c2buf(1);
  c6shot(A,i0,t);c6shot(B,i0+1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(300,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(A.canvas,0,o);c.drawImage(B.canvas,0,o+H);}else{c.drawImage(A.canvas,o,0);c.drawImage(B.canvas,o+W,0);}}c.globalAlpha=1;}
CLIP.draw=(c,t)=>{let i=0;while(i+1<C6SH.length&&t>=C6SH[i+1][0])i++;const [a,b,name,loc]=C6SH[i],nx=C6SH[i+1],tn=nx?nx[0]:1e9,Tn=C6TR[tn],Tc=C6TR[a];
  const wh=T=>T==='whip'||T==='whipv';
  if(wh(Tn)&&t>tn-.13)c6whip(c,i,t,tn,Tn==='whipv');else if(wh(Tc)&&t<a+.13)c6whip(c,i-1,t,a,Tc==='whipv');
  else if(Tc==='cut'&&t<a+.16){const A=c2buf(0);c6shot(A,i,t);const z=1+.06*Math.pow(1-(t-a)/.16,2);c.save();c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(A.canvas,0,0);c.restore();}
  else c6shot(c,i,t);
  if(Tc==='flash'&&t<a+.2){c.fillStyle=`rgba(255,255,255,${.75*Math.pow(1-(t-a)/.2,2)})`;c.fillRect(0,0,W,H);}
  fin10(c,t,{...C6FIN[name],gr:.03});
  c1hud(c,t,loc);c1card(c,t);c1subs(c,t);
  if(t<.12){c.fillStyle=`rgba(255,255,255,${.75*(1-t/.12)})`;c.fillRect(0,0,W,H);}};
CLIP.init=async()=>{};
