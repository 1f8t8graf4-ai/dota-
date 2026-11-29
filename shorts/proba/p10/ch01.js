"use strict";
/* «Духless», глава 01 «Все хотят» — только картинка, без звука (29.11, Андрей: «сделай ролик только рисовку, потом подгоним аудио;
   2 или 3 стиля сразу — чисто тренируем картинку»). Текст — утверждённый вариант 7 (dlx8/syuzhet-UTVERZHDEN-29.11.md).
   t = 0 — удар «Кашалота» после карусели DL_EN (карусель приклеивается ffmpeg отдельно).
   Стили: ?style=vip  — принятые люди nightB (gv11.js), договор v10; люди анфас, по грудь, камера на уровне глаз;
          ?style=flat — плоский, без обводки, как «Акула» (shk.js), но в тёмной палитре «Духless».
   Время строк — по темпу «Династии» (2,8 слова/с), под голос подгоним потом.
   N=<кадров> node render.mjs ch01 vip|flat out.mp4 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man'];
const C1S=Q.get('style')||'vip';
const C1L=[[0.9,4.8,'Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят.'],
  [4.8,8.6,'Шеф хочет твою подпись: последний кредит перед пенсией, посёлок «Рай миллионеров».'],
  [8.6,10.4,'Ты подписываешь не глядя.'],
  [10.4,14.0,'Друг Миша хочет твои деньги: до открытия его клуба месяц,'],
  [14.0,16.8,'а в кассе дыра в шестьсот тысяч долларов.'],
  [16.8,19.4,'Лучший друг Вадим хочет того же, что и ты,'],
  [19.4,21.6,'— и вы вкладываете по триста тысяч.'],
  [21.6,25.2,'Все чего-то хотят, и ты за всё платишь не глядя.']];
const C1DUR=25.9;
const C1KEY=['ХОТЯТ','ПОДПИСЬ','РАЙ','МИЛЛИОНЕРОВ','ДЕНЬГИ','ДЫРА','ШЕСТЬСОТ','ТРИСТА','ГЛЯДЯ','ПЛАТИШЬ'];
// время слов — по слогам внутри строки
const C1W=[];C1L.forEach(([a,b,s],li)=>{const ws=s.split(/\s+/).filter(w=>/[А-Яа-яЁё0-9]/.test(w)),syl=w=>Math.max(1,(w.match(/[аеёиоуыэюя]/gi)||[]).length)+.6,T=ws.reduce((x,w)=>x+syl(w),0);
  let acc=0;ws.forEach(w=>{const wa=a+(b-a)*acc/T;acc+=syl(w);C1W.push({a:wa,b:a+(b-a)*acc/T,w,li});});});
const C1SUB=[];{const STOP=/^(и|а|в|во|на|по|за|с|со|к|ко|у|о|об|от|до|из|не|ни|что|как|перед|под|над|при|для|без|же|то|ты|вы|все|всё|его|её|их|твои|твою|твой)$/i;let cur=[];
  const fl=()=>{if(cur.length){C1SUB.push({ids:cur.slice(),a:C1W[cur[0]].a,b:C1W[cur[cur.length-1]].b});cur=[];}};
  C1W.forEach((w,i)=>{if(cur.length&&C1W[cur[0]].li!==w.li)fl();cur.push(i);const clean=w.w.replace(/[«»"]/g,''),len=cur.map(j=>C1W[j].w).join(' ').length,end=/[.,:—–]$/.test(clean);
    if(end||((cur.length>=3||len>14)&&!STOP.test(clean.replace(/[^А-Яа-яЁё-]/g,''))))fl();});fl();}
// кадры: [начало, конец, сцена, наезд (фокус x,y, зум от→до), место в HUD]
const C1SH=[[0,4.8,'meet',[540,960,1,1.06],'09:14 · МОСКВА-СИТИ'],[4.8,8.6,'boss',[540,900,1,1.07],'19:05 · КАБИНЕТ ШЕФА'],[8.6,10.4,'doc',[540,800,1,1.07],'19:06 · КАБИНЕТ ШЕФА'],
  [10.4,14.0,'misha',[540,960,1,1.05],'23:40 · КЛУБ, ВИП'],[14.0,16.8,'till',[540,1000,1,1.08],'23:52 · КЛУБ МИШИ'],[16.8,19.4,'vadim',[540,960,1,1.05],'23:58 · КЛУБ, ВИП'],
  [19.4,21.6,'transfer',[540,1000,1,1.06],'00:04 · КЛУБ, ВИП'],[21.6,22.8,'card',[540,1000,1,1.1],'01:20 · КЛУБ'],[22.8,24.0,'doc2',[540,960,1,1.06],'19:06 · КАБИНЕТ ШЕФА'],[24.0,C1DUR,'pay',[540,1000,1,1.1],'03:47 · ТВЕРСКАЯ']];
const C1FL=[0,10.4,19.4,21.6,22.8,24.0];   // короткая вспышка на этих склейках
CLIP.init=async()=>{};

/* ---------- общие: подложки, субтитры, HUD, плашка главы ---------- */
const c1cl=(x)=>Math.max(0,Math.min(1,x)),c1io=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,c1out=x=>1-Math.pow(1-x,3);
function c1subs(c,t){const S=C1SUB.filter(s=>t>=s.a-.02&&t<s.b+.22).pop();if(!S)return;const lt=t-S.a,sc=1+.06*Math.exp(-lt*20);
  const words=S.ids.map(i=>({i,s:C1W[i].w.replace(/[«»"]/g,'').replace(/[:,;.—]+$/,'').toUpperCase()}));c.save();c.font='900 84px Mont';
  const sp=22,lines=[];let line=[],lw=0;for(const w of words){const ww=c.measureText(w.s).width;if(line.length&&lw+sp+ww>920){lines.push([line,lw]);line=[];lw=0;}line.push(Object.assign(w,{ww}));lw+=(line.length>1?sp:0)+ww;}lines.push([line,lw]);
  const y0=1400-(lines.length-1)*48;c.translate(540,y0);c.scale(sc,sc);
  lines.forEach(([L,w],li)=>{let x=-w/2;for(const o of L){const on=t>=C1W[o.i].a-.02,key=C1KEY.some(k=>o.s.startsWith(k));
    txt(c,o.s,x+o.ww/2,li*96,{font:'900 84px Mont',fill:on?(key?'#ffd23f':'#ffffff'):'rgba(205,210,218,.7)',sw:14,stroke:'rgba(6,8,12,.95)'});x+=o.ww+sp;}});c.restore();}
function c1hud(c,t,loc){c.save();c.fillStyle=LG(c,0,0,0,220,[[0,'rgba(4,6,10,.55)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,220);c.fillStyle=LG(c,0,1700,0,H,[[0,'rgba(4,6,10,0)'],[1,'rgba(4,6,10,.6)']]);c.fillRect(0,1700,W,220);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();
  txt(c,loc,82,93,{font:'700 30px Man',fill:'rgba(255,255,255,.92)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});
  txt(c,'2012',1018,93,{font:'700 30px Man',fill:'rgba(255,255,255,.75)',align:'right',ls:3,shadow:'rgba(0,0,0,.6)',sb:10});
  // полоса главы снизу
  const y=1810,x0=60,x1=1020,k=c1cl(t/C1DUR);c.fillStyle='rgba(255,255,255,.18)';c.fillRect(x0,y,x1-x0,3);c.fillStyle='#ffd23f';c.fillRect(x0,y,(x1-x0)*(.0+.25*k),3);
  for(let i=0;i<=4;i++){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(x0+(x1-x0)*i/4-1,y-6,2,15);}
  txt(c,'01 / 04 · ВСЕ ХОТЯТ',x0,y-30,{font:'700 24px Man',fill:'rgba(255,255,255,.8)',align:'left',ls:3});c.restore();}
function c1card(c,t){if(t>1.5)return;const a=t<1.1?1:1-(t-1.1)/.4,k=c1out(c1cl(t/.35));c.save();c.globalAlpha=a;
  c.fillStyle='rgba(4,6,10,.55)';c.fillRect(0,780,W,330);
  txt(c,'01',540,860-12*(1-k),{font:'900 120px Mont',fill:'#ffd23f'});c.fillStyle='#ffd23f';c.fillRect(540-90*k,930,180*k,4);
  txt(c,'ВСЕ ХОТЯТ',540,1010,{font:'900 92px Mont',fill:'#ffffff',ls:6});c.restore();}

/* ===================================================================================
   СТИЛЬ «ВИП» — люди nightB (gv11.js): плоские тона, жёсткие тени, тонкий контур, один свет
   =================================================================================== */
const C1A={};
// голова без волос — общая; волосы — функциями
const C1HEAD=['M',-3,.4,'L',3,.4,'C',5.2,.2,7.2,-1.6,8.2,-3.8,'C',9.2,-6,9.6,-8.4,9.7,-10.8,'C',9.9,-13.6,9.7,-15.8,9.3,-17.8,'C',8.6,-23,4.9,-25.4,.2,-25.4,'C',-4.6,-25.4,-8.4,-23,-9.1,-17.8,'C',-9.5,-15.8,-9.7,-13.6,-9.5,-10.8,'C',-9.4,-8.4,-9,-6,-8,-3.8,'C',-7,-1.6,-5.2,.2,-3,.4,'Z'];
const c1hair=(col,sh,kind)=>(cc,SS)=>{let hp;
  if(kind==='short')hp=['M',-9.4,-12.6,'C',-9.9,-17,-9.5,-21.6,-6.8,-24.2,'C',-4.6,-26.6,-1,-27.4,2.4,-27,'C',6.2,-26.6,9,-24.4,9.5,-20.6,'C',9.9,-17.6,9.6,-15,9.2,-12.6,'C',8.6,-15.2,8,-17.4,6.8,-18.6,'C',4.6,-20.2,1,-20.6,-2.4,-20.2,'C',-5.4,-19.8,-7.6,-18.6,-8.4,-15.8,'Z'];
  else if(kind==='part')hp=['M',-9.5,-12,'C',-10.2,-17.6,-9.6,-22.4,-6.6,-24.8,'C',-4,-27,-.4,-27.6,3.2,-27.2,'C',7.2,-26.6,9.8,-24,9.9,-20.2,'C',10,-17.4,9.6,-14.8,9.3,-12.4,'C',8.8,-15.4,8.2,-17.6,7,-18.8,'C',5.2,-20.6,2.6,-21.6,-1.6,-21.4,'C',-.2,-22.8,-3.6,-21.8,-5.6,-20.4,'C',-7.4,-18.8,-8.4,-16.4,-9.5,-12,'Z'];
  else if(kind==='grey')hp=['M',-9.6,-11.4,'C',-10,-15.4,-9.6,-19.2,-8,-21.4,'C',-7.4,-19.8,-7.6,-17.4,-8.6,-15.2,'C',-8.4,-14,-8.6,-12.6,-8.8,-11.2,'Z','M',9.6,-11.4,'C',10,-15.4,9.6,-19.2,8,-21.4,'C',7.4,-19.8,7.6,-17.4,8.6,-15.2,'C',8.4,-14,8.6,-12.6,8.8,-11.2,'Z','M',-6.8,-23.4,'C',-3.6,-26,3.8,-26,7,-23.2,'C',3.6,-24.6,-3.6,-24.8,-6.8,-23.4,'Z'];
  gP(cc,hp);cc.fillStyle=col;cc.fill();gIn(cc,hp,()=>{cc.fillStyle=sh;gP(cc,['M',2,-30,'L',12,-30,'L',12,-8,'L',8,-11,'C',8.6,-18,7,-23,2.6,-26,'Z']);cc.fill();});
  gP(cc,hp);gInk(cc,SS,null,.8);};
// человек по грудь: пиджак/рубашка/галстук, голова nightB
function c1personA(c,S,P){const F=P.F,ty=P.ty,jk=P.jk,sh=P.shirt,shS=P.shirtS;
  c.save();c.scale(P.wide||1,1);gTorsoN(c,S,{...P,cx:0},jk);c.restore();
  if(jk.open!==false){const vee=['M',-7.4,4.6,'L',-1,26,'L',5.4,4.6,'Z'];gP(c,vee);gInk(c,S,sh,.8);gIn(c,vee,()=>{c.fillStyle=shS;gP(c,['M',-.4,4,'L',8,4,'L',8,30,'L',-1,30,'Z']);c.fill();});
    if(P.tie){const tie=['M',-2.5,10.6,'L',.5,10.6,'L',1.2,25,'L',-1.1,28.2,'L',-3.4,25,'Z'],knot=['M',-3.2,7.2,'L',1.1,7.2,'L',.5,10.8,'L',-2.5,10.8,'Z'];gP(c,tie);gInk(c,S,P.tie,.7);gP(c,knot);gInk(c,S,P.tie,.7);}
    const lapL=['M',-7.4,4.8,'L',-12.2,14,'L',-9.4,15.6,'L',-11.8,20.4,'L',-1.6,28,'Z'],lapR=['M',5.4,4.8,'L',10.2,14,'L',7.2,15.6,'L',9.8,20.4,'L',-1.2,28,'Z'];gP(c,lapL);gInk(c,S,jk.c,.8);gP(c,lapR);gInk(c,S,jk.s,.8);
    const col=['M',-7,4,'L',-4.4,9.8,'L',-1.2,6.8,'L',-5.4,2.4,'Z'],colR=['M',5,4,'L',2.4,9.8,'L',-.6,6.8,'L',3.4,2.4,'Z'];gP(c,col);gInk(c,S,sh,.7);gP(c,colR);gInk(c,S,shS,.7);}
  const neck=['M',-6,-2.8,'C',-6.2,0,-6.4,2.4,-6.6,4.2,'C',-3.6,5.6,2,5.6,4.8,4.2,'C',4.6,2.4,4.4,0,4.2,-2.8,'Z'];gP(c,neck);c.fillStyle=F.ss;c.fill();gIn(c,neck,()=>{c.fillStyle=F.sk;gP(c,['M',-8,-4,'L',-1.2,-4,'L',-1.6,8,'L',-8,8,'Z']);c.fill();});gP(c,neck);gInk(c,S,null,.8);
  c.save();c.translate(-.6,2);c.rotate(P.tilt||0);c.translate(0,-2);
  gHeadN(c,S,{F,head:P.head||C1HEAD,dx:P.dx||0,open:P.open??.46,low:.42,look:P.look||0,ey:-11.5,by:-14.8,bw:P.bw||.8,brow:P.brow||'#3b2d2a',browUp:P.browUp,mouth:P.mouth||'flat',hair:P.hair,stub:P.stub,bald:P.bald,lines:P.lines,age:P.age??.6,furrow:P.furrow,rimDx:-1.1,rim2:F.rim,rim2dx:1,iris:P.iris||'#3a2c28'});
  if(P.glasses){[-1,1].forEach(k=>{c.beginPath();c.roundRect(k*3.6-2.6,-13.1,5.2,3.4,1.2);c.lineWidth=.55;c.strokeStyle='#14161c';c.stroke();});c.beginPath();c.moveTo(-1,-11.6);c.lineTo(1,-11.6);c.stroke();}
  c.restore();}
function c1armsA(c,S,P){const F=P.F,ty=P.ty,jk=P.jk;
  gTube(c,S,[[-21,ty+.6],[-15,ty+6.4],[-7.6,ty+10.6]],[10,8.8,7.2],jk.c,{shade:rgba(jk.s,.95),side:-1,k:.36,cap0:true,cast:1,rim:[F.rim,.7,.4,.6]});
  gHand(c,S,-8.4,ty+10.6,.12,15,7.6,F.sk,F.ss,{curl:.2,cast:1});
  gTube(c,S,[[21,ty+.6],[15,ty+6],[7.4,ty+9.6]],[10,8.8,7.2],jk.c,{shade:jk.s,side:1,k:.5,cap0:true,cast:1,rim:[F.rim,-.7,.4,.7]});
  gHand(c,S,8,ty+9.4,Math.PI-.16,15,7.6,F.sk,F.ss,{curl:.35,flip:true,cast:1});}
function c1blink(t,ph){const x=(t+ph)%3.3;return x<.13?.08:1;}
const C1FD={sk:'#d4ae9c',ss:'#8a6a6c',sd:'#5a4550',rim:'#f2f6ff'},C1FN={sk:'#c4a395',ss:'#785f6e',sd:'#4f404d',rim:'#dcecff'};
// бумага с текстом в перспективе (лист на столе)
function c1sheet(c,cam,cx,cz,y,w,h,ang,lit){const ca=Math.cos(ang),sa=Math.sin(ang),pt=(u,v)=>cam.P(cx+u*ca-v*sa,y,cz+u*sa+v*ca);
  const q=[pt(-w/2,-h/2),pt(w/2,-h/2),pt(w/2,h/2),pt(-w/2,h/2)];c.save();c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=10;c.shadowOffsetY=6;PP(c,q);c.fillStyle=lit||'#eef0ec';c.fill();c.restore();
  PP(c,q);c.strokeStyle='#1a1d24';c.lineWidth=1.4;c.stroke();
  for(let i=0;i<7;i++){const a=pt(-w*.38,-h*.36+i*h*.1),b=pt(w*(i===0?.1:.36),-h*.36+i*h*.1);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.strokeStyle=i===0?'#2a2f3a':'#8f949c';c.lineWidth=i===0?2.4:1.4;c.stroke();}}

// город Москва-Сити силуэтами: hy — горизонт на экране; day — утро в дымке, иначе вечер
const C1TW=[[118,74,430,'oko'],[214,96,600,'fed'],[318,64,300,'evo'],[420,84,400,'merc'],[532,72,250,'caps'],[640,60,340,'emp'],[748,82,500,'fed'],[862,66,290,'box'],[960,70,380,'oko']];
function c1city(c,hy,day,seed){
  c.fillStyle=LG(c,0,hy-1000,0,hy+40,day?[[0,'#7f95ab'],[.7,'#aebcc8'],[1,'#c2c9cc']]:[[0,'#16203c'],[.55,'#2e2c4e'],[.85,'#8a5446'],[1,'#c97a4a']]);c.fillRect(0,0,W,H);
  // дальний город — низкая полоса у горизонта
  const r=rng(seed||7);c.fillStyle=day?'#a3afb9':'#1b2034';let x=-20;while(x<W){const w=30+r()*60,h=20+r()*60;c.fillRect(x,hy-h,w,H);x+=w-6;}
  if(!day){for(let i=0;i<220;i++){c.fillStyle=`rgba(255,${180+r()*50|0},110,${.5+r()*.4})`;c.fillRect(r()*W,hy-r()*70,2.5,2.5);}}
  for(const [cx,w,ht,f] of C1TW){const x0=cx-w/2,x1=cx+w/2,top=hy-ht,base=H,lit=day?'#91a3b4':'#151d31',sh=day?'#7a8c9e':'#0e1424',ed=day?'#a8b7c4':'#2a3550';
    let poly;
    if(f==='fed')poly=[[x0,base],[x0,top+40],[x0+w*.35,top],[x1,top+120],[x1,base]];
    else if(f==='merc')poly=[[x0,base],[x0,top+56],[x0+w*.24,top+22],[cx,top],[x1-w*.24,top+26],[x1,top+62],[x1,base]];
    else if(f==='oko')poly=[[x0,base],[x0,top+30],[x0+w*.2,top+30],[x0+w*.2,top+10],[x1-w*.2,top+10],[x1-w*.2,top],[x1,top],[x1,base]];
    else if(f==='emp')poly=[[x0,base],[x0,top+18],[cx,top],[x1,top+18],[x1,base]];
    else poly=[[x0,base],[x0,top],[x1,top],[x1,base]];
    c.beginPath();poly.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle=f==='merc'?(day?'#a3988c':'#2a1f1a'):lit;c.fill();
    c.save();c.clip();c.fillStyle=f==='merc'?(day?'#8c8174':'#1c1512'):sh;c.fillRect(cx+w*.12,0,w,H);
    if(f==='caps'){for(let k=0;k<9;k++){const y=top+k*44;c.fillStyle=k%2?sh:ed;c.fillRect(x0+(k%2?10:-6),y,w,40);}}
    else if(f==='evo'){c.strokeStyle=ed;c.lineWidth=5;for(let k=-2;k<14;k++){c.beginPath();c.moveTo(x0,top+k*46);c.lineTo(x1,top+k*46+26);c.stroke();}}
    else{c.fillStyle=ed;for(let k=1;k<5;k++)c.fillRect(x0+w*k/5-1,top,2,H);}
    if(!day){const rr=rng(cx);for(let k=0;k<70;k++){c.fillStyle=`rgba(255,${190+rr()*40|0},120,${.55+rr()*.4})`;c.fillRect(x0+rr()*w,top+rr()*(hy+300-top),3,3);}}
    c.restore();
    c.beginPath();poly.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.strokeStyle=day?'#7c8d9c':'#0a0e18';c.lineWidth=2;c.stroke();
    if(f==='fed'){c.strokeStyle=day?'#7c8d9c':'#3a4a6a';c.lineWidth=3;c.beginPath();c.moveTo(x0+w*.35,top);c.lineTo(x0+w*.35,top-70);c.stroke();}}
  // дымка внизу — ближе к нам город темнее
  c.fillStyle=day?'rgba(150,165,180,.25)':'rgba(10,14,28,.35)';c.fillRect(0,hy+40,W,H);}
// человек на стуле + его стул; draw — к точке подбородка
function c1chair(c,cam,x,z,col){const q=pj(cam,[[x-22,-138,z+14],[x+22,-138,z+14],[x+24,-80,z+14],[x-24,-80,z+14]]);if(!q)return;
  c.beginPath();c.moveTo(q[0][0],q[0][1]+30);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+30,q[0][1]);c.lineTo(q[1][0]-30,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+30);c.lineTo(q[2][0],q[2][1]);c.lineTo(q[3][0],q[3][1]);c.closePath();
  c.fillStyle=col||'#22262d';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2.4;c.stroke();
  c.fillStyle='rgba(255,255,255,.07)';c.fillRect(q[0][0]+10,q[0][1]+14,(q[1][0]-q[0][0])*.18,(q[3][1]-q[0][1])*.8);}

// 1. Переговорная: трое по ту сторону стола смотрят на тебя и двигают к тебе бумаги; за спиной Сити
C1A.meet=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},cam=C3([0,-118,0],[0,-109,200],1300,0),TY=-74,ZW=330;
  const hy=cam.P(0,-118,100000)[1];
  // стена-витраж: город за стеклом
  const wall=pj(cam,[[-360,-300,ZW],[360,-300,ZW],[360,-12,ZW],[-360,-12,ZW]]);
  c.fillStyle='#55606c';c.fillRect(0,0,W,H);
  c.save();PP(c,wall);c.clip();c1city(c,hy,true,5);c.restore();
  for(let x=-345;x<=345;x+=75){const q=pj(cam,[[x-3,-300,ZW],[x+3,-300,ZW],[x+3,-12,ZW],[x-3,-12,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();}
  [[-300,-292],[-58,-50],[-20,-12]].forEach(([y0,y1])=>{const q=pj(cam,[[-360,y0,ZW],[360,y0,ZW],[360,y1,ZW],[-360,y1,ZW]]);PP(c,q);c.fillStyle='#2b3038';c.fill();});
  // потолок с полосами света
  {const q=pj(cam,[[-360,-300,20],[360,-300,20],[360,-300,ZW],[-360,-300,ZW]]);PP(c,q);c.fillStyle='#6c7682';c.fill();
    [90,170,250].forEach(z=>{const a=cam.P(-110,-299,z),b=cam.P(110,-299,z);c.strokeStyle='#dfe6ec';c.lineWidth=Math.max(3,5*a[3]/4);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();});}
  const P3=(x,y,z)=>cam.P(x,y,z),EDGE=122,tyOf=p=>{const f=cam.P(0,TY,EDGE);return(f[1]-p[1])/p[3];};
  const PC=[0,-113,152],PL=[-47,-110,136],PR=[49,-111,140];
  c1chair(c,cam,PC[0],PC[2],'#1d2026');c1chair(c,cam,PR[0],PR[2]);c1chair(c,cam,PL[0],PL[2]);
  const C=P3(...PC),L=P3(...PL),R=P3(...PR);
  const draw=(p,fn,P)=>{c.save();c.translate(p[0],p[1]);c.scale(p[3],p[3]);fn(c,{...S,s:p[3]},P);c.restore();};
  const FC={sk:'#d6ab97',ss:'#8c6a68',sd:'#5c4548',rim:'#eef4ff'},FL={sk:'#d9b19c',ss:'#8f6d6b',sd:'#5e4749',rim:'#eef4ff'},FR={sk:'#dcb6a0',ss:'#93716d',sd:'#61494b',rim:'#eef4ff'};
  const QC={F:FC,ty:tyOf(C),open:.42*c1blink(t,.4),jk:{c:'#23272f',s:'#15181d',d:'#0c0e12'},shirt:'#e9edf2',shirtS:'#9aa3b1',tie:'#6a1f28',hair:c1hair('#a9adb3','#72767e','grey'),bald:1,age:.95,lines:1,furrow:1,wide:1.08,mouth:'flat'};
  const QL={F:FL,ty:tyOf(L),open:.46*c1blink(t,1.7),jk:{c:'#3a3f4a',s:'#23272f',d:'#15181d'},shirt:'#e6ebf1',shirtS:'#98a1af',tie:'#26324c',hair:c1hair('#2a2220','#160f0d','short'),glasses:1,dx:.9,look:.22,mouth:'smirk'};
  const QR={F:FR,ty:tyOf(R),open:.46*c1blink(t,2.6),jk:{c:'#2b3446',s:'#191f2b',d:'#0f131a'},shirt:'#d4e0ee',shirtS:'#8696ad',tie:null,hair:c1hair('#5a4030','#3a2a20','part'),dx:-.9,look:-.22,mouth:'flat',browUp:1,age:.35};
  draw(C,c1personA,QC);draw(R,c1personA,QR);draw(L,c1personA,QL);
  // стол: тёмный орех, в нём отражаются окна
  const top=pj(cam,[[-150,TY,22],[150,TY,22],[150,TY,EDGE+2],[-150,TY,EDGE+2]]);PP(c,top);c.fillStyle='#35261d';c.fill();
  c.save();PP(c,top);c.clip();c.fillStyle=LG(c,0,top[2][1],0,H,[[0,'rgba(120,140,160,.22)'],[1,'rgba(0,0,0,0)']]);c.fillRect(0,0,W,H);
    [-130,-55,20,95].forEach(x=>{const q=pj(cam,[[x,TY,EDGE+2],[x+40,TY,EDGE+2],[x+52,TY,30],[x+12,TY,30]]);if(q){PP(c,q);c.fillStyle='rgba(190,205,220,.09)';c.fill();}});c.restore();
  {const e=pj(cam,[[-150,TY,EDGE+2],[150,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  // бумаги ползут к тебе из-под рук
  const k=c1io(c1cl((t-1.5)/2.8));
  c1sheet(c,cam,-30+10*k,112-58*k,TY-.2,21,29.7,.32-.22*k);c1sheet(c,cam,30-10*k,114-62*k,TY-.2,21,29.7,-.3+.2*k);c1sheet(c,cam,0,118-70*k,TY-.2,21,29.7,.04);
  draw(C,c1armsA,QC);draw(R,c1armsA,QR);draw(L,c1armsA,QL);
  // веки: открываешь глаза
  const op=c1out(c1cl((t-.9)/.6));if(op<1){const hcl=H/2*(1-op);c.fillStyle='#05070b';c.beginPath();c.moveTo(0,0);c.lineTo(W,0);c.lineTo(W,hcl);c.quadraticCurveTo(W/2,hcl+90*(1-op),0,hcl);c.fill();
    c.beginPath();c.moveTo(0,H);c.lineTo(W,H);c.lineTo(W,H-hcl);c.quadraticCurveTo(W/2,H-hcl-90*(1-op),0,H-hcl);c.fill();}
};
// 2. Шеф: по грудь за столом, на столе макет «Рая миллионеров»; за спиной вечерняя Москва; один свет — зелёная лампа
C1A.boss=(c,t,u)=>{const S={ol:'#0c0f17',lw:2.3,flat:true},cam=C3([0,-118,0],[0,-107,200],1480,0),TY=-76,ZW=330;
  // стена: панели тёмного ореха
  c.fillStyle='#2a1a11';c.fillRect(0,0,W,H);
  for(let x=-330;x<330;x+=44){const q=pj(cam,[[x,-320,ZW],[x+44,-320,ZW],[x+44,0,ZW],[x,0,ZW]]);PP(c,q);c.fillStyle=(Math.round(x/44)%2)?'#331f13':'#2d1b10';c.fill();c.strokeStyle='#170d07';c.lineWidth=2;c.stroke();}
  // окно за спиной: вечерний город
  const wq=pj(cam,[[-92,-262,ZW-2],[92,-262,ZW-2],[92,-104,ZW-2],[-92,-104,ZW-2]]),hy=cam.P(0,-150,100000)[1];
  c.save();PP(c,wq);c.clip();c1city(c,hy+40,false,11);c.restore();
  PP(c,wq);c.strokeStyle='#120a06';c.lineWidth=12;c.stroke();{const m=pj(cam,[[0,-262,ZW-2],[0,-104,ZW-2]]);c.beginPath();c.moveTo(m[0][0],m[0][1]);c.lineTo(m[1][0],m[1][1]);c.lineWidth=8;c.stroke();}
  // кресло
  {const q=pj(cam,[[-27,-160,182],[27,-160,182],[29,-84,182],[-29,-84,182]]);c.beginPath();c.moveTo(q[0][0],q[0][1]+40);c.quadraticCurveTo(q[0][0],q[0][1],q[0][0]+40,q[0][1]);c.lineTo(q[1][0]-40,q[1][1]);c.quadraticCurveTo(q[1][0],q[1][1],q[1][0],q[1][1]+40);c.lineTo(q[2][0],q[2][1]);c.lineTo(q[3][0],q[3][1]);c.closePath();
    c.fillStyle='#24170f';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();c.save();c.clip();c.fillStyle='rgba(255,200,150,.06)';c.fillRect(q[0][0],q[0][1],(q[1][0]-q[0][0])*.22,H);for(let j=0;j<3;j++)for(let i=1;i<4;i++){const a=[q[0][0]+(q[1][0]-q[0][0])*(i+(j%2)*.5-.25)/4,q[0][1]+50+j*70];c.fillStyle='#140c07';c.beginPath();c.arc(a[0],a[1],4.5,0,TAU);c.fill();}c.restore();}
  const EDGE=150,B=cam.P(0,-117,168),tyB=(()=>{const f=cam.P(0,TY,EDGE);return(f[1]-B[1])/B[3];})();
  const FB={sk:'#d9a993',ss:'#8a5f58',sd:'#5a3c3a',rim:'#ffd2a6'};
  const PB={F:FB,ty:tyB,jk:{c:'#1e222b',s:'#111419',d:'#0a0b0e'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#6a1a22',hair:c1hair('#c9c9cc','#8d8f95','grey'),bald:1,age:1,lines:1,furrow:1,wide:1.12,mouth:'flat',open:.4*c1blink(t,1.1),look:0};
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);c1personA(c,{...S,s:B[3]},PB);c.restore();
  // стол
  const top=pj(cam,[[-140,TY,30],[140,TY,30],[140,TY,EDGE+2],[-140,TY,EDGE+2]]);PP(c,top);c.fillStyle='#3d2619';c.fill();
  c.save();PP(c,top);c.clip();for(let i=0;i<9;i++){const q=pj(cam,[[-140,TY,30+i*14],[140,TY,30+i*14],[140,TY,37+i*14],[-140,TY,37+i*14]]);PP(c,q);c.fillStyle=i%2?'rgba(0,0,0,.08)':'rgba(255,200,150,.03)';c.fill();}c.restore();
  {const e=pj(cam,[[-140,TY,EDGE+2],[140,TY,EDGE+2]]);c.beginPath();c.moveTo(e[0][0],e[0][1]);c.lineTo(e[1][0],e[1][1]);c.strokeStyle='#0c0f17';c.lineWidth=2.6;c.stroke();}
  c.save();c.translate(B[0],B[1]);c.scale(B[3],B[3]);c1armsA(c,{...S,s:B[3]},PB);c.restore();
  // зелёная лампа слева — единственный тёплый свет
  {const b=cam.P(-40,TY,120),k=b[3],sh=cam.P(-40,TY-30,120);
    c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sh[0],b[1],0,520,[[0,'rgba(255,190,120,.30)'],[.5,'rgba(255,170,100,.08)'],[1,'rgba(255,170,100,0)']]);c.fillRect(0,0,W,H);c.restore();
    c.fillStyle='#b08a3a';c.fillRect(b[0]-2*k,sh[1],4*k,b[1]-sh[1]);c.fillStyle='#6b5222';c.beginPath();c.ellipse(b[0],b[1],10*k,3*k,0,0,TAU);c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2;c.stroke();
    c.beginPath();c.moveTo(sh[0]-22*k,sh[1]+6*k);c.quadraticCurveTo(sh[0],sh[1]-10*k,sh[0]+22*k,sh[1]+6*k);c.closePath();c.fillStyle='#1d5a3a';c.fill();c.stroke();
    c.fillStyle='rgba(255,236,190,.9)';c.beginPath();c.ellipse(sh[0],sh[1]+6*k,20*k,2.4*k,0,0,TAU);c.fill();}
  // флажок справа
  {const a=cam.P(42,TY,124),b=cam.P(42,TY-30,124),k=a[3];c.strokeStyle='#c9b27a';c.lineWidth=2.4;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
    const fw=14*k,fh=3*k;['#f4f4f4','#2a59b8','#d52b1e'].forEach((col,i)=>{c.fillStyle=col;c.fillRect(b[0],b[1]+i*fh,fw,fh);});c.strokeStyle='#0c0f17';c.lineWidth=1.6;c.strokeRect(b[0],b[1],fw,3*fh);
    c.fillStyle='#2a1d12';c.beginPath();c.ellipse(a[0],a[1],5*k,1.6*k,0,0,TAU);c.fill();}
  // макет посёлка на столе
  const MZ0=78,MZ1=112,MX=32,MY=TY-1.2;
  {const q=pj(cam,[[-MX,MY,MZ0],[MX,MY,MZ0],[MX,MY,MZ1],[-MX,MY,MZ1]]);PP(c,q);c.fillStyle='#55703a';c.fill();c.strokeStyle='#0c0f17';c.lineWidth=2;c.stroke();
    const fr=pj(cam,[[-MX,MY,MZ0],[MX,MY,MZ0],[MX,TY,MZ0],[-MX,TY,MZ0]]);PP(c,fr);c.fillStyle='#e8e2d0';c.fill();c.stroke();
    const rd=pj(cam,[[-MX,MY-.05,94],[MX,MY-.05,94],[MX,MY-.05,98],[-MX,MY-.05,98]]);PP(c,rd);c.fillStyle='#8f8a7e';c.fill();
    const pd=[];for(let i=0;i<24;i++){const a=i/24*TAU;pd.push(cam.P(20+Math.cos(a)*7,MY-.06,104+Math.sin(a)*4));}PP(c,pd);c.fillStyle='#5f86a6';c.fill();}
  const house=(x,z,s)=>{const w=4.4*s,h=2.8*s,d=3.6*s,y0=MY;const fr=pj(cam,[[x-w/2,y0,z],[x+w/2,y0,z],[x+w/2,y0-h,z],[x-w/2,y0-h,z]]),sd=pj(cam,[[x+w/2,y0,z],[x+w/2,y0,z+d],[x+w/2,y0-h,z+d],[x+w/2,y0-h,z]]),
      rf=pj(cam,[[x-w/2-.3,y0-h,z-.2],[x+w/2+.3,y0-h,z-.2],[x+w/2+.3,y0-h-1.8*s,z+d/2],[x-w/2-.3,y0-h-1.8*s,z+d/2]]),ga=pj(cam,[[x+w/2,y0-h,z],[x+w/2,y0-h,z+d],[x+w/2,y0-h-1.8*s,z+d/2]]);
    c.lineWidth=1.2;c.strokeStyle='#0c0f17';PP(c,sd);c.fillStyle='#bdb5a6';c.fill();c.stroke();PP(c,ga);c.fill();c.stroke();PP(c,fr);c.fillStyle='#f2ede2';c.fill();c.stroke();PP(c,rf);c.fillStyle='#a44a34';c.fill();c.stroke();
    const wn=pj(cam,[[x-.4*s,y0-.9*s,z-.05],[x+.4*s,y0-.9*s,z-.05],[x+.4*s,y0-1.7*s,z-.05],[x-.4*s,y0-1.7*s,z-.05]]);PP(c,wn);c.fillStyle='#e2a64a';c.fill();};
  [[-24,104],[-12,105],[0,104],[12,105],[24,104],[-24,84],[-10,85],[6,84],[22,85]].sort((a,b)=>b[1]-a[1]).forEach(([x,z])=>house(x,z,1));
  for(let i=0;i<14;i++){const x=-30+i*4.6,z=i%2?90:80,p=cam.P(x,MY-1.2,z),k=p[3];c.fillStyle='#2f5a24';c.beginPath();c.arc(p[0],p[1],1.4*k,0,TAU);c.fill();c.strokeStyle='#0c0f17';c.lineWidth=1;c.stroke();}
  {const p=cam.P(0,TY-3,72),k=p[3],w=36*k,h=6*k;c.fillStyle='#f6f1e4';c.fillRect(p[0]-w/2,p[1]-h/2,w,h);c.strokeStyle='#0c0f17';c.lineWidth=1.8;c.strokeRect(p[0]-w/2,p[1]-h/2,w,h);
    txt(c,'«РАЙ МИЛЛИОНЕРОВ»',p[0],p[1]+1,{font:`800 ${Math.round(3.4*k)}px Man`,fill:'#2a1a12',ls:1});}
};
// контур предметов: в «плоском» стиле его нет
const C1OL=C1S==='flat'?null:'#0c0f17';
function c1ink(c,w){if(!C1OL)return;c.lineWidth=w||2.5;c.strokeStyle=C1OL;c.lineJoin='round';c.stroke();}
// 3. Договор — плоский лист на столе сверху: крупный заголовок, подпись идёт, печать; свет лампы слева сверху, тени жёсткие вправо-вниз
const C1DA=-.05,C1SIG=[[110,1066],[128,1026],[146,1072],[166,1018],[188,1068],[214,1044],[244,1056],[268,1014],[286,1066],[328,1042],[372,1056],[430,1036]];
function c1pen(c,x,y,ang,L){c.save();c.translate(x,y);c.rotate(ang);
  c.fillStyle='rgba(10,6,3,.45)';c.beginPath();c.moveTo(18,22);c.lineTo(78,4+22);c.lineTo(L+18,4+22);c.lineTo(L+18,-14+22);c.lineTo(78,-14+22);c.closePath();c.fill();
  c.beginPath();c.moveTo(0,0);c.lineTo(62,-15);c.lineTo(62,15);c.closePath();c.fillStyle='#d8c07a';c.fill();c1ink(c,2);
  c.beginPath();c.moveTo(0,0);c.lineTo(24,-5);c.lineTo(24,5);c.closePath();c.fillStyle='#3a2f18';c.fill();
  c.beginPath();c.roundRect(62,-17,L-62,34,[4,17,17,4]);c.fillStyle='#16181e';c.fill();c1ink(c,2.2);
  c.fillStyle='#454b58';c.fillRect(70,-13,L-90,7);c.fillStyle='#c9b27a';c.fillRect(62,-17,18,34);c1ink(c,1.6);
  c.beginPath();c.roundRect(L-170,-24,130,12,4);c.fillStyle='#c9b27a';c.fill();c1ink(c,1.6);c.restore();}
function c1cup(c,x,y,r){c.fillStyle='rgba(10,6,3,.45)';c.beginPath();c.arc(x+20,y+24,r*1.5,0,TAU);c.fill();
  c.beginPath();c.arc(x,y,r*1.5,0,TAU);c.fillStyle='#e6e1d6';c.fill();c1ink(c,2.4);c.beginPath();c.arc(x,y,r*1.18,0,TAU);c.fillStyle='#d6d0c3';c.fill();
  c.beginPath();c.roundRect(x+r*.9,y-r*.2,r*.75,r*.4,r*.2);c.fillStyle='#ece8df';c.fill();c1ink(c,2);
  c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle='#efebe3';c.fill();c1ink(c,2.4);c.beginPath();c.arc(x,y,r*.8,0,TAU);c.fillStyle='#3a2414';c.fill();
  c.fillStyle='#6b4428';c.beginPath();c.ellipse(x-r*.2,y-r*.25,r*.42,r*.22,-.5,0,TAU);c.fill();c.fillStyle='rgba(255,240,220,.55)';c.beginPath();c.ellipse(x-r*.32,y-r*.36,r*.18,r*.07,-.5,0,TAU);c.fill();}
function c1docScene(c,cx,cy,z,fx,fy,sig,stk){c.save();c.translate(cx,cy);c.scale(z,z);c.rotate(C1DA);c.translate(-fx,-fy);
  for(let i=-6;i<14;i++){const y=i*190;c.fillStyle=i%2?'#3b2519':'#342012';c.fillRect(-1700,y,4400,190);c.fillStyle='#1f120a';c.fillRect(-1700,y,4400,4);
    const r=rng(i+40);c.strokeStyle='rgba(255,210,170,.05)';c.lineWidth=3;for(let k=0;k<3;k++){const yy=y+30+r()*130;c.beginPath();c.moveTo(-1700,yy);c.bezierCurveTo(-400,yy+r()*30-15,900,yy+r()*30-15,2700,yy);c.stroke();}}
  c1cup(c,-70,40,82);
  c.fillStyle='rgba(10,6,3,.55)';c.fillRect(24,28,860,1216);
  c.beginPath();c.rect(0,0,860,1216);c.fillStyle=LG(c,0,0,860,1216,[[0,'#f3eee3'],[1,'#ded6c6']]);c.fill();c1ink(c,2.6);
  const T=(s,x,y,f,col,o)=>txt(c,s,x,y,{font:f,fill:col||'#1d2433',align:'left',...(o||{})});
  T('МЕГАПОЛИС',70,112,'800 40px Man','#1d2433',{ls:8});c.fillStyle='#b9312a';c.fillRect(70,136,720,4);
  T('Банк «Мегаполис» · Москва',70,178,'600 22px Man','#6b6f78');txt(c,'14 апреля 2012 г.',790,178,{font:'600 22px Man',fill:'#6b6f78',align:'right'});
  T('КРЕДИТНЫЙ ДОГОВОР',70,262,'800 46px Man');T('№ 4471/12',70,316,'700 30px Man','#3a4050');
  T('1. Предмет договора',70,398,'800 26px Man');T('Кредит на строительство коттеджного',70,444,'600 27px Man','#2a2f3a');T('посёлка «Рай миллионеров»',70,482,'600 27px Man','#2a2f3a');
  const bars=(y,n)=>{for(let i=0;i<n;i++){c.fillStyle='#b9b4aa';c.fillRect(70,y+i*30,i===n-1?420:720,9);}};
  bars(522,2);T('2. Сумма и срок',70,616,'800 26px Man');bars(650,3);T('3. Обеспечение',70,770,'800 26px Man');bars(804,3);
  T('Кредитный инспектор:',70,972,'700 25px Man');c.fillStyle='#2a2f3a';c.fillRect(70,1086,380,3);T('М. Андреев',70,1118,'600 22px Man','#6b6f78');
  T('Заёмщик:',500,972,'700 25px Man');c.fillStyle='#2a2f3a';c.fillRect(500,1086,290,3);
  c.strokeStyle='#1d2a6b';c.lineWidth=4;c.lineCap='round';c.beginPath();c.moveTo(520,1070);c.bezierCurveTo(560,1010,580,1090,620,1046);c.bezierCurveTo(650,1016,690,1080,760,1040);c.stroke();
  // подпись
  const n=sig*(C1SIG.length-1),ni=Math.floor(n),fr=n-ni;c.strokeStyle='#14246b';c.lineWidth=5.5;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(...C1SIG[0]);
  for(let i=1;i<=Math.min(ni,C1SIG.length-1);i++){const a=C1SIG[i-1],b=C1SIG[i];c.quadraticCurveTo((a[0]+b[0])/2+6,(a[1]+b[1])/2-10,b[0],b[1]);}
  let tip=C1SIG[Math.min(ni,C1SIG.length-1)];if(ni<C1SIG.length-1&&fr>0){const a=C1SIG[ni],b=C1SIG[ni+1];tip=[a[0]+(b[0]-a[0])*fr,a[1]+(b[1]-a[1])*fr];c.lineTo(tip[0],tip[1]);}
  if(sig>0)c.stroke();
  // печать банка — с ударом
  if(stk>0){const s=1+.35*(1-c1out(stk));c.save();c.translate(640,1030);c.rotate(-.18);c.scale(s,s);c.globalAlpha=Math.min(1,stk*3)*.8;c.strokeStyle='#6a2f8a';c.lineWidth=7;c.beginPath();c.arc(0,0,104,0,TAU);c.stroke();c.lineWidth=2.5;c.beginPath();c.arc(0,0,86,0,TAU);c.stroke();
    txt(c,'МЕГАПОЛИС',0,-6,{font:'800 28px Man',fill:'#6a2f8a',ls:3});txt(c,'для документов',0,28,{font:'600 17px Man',fill:'#6a2f8a'});c.restore();}
  c1pen(c,tip[0],tip[1],.62,620);
  c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,180,260,0,1500,[[0,'rgba(255,205,150,.20)'],[.45,'rgba(255,190,130,.06)'],[1,'rgba(255,190,130,0)']]);c.fillRect(0,0,W,H);c.restore();}
C1A.doc=(c,t,u)=>{c1docScene(c,540,790,1.02,430,608,c1cl(u*1.25),c1cl((t-10.05)/.25));};
C1A.doc2=(c,t,u)=>{c1docScene(c,540,820,1.9,270,1050,c1cl(u*1.6),c1cl((t-23.65)/.25));};
// 4/6. Вип — принятый кадр; рисуем один раз в двойном разрешении и наезжаем на Мишу или Вадима
let C1VIP=null;
function c1nofin(fn){const keep=window.fin10;window.fin10=()=>{};try{fn();}finally{window.fin10=keep;}}
function c1vip(){if(C1VIP)return C1VIP;const cv=mk(W*2,H*2),x=cv.getContext('2d');x.scale(2,2);c1nofin(()=>GV11.night(x,0));C1VIP=cv;return cv;}
function c1crop(c,cv,cx,cy,z){const sw=W/z,sh=H/z;c.drawImage(cv,(cx-sw/2)*2,(cy-sh/2)*2,sw*2,sh*2,0,0,W,H);}
function lp1(a,b,k){return a+(b-a)*k;}
C1A.misha=(c,t,u)=>{const z=1.18+.12*c1io(u);c1crop(c,c1vip(),lp1(470,330,c1io(u)),lp1(1080,1050,u),z);};
C1A.vadim=(c,t,u)=>{const z=1.18+.12*c1io(u);c1crop(c,c1vip(),lp1(610,760,c1io(u)),lp1(1080,1030,u),z);};
// 5. Касса сверху: пустые отсеки, зажимы, пустая банковская лента, одна монета; холодный свет сверху
C1A.till=(c,t,u)=>{c.fillStyle='#0b0e13';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,980,0,980,[[0,'rgba(160,190,235,.16)'],[1,'rgba(160,190,235,0)']]);c.fillRect(0,0,W,H);c.restore();
  const X0=80,X1=1000,Y0=500,Y1=1680;c.fillStyle='rgba(0,0,0,.6)';c.beginPath();c.roundRect(X0+20,Y0+24,X1-X0,Y1-Y0,28);c.fill();
  c.beginPath();c.roundRect(X0,Y0,X1-X0,Y1-Y0,28);c.fillStyle='#2c3139';c.fill();c1ink(c,3);
  const cw=(X1-X0-60-4*16)/5;
  for(let i=0;i<5;i++){const x=X0+30+i*(cw+16),y=Y0+30,h=520;c.fillStyle='#1b1f25';c.fillRect(x,y,cw,h);c.fillStyle='#111418';c.fillRect(x,y,cw,58);c.fillStyle='#14171c';c.fillRect(x,y,14,h);
    c.beginPath();c.rect(x,y,cw,h);c1ink(c,2.2);
    c.fillStyle='#7d858f';c.fillRect(x+cw/2-6,y+58,12,190);c.beginPath();c.rect(x+cw/2-6,y+58,12,190);c1ink(c,1.6);
    c.beginPath();c.roundRect(x+14,y+236,cw-28,26,8);c.fillStyle='#aeb6c0';c.fill();c1ink(c,1.8);c.fillStyle='#e2e7ec';c.fillRect(x+22,y+240,cw-44,5);}
  for(let i=0;i<4;i++){const x=X0+30+cw+16+i*(cw+16)-16;c.fillStyle='#454c57';c.fillRect(x,Y0+30,16,520);c.fillStyle='#6c7480';c.fillRect(x,Y0+30,4,520);}
  // пустая банковская лента
  c.save();c.translate(X0+30+2*(cw+16)+cw/2,Y0+430);c.rotate(.28);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-74+10,-22+12,148,44);c.beginPath();c.rect(-74,-22,148,44);c.fillStyle='#d8cfa6';c.fill();c1ink(c,1.8);
    c.fillStyle='#9b8f62';c.fillRect(-74,-6,148,4);txt(c,'$10 000',0,9,{font:'800 22px Man',fill:'#3a3424'});c.restore();
  c.fillStyle='#454c57';c.fillRect(X0+16,Y0+570,X1-X0-32,22);c.fillStyle='#6c7480';c.fillRect(X0+16,Y0+570,X1-X0-32,5);
  for(let r=0;r<2;r++)for(let i=0;i<4;i++){const x=X0+125+i*223,y=Y0+760+r*240,R=88;
    c.beginPath();c.arc(x,y,R,0,TAU);c.fillStyle='#3b414b';c.fill();c1ink(c,2.2);c.beginPath();c.arc(x,y,R-14,0,TAU);c.fillStyle='#191c22';c.fill();
    c.save();c.beginPath();c.arc(x,y,R-14,0,TAU);c.clip();c.fillStyle='#0e1013';c.beginPath();c.arc(x-18,y-22,R-14,0,TAU);c.fill();c.restore();
    c.strokeStyle='#69717d';c.lineWidth=4;c.beginPath();c.arc(x,y,R-16,.1,1.4);c.stroke();
    if(r===1&&i===1){c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.arc(x+16,y+20,40,0,TAU);c.fill();c.beginPath();c.arc(x+6,y+8,40,0,TAU);c.fillStyle='#c9a24a';c.fill();c1ink(c,2);
      c.strokeStyle='#8f7330';c.lineWidth=3;c.beginPath();c.arc(x+6,y+8,30,0,TAU);c.stroke();c.fillStyle='rgba(255,240,200,.8)';c.beginPath();c.ellipse(x-8,y-6,12,6,-.6,0,TAU);c.fill();}}
  const k=c1out(c1cl((t-14.05)/1.5)),v=Math.max(1000,Math.round(600000*k/1000)*1000),s='−'+v.toLocaleString('ru-RU').replace(/ /g,' ')+' $';
  txt(c,s,540,300,{font:'900 124px Mont',fill:'#ff3b30',sw:16,stroke:'rgba(6,8,12,.95)'});txt(c,'В КАССЕ КЛУБА',540,410,{font:'700 30px Man',fill:'#8f99a6',ls:6});};
// 8. Монтаж: чёрная карта по терминалу в баре
C1A.card=(c,t,u)=>{c.fillStyle='#120d14';c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,0,180,0,420,[[0,'rgba(255,79,160,0)'],[.5,'rgba(255,79,160,.35)'],[1,'rgba(255,79,160,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.fillStyle='#ff6fb2';c.fillRect(0,296,W,8);
  const bot=(x,y,h,w,col)=>{c.beginPath();c.moveTo(x-w/2,y);c.lineTo(x-w/2,y-h*.62);c.quadraticCurveTo(x-w/2,y-h*.74,x-w*.18,y-h*.8);c.lineTo(x-w*.18,y-h);c.lineTo(x+w*.18,y-h);c.lineTo(x+w*.18,y-h*.8);c.quadraticCurveTo(x+w/2,y-h*.74,x+w/2,y-h*.62);c.lineTo(x+w/2,y);c.closePath();
    c.fillStyle=col;c.fill();c1ink(c,2.2);c.strokeStyle='rgba(255,120,190,.75)';c.lineWidth=3;c.beginPath();c.moveTo(x-w/2+3,y-4);c.lineTo(x-w/2+3,y-h*.6);c.stroke();};
  [[560,0],[880,1]].forEach(([y,j])=>{const r=rng(j+3);let x=40;while(x<W-20){const w=46+r()*30,h=150+r()*90;bot(x+w/2,y,h,w,['#1c2b2b','#2a1a24','#23281a','#261c14'][(r()*4)|0]);x+=w+14+r()*18;}
    c.fillStyle='#1c1418';c.fillRect(0,y,W,22);c.fillStyle='#5a2a44';c.fillRect(0,y,W,4);c.beginPath();c.rect(0,y,W,22);c1ink(c,2);});
  c.fillStyle='#1a1418';c.fillRect(0,1250,W,670);c.fillStyle='rgba(255,79,160,.10)';c.fillRect(0,1262,W,40);c.fillStyle='#2c2128';c.fillRect(0,1250,W,10);
  // терминал
  const paid=t>=21.98;c.save();c.translate(540,1140);c.rotate(-.05);c.fillStyle='rgba(0,0,0,.55)';c.beginPath();c.roundRect(-150+20,-300+20,300,560,36);c.fill();
  c.beginPath();c.roundRect(-150,-300,300,560,36);c.fillStyle='#1d2027';c.fill();c1ink(c,3);
  c.beginPath();c.roundRect(-115,-262,230,160,16);c.fillStyle=paid?'#0f3a22':'#0b2a3a';c.fill();c1ink(c,2);
  if(paid){txt(c,'ОПЛАЧЕНО',0,-206,{font:'800 30px Man',fill:'#3ddc84'});c.strokeStyle='#3ddc84';c.lineWidth=8;c.lineCap='round';c.beginPath();c.moveTo(-22,-150);c.lineTo(-6,-134);c.lineTo(24,-166);c.stroke();}
  else txt(c,'ПРИЛОЖИТЕ КАРТУ',0,-182,{font:'800 22px Man',fill:'#9fd6ff'});
  for(let i=0;i<12;i++){c.beginPath();c.roundRect(-108+(i%3)*76,-70+Math.floor(i/3)*62,62,48,10);c.fillStyle='#2b2f38';c.fill();c1ink(c,1.6);}c.restore();
  if(paid){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,960,0,360,[[0,'rgba(61,220,132,.22)'],[1,'rgba(61,220,132,0)']]);c.fillRect(0,0,W,H);c.restore();}
  // карта: прилетела, коснулась, ушла
  const ka=c1out(c1cl((t-21.6)/.25)),kb=c1io(c1cl((t-21.98)/.4));const x=1250+(560-1250)*ka+(800-560)*kb,y=1550+(930-1550)*ka+(560-930)*kb,a=-.5+.42*ka+.22*kb;
  c.save();c.translate(x,y);c.rotate(a);c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.roundRect(-200+24,-125+28,400,250,22);c.fill();
  c.beginPath();c.roundRect(-200,-125,400,250,22);c.fillStyle=LG(c,-200,-125,200,125,[[0,'#1a1a1f'],[1,'#060608']]);c.fill();c1ink(c,2.6);
  c.beginPath();c.roundRect(-150,-46,66,50,8);c.fillStyle='#c9b27a';c.fill();c1ink(c,1.6);
  c.strokeStyle='#8a8d96';c.lineWidth=3;for(let i=0;i<3;i++){c.beginPath();c.arc(150,-60,10+i*9,-.7,.7);c.stroke();}
  txt(c,'BLACK',120,82,{font:'800 30px Man',fill:'#8a8d96',ls:4});c.restore();};
// 7. Переводы: телефон на стеклянном столе випа, два перевода по 300 000 $
function c1phone(c,x,y,s,ang,scr){c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);
  c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=30;c.shadowOffsetY=16;c.fillStyle='#0b0c10';c.beginPath();c.roundRect(-190,-390,380,780,56);c.fill();c.restore();
  c.strokeStyle='#5f6a75';c.lineWidth=5;c.beginPath();c.roundRect(-190,-390,380,780,56);c.stroke();
  c.fillStyle='#0f1218';c.beginPath();c.roundRect(-172,-372,344,744,44);c.fill();c.save();c.beginPath();c.roundRect(-172,-372,344,744,44);c.clip();scr(c);c.restore();
  c.fillStyle='#000';c.beginPath();c.roundRect(-52,-360,104,30,15);c.fill();c.restore();}
function c1glass(c){c.fillStyle=LG(c,0,0,0,H,[[0,'#2b3f4b'],[.55,'#22333e'],[1,'#16222b']]);c.fillRect(0,0,W,H);
  // за кольцом стола — пол и диван в тени
  c.save();c.beginPath();c.rect(0,0,W,H);c.arc(170,1450,1180,0,TAU,true);c.fillStyle='#141b24';c.fill('evenodd');c.restore();
  c.save();c.beginPath();c.arc(170,1450,1180,0,TAU);c.clip();
  c.save();c.globalCompositeOperation='screen';c.translate(700,640);c.scale(1,.78);c.fillStyle=RG(c,0,0,0,430,[[0,'rgba(220,238,255,.40)'],[.32,'rgba(220,238,255,.13)'],[1,'rgba(220,238,255,0)']]);c.fillRect(-460,-460,920,920);c.restore();
  c.fillStyle='rgba(255,255,255,.04)';c.beginPath();c.moveTo(0,1500);c.lineTo(1080,700);c.lineTo(1080,860);c.lineTo(0,1660);c.fill();c.restore();
  c.lineWidth=46;c.strokeStyle='#8fa3b4';c.beginPath();c.arc(170,1450,1200,0,TAU);c.stroke();
  c.lineWidth=7;c.strokeStyle='rgba(226,238,248,.8)';c.beginPath();c.arc(170,1450,1214,-1.45,-.75);c.stroke();
  c.lineWidth=3;c.strokeStyle='#0c0f17';[1177,1223].forEach(r=>{c.beginPath();c.arc(170,1450,r,0,TAU);c.stroke();});}
function c1tumbler(c,x,y,r){c.save();c.shadowColor='rgba(4,10,18,.6)';c.shadowBlur=30;c.shadowOffsetX=14;c.shadowOffsetY=18;c.fillStyle='rgba(20,30,40,.6)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.restore();
  c.fillStyle='#7a4a1c';c.beginPath();c.arc(x,y,r*.86,0,TAU);c.fill();c.fillStyle='#b07a34';c.beginPath();c.arc(x-r*.08,y-r*.08,r*.7,0,TAU);c.fill();
  [[-.28,-.2,.44,.3],[.24,.18,.38,-.4]].forEach(([u,v,s,a])=>{c.save();c.translate(x+u*r,y+v*r);c.rotate(a);c.fillStyle='rgba(228,240,250,.78)';c.beginPath();c.roundRect(-s*r/2,-s*r/2,s*r,s*r,s*r*.22);c.fill();
    c.fillStyle='rgba(255,255,255,.9)';c.fillRect(-s*r*.36,-s*r*.36,s*r*.3,s*r*.12);c.strokeStyle='rgba(120,90,50,.6)';c.lineWidth=2;c.stroke();c.restore();});
  c.lineWidth=r*.12;c.strokeStyle='rgba(210,230,245,.75)';c.beginPath();c.arc(x,y,r*.93,0,TAU);c.stroke();c.lineWidth=2.5;c.strokeStyle='#0c0f17';c.beginPath();c.arc(x,y,r,0,TAU);c.stroke();
  c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=5;c.beginPath();c.arc(x,y,r*.93,-2.4,-1.6);c.stroke();}
function c1bank(cc,cards,tot){cc.fillStyle='#10151d';cc.fillRect(-180,-380,360,760);
  txt(cc,'Мегаполис',-140,-300,{font:'800 30px Man',fill:'#ffffff',align:'left'});txt(cc,'Переводы',-140,-258,{font:'600 22px Man',fill:'rgba(255,255,255,.6)',align:'left'});
  cards.forEach(([y,k,who,from,sum])=>{if(k<=0)return;cc.save();cc.globalAlpha=k;cc.translate(0,y+30*(1-k));cc.fillStyle='#1b2330';cc.beginPath();cc.roundRect(-150,-70,300,150,22);cc.fill();
    txt(cc,from,-126,-36,{font:'600 20px Man',fill:'rgba(255,255,255,.6)',align:'left'});txt(cc,who,-126,-4,{font:'700 24px Man',fill:'#ffffff',align:'left'});
    txt(cc,sum,-126,40,{font:'900 40px Mont',fill:'#ffffff',align:'left'});cc.fillStyle='#3ddc84';cc.beginPath();cc.arc(112,40,20,0,TAU);cc.fill();
    cc.strokeStyle='#0f1218';cc.lineWidth=5;cc.beginPath();cc.moveTo(102,40);cc.lineTo(110,48);cc.lineTo(124,32);cc.stroke();cc.restore();});
}
C1A.transfer=(c,t,u)=>{c1glass(c);c1tumbler(c,250,430,118);
  const k1=c1out(c1cl((t-19.6)/.5)),k2=c1out(c1cl((t-20.5)/.5));
  c1phone(c,580,1060,1.22,-.06,cc=>c1bank(cc,[[-110,k1,'Клуб Миши','Ты','−300 000 $'],[70,k2,'Клуб Миши','Вадим','300 000 $']],k2));};
const C1PAY=[['VELVET','−84 000 ₽'],['Бутик на Петровке','−212 000 ₽'],['Такси','−2 900 ₽'],['VELVET','−46 500 ₽'],['Ресторан','−31 800 ₽'],['Клуб Миши','−300 000 $'],['VELVET','−63 000 ₽'],['Цветы','−18 000 ₽']];
C1A.pay=(c,t,u)=>{c1glass(c);c1tumbler(c,860,330,104);
  c1phone(c,520,1040,1.22,.05,cc=>{cc.fillStyle='#06080c';cc.fillRect(-180,-380,360,760);txt(cc,'03:47',0,-250,{font:'300 92px Man',fill:'rgba(255,255,255,.9)'});
    txt(cc,'суббота, 14 апреля',0,-186,{font:'600 22px Man',fill:'rgba(255,255,255,.6)'});
    const n=c1cl((t-24.05)/1.4)*C1PAY.length,top=Math.ceil(n);   // новые сверху, старые съезжают вниз
    for(let i=0;i<top;i++){const k=c1out(c1cl(n-i)),row=top-1-i;if(row>5)continue;
      cc.save();cc.globalAlpha=k*(1-row*.12);cc.translate(0,-130+row*74-24*(1-k));cc.fillStyle='rgba(38,44,56,.94)';cc.beginPath();cc.roundRect(-160,-32,320,66,16);cc.fill();
      cc.fillStyle='#d9332b';cc.beginPath();cc.roundRect(-146,-18,36,36,9);cc.fill();txt(cc,'М',-128,1,{font:'900 22px Mont',fill:'#fff'});
      txt(cc,C1PAY[i][0],-98,-9,{font:'700 18px Man',fill:'#ffffff',align:'left'});txt(cc,'Списание '+C1PAY[i][1],-98,14,{font:'600 17px Man',fill:'rgba(255,255,255,.7)',align:'left'});cc.restore();}});};

/* ===================================================================================
   СТИЛЬ «ПЛОСКИЙ» — как «Акула»: без обводки, простые формы, тень одним пятном
   =================================================================================== */
const C1B={};
function fp(c,pts,col){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);c.closePath();c.fillStyle=col;c.fill();}
// плоский человек по грудь: x,y — подбородок, s — масштаб (1 = голова 120 px)
function fPerson(c,x,y,s,o){c.save();c.translate(x,y);c.scale(s,s);
  const sk=o.sk||'#e0b49a',skS=o.skS||'#b8846e',su=o.suit,suS=o.suitS,sh=o.shirt||'#eef1f4';
  // торс
  c.fillStyle=su;c.beginPath();c.moveTo(-150,420);c.lineTo(-150,120);c.quadraticCurveTo(-150,40,-70,28);c.lineTo(70,28);c.quadraticCurveTo(150,40,150,120);c.lineTo(150,420);c.fill();
  c.fillStyle=suS;c.beginPath();c.moveTo(40,28);c.lineTo(70,28);c.quadraticCurveTo(150,40,150,120);c.lineTo(150,420);c.lineTo(70,420);c.quadraticCurveTo(80,200,40,28);c.fill();
  // рубашка и галстук
  c.fillStyle=sh;c.beginPath();c.moveTo(-42,26);c.lineTo(0,150);c.lineTo(42,26);c.fill();
  if(o.tie){c.fillStyle=o.tie;c.beginPath();c.moveTo(-12,46);c.lineTo(12,46);c.lineTo(16,140);c.lineTo(0,160);c.lineTo(-16,140);c.fill();c.fillRect(-14,30,28,18);}
  c.fillStyle=su;c.beginPath();c.moveTo(-42,26);c.lineTo(-70,90);c.lineTo(-50,100);c.lineTo(-6,170);c.lineTo(-30,40);c.fill();c.fillStyle=suS;c.beginPath();c.moveTo(42,26);c.lineTo(70,90);c.lineTo(50,100);c.lineTo(6,170);c.lineTo(30,40);c.fill();
  // шея
  c.fillStyle=skS;c.fillRect(-34,-30,68,62);c.fillStyle=sk;c.fillRect(-34,-30,30,58);
  // голова
  c.fillStyle=sk;c.beginPath();c.ellipse(0,-88,62,78,0,0,TAU);c.fill();
  c.fillStyle=skS;c.save();c.beginPath();c.ellipse(0,-88,62,78,0,0,TAU);c.clip();c.beginPath();c.moveTo(14,-180);c.quadraticCurveTo(30,-90,8,0);c.lineTo(80,0);c.lineTo(80,-180);c.fill();c.restore();
  [-1,1].forEach(k=>{c.fillStyle=k<0?sk:skS;c.beginPath();c.ellipse(k*62,-86,11,17,0,0,TAU);c.fill();});
  // волосы
  if(o.hair==='bald'){c.fillStyle='rgba(255,255,255,.16)';c.beginPath();c.ellipse(-16,-148,26,9,-.2,0,TAU);c.fill();}
  else if(o.hair){c.fillStyle=o.hc;c.beginPath();c.moveTo(-63,-80);c.quadraticCurveTo(-70,-170,0,-170);c.quadraticCurveTo(70,-170,63,-80);c.quadraticCurveTo(56,-120,30,-128);c.quadraticCurveTo(-10,-118,-40,-126);c.quadraticCurveTo(-58,-112,-63,-80);c.fill();
    if(o.hair==='grey'){c.fillStyle=sk;c.beginPath();c.ellipse(0,-150,38,22,0,0,TAU);c.fill();}}
  // лицо: брови, глаза, нос, рот — простые
  c.fillStyle=o.bc||'#2a201c';[-1,1].forEach(k=>{c.save();c.translate(k*24,-104+(o.browUp===k?-4:0));c.rotate(k*-.06);c.fillRect(-16,-4,32,8);c.restore();});
  c.fillStyle='#1a1416';[-1,1].forEach(k=>{c.beginPath();c.ellipse(k*24+(o.look||0)*6,-86,6.4,4.8,0,0,TAU);c.fill();});
  if(o.glasses){c.strokeStyle='#14161c';c.lineWidth=5;[-1,1].forEach(k=>{c.beginPath();c.roundRect(k*24-18,-100,36,26,8);c.stroke();});c.beginPath();c.moveTo(-6,-88);c.lineTo(6,-88);c.stroke();}
  c.fillStyle=skS;c.beginPath();c.moveTo(4,-82);c.lineTo(14,-54);c.lineTo(0,-52);c.fill();
  c.fillStyle='#7a4a46';c.beginPath();c.roundRect(-16,-34,32,6,3);c.fill();
  if(o.smirk){c.fillRect(14,-38,8,4);}
  c.restore();}
function fArms(c,x,y,s,o){c.save();c.translate(x,y);c.scale(s,s);const su=o.suit,suS=o.suitS,sk=o.sk||'#e0b49a',skS=o.skS||'#b8846e';
  [-1,1].forEach(k=>{c.fillStyle=k<0?su:suS;c.beginPath();c.moveTo(k*150,-70);c.quadraticCurveTo(k*160,20,k*120,58);c.lineTo(k*64,66);c.lineTo(k*58,24);c.quadraticCurveTo(k*96,-10,k*104,-80);c.closePath();c.fill();
    c.fillStyle='#e9edf2';c.beginPath();c.moveTo(k*64,66);c.lineTo(k*58,26);c.lineTo(k*44,30);c.lineTo(k*50,70);c.closePath();c.fill();
    c.fillStyle=k<0?sk:skS;c.beginPath();c.roundRect(k>0?-2:-50,30,52,40,18);c.fill();c.beginPath();c.ellipse(k*14,40,12,9,k*.5,0,TAU);c.fill();
    c.fillStyle='rgba(0,0,0,.12)';for(let f=0;f<3;f++)c.fillRect((k>0?6:-44)+f*12,58,2,10);});c.restore();}
// 1 — переговорная плоско: люди крупно, по грудь, Сити в окнах
function fChair(c,x,y,s,col){c.fillStyle=col||'#262b33';c.beginPath();c.roundRect(x-118*s,y-250*s,236*s,560*s,40*s);c.fill();c.fillStyle='rgba(255,255,255,.06)';c.beginPath();c.roundRect(x-104*s,y-236*s,46*s,520*s,22*s);c.fill();}
C1B.meet=(c,t,u)=>{c.fillStyle='#5f6b79';c.fillRect(0,0,W,H);
  c.save();c.beginPath();c.rect(0,170,W,760);c.clip();c1city(c,560,true,5);c.restore();
  c.fillStyle='#2f3540';for(let i=0;i<5;i++)c.fillRect(-10+i*270,160,20,780);c.fillRect(0,160,W,20);c.fillRect(0,920,W,22);
  c.fillStyle='#4f5966';c.fillRect(0,0,W,160);c.fillStyle='#dfe6ec';c.fillRect(250,70,580,12);
  const P=[[170,880,1.32,'#3a3f4a','#252b35','#26324c',0,'short',1,'#2a2220',.6],[900,880,1.32,'#2a3346','#1a2130',null,1,'part',0,'#5a4030',-.6],[540,800,1.5,'#22262e','#15181e','#6a1f28',0,'grey',0,'#a9adb3',0]];
  P.forEach(([x,y,s])=>fChair(c,x,y,s));
  P.forEach(([x,y,s,su,suS,tie,bu,hr,gl,hc,lk])=>fPerson(c,x,y,s,{suit:su,suitS:suS,tie,browUp:bu,hair:hr,hc,glasses:gl,look:lk,shirt:'#e9edf2'}));
  c.fillStyle='#3b2a20';c.fillRect(0,1190,W,H);c.fillStyle='#4a3628';c.fillRect(0,1190,W,22);c.fillStyle='rgba(190,205,220,.07)';[120,420,720].forEach(x=>{c.beginPath();c.moveTo(x,1212);c.lineTo(x+120,1212);c.lineTo(x+200,H);c.lineTo(x+60,H);c.fill();});
  const k=c1io(c1cl((t-1.5)/2.8));[[330,-.14],[540,0],[760,.14]].forEach(([x,a])=>{const s=1+.9*k;c.save();c.translate(x+(540-x)*.5*k,1250+380*k);c.rotate(a*(1-k));c.scale(s,s*.5);
    c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-66,-86,150,200);c.fillStyle='#f1f3f0';c.fillRect(-75,-100,150,200);c.fillStyle='#9aa0a8';for(let j=0;j<7;j++)c.fillRect(-55,-80+j*22,j?100:60,6);c.restore();});
  P.forEach(([x,y,s,su,suS])=>fArms(c,x,1205-56*s,s,{suit:su,suitS:suS,ty:0}));
  const op=c1out(c1cl((t-.9)/.6));if(op<1){const hcl=H/2*(1-op);c.fillStyle='#05070b';c.fillRect(0,0,W,hcl);c.fillRect(0,H-hcl,W,hcl);}
};
// 2 — шеф плоско
C1B.boss=(c,t,u)=>{c.fillStyle='#2e1c12';c.fillRect(0,0,W,H);for(let i=0;i<12;i++){c.fillStyle=i%2?'#3a2416':'#33200f';c.fillRect(i*92,0,92,1200);}
  c.save();c.beginPath();c.rect(230,180,620,520);c.clip();c1city(c,560,false,11);c.restore();c.fillStyle='#120a06';c.fillRect(220,170,640,14);c.fillRect(220,696,640,14);c.fillRect(220,170,14,540);c.fillRect(846,170,14,540);c.fillRect(533,170,14,540);
  fChair(c,540,760,1.7,'#24170f');
  fPerson(c,540,760,1.6,{suit:'#1f232c',suitS:'#121419',tie:'#6a1a22',hair:'grey',hc:'#c9c9cc',sk:'#e2b29c',skS:'#b07e6a'});
  c.fillStyle='#3a2418';c.fillRect(0,1190,W,730);c.fillStyle='#4a3020';c.fillRect(0,1190,W,24);
  fArms(c,540,1205-56*1.6,1.6,{suit:'#1f232c',suitS:'#121419',ty:0,sk:'#e2b29c',skS:'#b07e6a'});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,170,1080,0,620,[[0,'rgba(255,190,120,.28)'],[1,'rgba(255,190,120,0)']]);c.fillRect(0,0,W,H);c.restore();
  c.fillStyle='#b08a3a';c.fillRect(165,980,12,220);c.fillStyle='#1d5a3a';c.beginPath();c.moveTo(70,1000);c.quadraticCurveTo(171,900,272,1000);c.closePath();c.fill();c.fillStyle='rgba(255,236,190,.9)';c.fillRect(80,996,182,8);
  c.fillStyle='#c9b27a';c.fillRect(900,1010,6,190);['#f4f4f4','#2a59b8','#d52b1e'].forEach((col,i)=>{c.fillStyle=col;c.fillRect(906,1010+i*22,100,22);});
  c.fillStyle='#55703a';c.beginPath();c.moveTo(260,1300);c.lineTo(820,1300);c.lineTo(900,1560);c.lineTo(180,1560);c.fill();c.fillStyle='#e8e2d0';c.fillRect(180,1560,720,24);
  c.fillStyle='#8f8a7e';c.beginPath();c.moveTo(250,1420);c.lineTo(830,1420);c.lineTo(838,1446);c.lineTo(242,1446);c.fill();c.fillStyle='#5f86a6';c.beginPath();c.ellipse(720,1370,60,22,0,0,TAU);c.fill();
  [[300,1360],[400,1352],[500,1360],[600,1352],[280,1500],[400,1492],[520,1500],[640,1492],[760,1500]].forEach(([x,y])=>{const s=.8+(y-1352)/148*.3;c.fillStyle='#f2ede2';c.fillRect(x-28*s,y-24*s,56*s,36*s);fp(c,[[x-34*s,y-24*s],[x,y-54*s],[x+34*s,y-24*s]],'#a44a34');c.fillStyle='#e2a64a';c.fillRect(x-7*s,y-12*s,14*s,12*s);});
  for(let i=0;i<10;i++){c.fillStyle='#2f5a24';c.beginPath();c.arc(230+i*62,1318,13,0,TAU);c.fill();}
  c.fillStyle='#f6f1e4';c.fillRect(310,1610,460,64);txt(c,'«РАЙ МИЛЛИОНЕРОВ»',540,1644,{font:'800 38px Man',fill:'#2a1a12'});
};
// 4/6 вип плоско
C1B.vipScene=(c)=>{c.fillStyle='#2c3644';c.fillRect(-400,-400,W+800,H+800);
  for(let j=-2;j<18;j++)for(let i=-3;i<11;i++){const x=i*140+(j%2?70:0),y=j*120;c.fillStyle=(i+j)%2?'#36424f':'#3d4a58';c.beginPath();c.moveTo(x,y-60);c.lineTo(x+70,y);c.lineTo(x,y+60);c.lineTo(x-70,y);c.fill();c.fillStyle='#4f6070';c.beginPath();c.ellipse(x-14,y-14,24,16,-.6,0,TAU);c.fill();}
  c.fillStyle='#5a6d82';c.beginPath();c.arc(560,470,140,0,TAU);c.fill();c.fillStyle='#f2f8ff';c.beginPath();c.arc(560,470,86,0,TAU);c.fill();
  c.fillStyle='#3e4b5b';c.fillRect(-400,820,W+800,420);
  fPerson(c,300,930,1.25,{suit:'#aab4c3',suitS:'#7d8799',hair:'bald',sk:'#e0b49a',skS:'#a9786a',smirk:1,shirt:'#aab4c3'});
  fPerson(c,800,920,1.25,{suit:'#1c2232',suitS:'#10141e',tie:'#2b3654',hair:'part',hc:'#c9a46a',sk:'#e6bda5',skS:'#b0826e',look:-1});
  c.fillStyle='#2b3f4b';c.beginPath();c.ellipse(540,1560,640,300,0,0,TAU);c.fill();c.fillStyle='#3c5563';c.beginPath();c.ellipse(540,1510,580,230,0,0,TAU);c.fill();
  fArms(c,300,1290-56*1.25,1.25,{suit:'#aab4c3',suitS:'#7d8799',ty:0});fArms(c,800,1290-56*1.25,1.25,{suit:'#1c2232',suitS:'#10141e',ty:0,sk:'#e6bda5',skS:'#b0826e'});
  c.fillStyle='#b07a34';c.fillRect(900,1250,56,70);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(895,1226,66,100);};
C1B.misha=(c,t,u)=>{const z=1.2+.1*c1io(u);c.save();c.translate(540,960);c.scale(z,z);c.translate(-lp1(420,330,c1io(u)),-lp1(980,960,u));C1B.vipScene(c);c.restore();};
C1B.vadim=(c,t,u)=>{const z=1.2+.1*c1io(u);c.save();c.translate(540,960);c.scale(z,z);c.translate(-lp1(660,780,c1io(u)),-lp1(980,960,u));C1B.vipScene(c);c.restore();};
C1B.till=(c,t,u)=>{c.fillStyle='#0d1016';c.fillRect(0,0,W,H);c.fillStyle='#3a3f48';c.beginPath();c.moveTo(170,760);c.lineTo(910,760);c.lineTo(1010,1480);c.lineTo(70,1480);c.fill();
  for(let i=0;i<5;i++){const x0=200+i*140;c.fillStyle='#23272e';c.beginPath();c.moveTo(x0,790);c.lineTo(x0+120,790);c.lineTo(x0+126+(i-2)*8,1110);c.lineTo(x0-6+(i-2)*8,1110);c.fill();c.fillStyle='#9aa3ad';c.fillRect(x0+4+(i-2)*4,1000,112,14);}
  for(let i=0;i<6;i++){c.fillStyle='#1b1e24';c.beginPath();c.ellipse(170+i*148,1300,58,40,0,0,TAU);c.fill();}c.fillStyle='#c9a24a';c.beginPath();c.ellipse(560,1300,24,17,0,0,TAU);c.fill();
  const k=c1out(c1cl((t-14.3)/1.6)),v=Math.round(600000*k/1000)*1000,s='−'+v.toLocaleString('ru-RU').replace(/ /g,' ')+' $';txt(c,s,540,560,{font:'900 120px Mont',fill:'#ff3b30'});};
C1B.transfer=C1A.transfer;C1B.card=C1A.card;C1B.pay=C1A.pay;C1B.doc=C1A.doc;C1B.doc2=C1A.doc2;C1B.till=C1A.till;

/* ---------- кадр ---------- */
const C1FIN={meet:{warm:'#ffcf9a',cool:'#5c7896',ga:.14,vig:.42,bloom:.16},boss:{warm:'#ff9a5a',cool:'#2a2a4a',ga:.16,vig:.6,bloom:.2},doc:{warm:'#ffc58a',cool:'#3a4a6a',ga:.16,vig:.55,bloom:.18},
  vip:{warm:'#9fb8d8',cool:'#14203a',ga:.12,vig:.62,bloom:.18},till:{warm:'#9fb8d8',cool:'#14203a',ga:.12,vig:.6,bloom:.12},card:{warm:'#ff6a8a',cool:'#20306b',ga:.14,vig:.62,bloom:.22}};
const C1FK={meet:'meet',boss:'boss',doc:'doc',doc2:'doc',misha:'vip',vadim:'vip',transfer:'vip',pay:'vip',till:'till',card:'card'};
CLIP.draw=(c,t)=>{let i=0;while(i+1<C1SH.length&&t>=C1SH[i+1][0])i++;const [a,b,name,pz,loc]=C1SH[i],u=c1cl((t-a)/(b-a)),z=pz[2]+(pz[3]-pz[2])*c1io(u);
  const SC=C1S==='flat'?C1B:C1A;c.save();c.translate(pz[0],pz[1]);c.scale(z,z);c.translate(-pz[0],-pz[1]);c1nofin(()=>(SC[name]||C1A[name])(c,t,u));c.restore();
  if(C1S==='flat'){vignette(c,.35);grain(c,Math.floor(t*30),.02);}else fin10(c,t,{...C1FIN[C1FK[name]],gr:.03});
  c1hud(c,t,loc);c1card(c,t);c1subs(c,t);
  for(const f of C1FL){const d=t-f;if(d>=0&&d<.12){c.fillStyle=`rgba(255,255,255,${.75*(1-d/.12)})`;c.fillRect(0,0,W,H);}}};
