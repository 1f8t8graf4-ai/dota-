"use strict";
/* dl31 — «Духless», проба 30 с, v2 (04.12; Андрей на dl30: «рисовку не поменял, взял старые ассеты, C не подходит — думай»).
   Рисовка — принятая: места и вещи как в v11 (full11*.js: плоско, одна вещь крупно на фразу, всё одним языком),
   люди — принятый Макс другого Claude (duh8, вид cel) без правок; у шефа, Миши, Вадима — только цвета (dl31duh.js).
   С правками разбора v11: касса нарисована заново (кассовый аппарат), без лампы-трапеции и полосатого стола, телефон — экран
   на весь кадр без «чёлки», без «2012», субтитры мельче и не на главном предмете, переговорная вместо «Макса на фоне Сити».
   Ролик от «ты»: Макс — только в зеркале; остальные смотрят в камеру. Подача — Династия: кадр на фразу, своя камера и переход.
   Кадры:  node render.mjs dl31 - <папка> shots t1,…     Ролик:  N=900 NW=3 node render.mjs dl31 - out.mp4 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','600 40px JBM'];
const D31={t:0};
// [начало, имя, место, фраза (*ключевое*), переход В этот кадр, высота субтитра]
const DLS=[
  [0.00,'eye','БАНК «МЕГАПОЛИС» · 09:14','Ты открываешь *глаза,* а все вокруг',null,1560],
  [2.60,'papers','БАНК «МЕГАПОЛИС» · 09:15','уже чего-то от тебя *хотят*','whip',300],
  [4.20,'boss','КАБИНЕТ ШЕФА · 19:05','*Шеф* хочет твою подпись','whip',300],
  [5.90,'pension','КАБИНЕТ ШЕФА · 19:05','последний кредит перед *пенсией*','cut',250],
  [7.40,'paradise','ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»','посёлок «*Рай* *миллионеров*»','zoom',1580],
  [9.00,'sign','КАБИНЕТ ШЕФА · 19:06','Ты подписываешь','cut',1740],
  [10.20,'nolook','КАБИНЕТ ШЕФА · 19:06','не *глядя*','cut',1650],
  [11.30,'misha','КЛУБ MISHA · СТРОЙКА','Друг *Миша* хочет твои деньги','whip',300],
  [13.10,'opening','КЛУБ MISHA · СТРОЙКА','до открытия клуба *месяц*','whipv',1560],
  [14.70,'till','КЛУБ MISHA · СТРОЙКА','а в кассе *дыра*','cut',225],
  [16.00,'hole','КЛУБ MISHA · СТРОЙКА','в шестьсот тысяч *долларов*','zoom',1560],
  [17.60,'vadim','КЛУБ MISHA · VIP','Лучший друг *Вадим*','flash',300],
  [18.90,'same','КЛУБ MISHA · VIP','хочет того же, что и *ты*','cut',1700],
  [20.40,'invest','КЛУБ MISHA · VIP','и вы вкладываете по *триста* тысяч','whipv',1640],
  [22.60,'all','МОСКВА · НОЧЬ','Все чего-то *хотят*','flash',300],
  [24.20,'pay','БАР VELVET · 01:20','и ты за *всё* платишь','whip',300],
  [25.80,'blind','ТВЕРСКАЯ · 03:47','не *глядя*','cut',1580],
  [27.30,'title','','',null,0],
  [30.00,'end','','',null,0]];
// камера кадра: [зум от, до, центр x, центр y, поворот от, до, сдвиг x до, сдвиг y до, сдвиг x от]
const DLC={eye:[1.14,1.1,540,960,0,0,-90,0,90],papers:[1.0,1.12,540,1000,-.04,.02,0,0],boss:[1.0,1.16,540,760,.012,-.008,0,40],pension:[1.22,1.0,540,960,.03,-.01,0,0],
  paradise:[1,1,540,960,0,0,0,0],sign:[1,1,540,960,0,0,0,0],nolook:[1.0,1.06,540,800,-.02,0,0,0],misha:[1.0,1.18,540,700,-.01,.01,-20,40],opening:[1.18,1.0,540,820,0,0,0,0],
  till:[1.0,1.35,540,1360,0,.02,0,0],hole:[1.25,1.0,540,960,.1,-.05,0,0],vadim:[1.15,1.0,540,700,.01,-.01,20,0],same:[1.0,1.1,540,1100,0,0,0,0],
  invest:[1.0,1.06,540,900,0,0,0,0],all:[1.2,1.0,540,1150,0,0,0,0],pay:[1.0,1.18,540,980,0,.02,0,0],blind:[1,1,540,960,0,0,0,0],title:[1.05,1,540,960,0,0,0,0]};
// время слов — по слогам внутри кадра (голоса нет)
const DLW=[];{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюяaeiouy]/gi)||[]).length);
  for(let i=0;i<DLS.length-1;i++){const [t0,,,ph]=DLS[i],t1=DLS[i+1][0];if(!ph)continue;const ws=ph.split(' ').map(w=>({t:w.replace(/\*/g,''),acc:/\*/.test(w),s:syl(w)}));
    const a=t0+.12,b=t1-.18,S=ws.reduce((q,w)=>q+w.s+.6,0);let x=a;for(const w of ws){const d=(b-a)*(w.s+.6)/S;DLW.push({...w,a:x,b:x+d,shot:i});x+=d;}}}
const WT=(name,pre)=>{const i=DLS.findIndex(q=>q[1]===name),w=DLW.find(w=>w.shot===i&&w.t.toLowerCase().replace(/[«»,]/g,'').startsWith(pre));return w?w.a:DLS[i][0];};
const DLCH=[];{let cur=[];for(let i=0;i<DLW.length;i++){const w=DLW[i];cur.push(w);const nx=DLW[i+1];if(!nx||nx.shot!==w.shot||cur.length>=3||/[,:—]$/.test(w.t)){DLCH.push(cur);cur=[];}}}
const per=(c,w,x,y,h,o)=>per31(c,w,x,y,h,D31.t,o);
const sm=(a,b,t)=>{const k=cl((t-a)/(b-a));return k*k*(3-2*k);};

/* ================= места и вещи (язык v11) ================= */
// тёмное дерево сверху (стол)
function wood31(c,x0,y0,w,h,top){c.fillStyle=LG(c,0,y0,0,y0+h,[[0,top||'#4a3426'],[1,'#22160f']]);c.fillRect(x0,y0,w,h);c.globalAlpha=.08;c.fillStyle='#000';
  for(let i=0;i<14;i++){const y=y0+H1(i*3)*h;c.fillRect(x0,y,w,2+H1(i)*3);}c.globalAlpha=1;}
// лист бумаги: заголовок, строки, поле подписи
function sheet31(c,x,y,w,h,r,title,o={}){c.save();c.translate(x,y);c.rotate(r);c.fillStyle='rgba(0,0,0,.28)';RR(c,-w/2+10,-h/2+16,w,h,6);c.fill();
  c.fillStyle='#f4f1ea';RR(c,-w/2,-h/2,w,h,6);c.fill();c.fillStyle='#1c2230';c.font=`800 ${w*.075|0}px Man`;c.textAlign='left';c.fillText(title,-w/2+w*.09,-h/2+h*.13);
  c.fillStyle='rgba(30,34,48,.28)';for(let i=0;i<9;i++)c.fillRect(-w/2+w*.09,-h/2+h*(.22+i*.065),w*(.82-(i%3)*.12),h*.012);
  if(o.sub){c.fillStyle='#8a1c26';c.font=`700 ${w*.05|0}px Man`;c.fillText(o.sub,-w/2+w*.09,-h/2+h*.19);}
  c.strokeStyle='rgba(30,34,48,.55)';c.lineWidth=2;c.beginPath();c.moveTo(w*.05,h*.38);c.lineTo(w*.42,h*.38);c.stroke();
  c.fillStyle='rgba(30,34,48,.5)';c.font=`600 ${w*.04|0}px Man`;c.fillText('подпись',w*.05,h*.43);
  if(o.sig){c.strokeStyle='#1a2a6a';c.lineWidth=w*.012;c.lineCap='round';c.beginPath();for(let i=0;i<=40*o.sig;i++){const a=i/40,px=w*.07+a*w*.32,py=h*.355+Math.sin(a*20)*h*.02-a*h*.02;i?c.lineTo(px,py):c.moveTo(px,py);}c.stroke();}
  c.restore();}
// окно во всю стену: город (как в v11), рамы
function glass31(c,t,o={}){g1cityWin(c,t,{night:o.night,px:o.px||0});c.fillStyle='rgba(12,14,20,.9)';for(const x of o.mul||[-6,360,720,1086])c.fillRect(x-12,0,24,HH);
  c.fillStyle='rgba(12,14,20,.9)';c.fillRect(0,o.sill||1300,WW,HH);}
// iPhone 2012 — только экран на весь кадр, без корпуса и «чёлки»
function scr31(c,t,o){c.fillStyle=o.bg||'#0e1116';c.fillRect(0,0,WW,HH);if(o.noclock)return;c.fillStyle='rgba(255,255,255,.85)';c.font='700 34px Man';c.textAlign='left';c.fillText(o.clock||'19:06',60,90);
  c.textAlign='right';c.fillText('▮▮▮  100%',1020,90);c.textAlign='left';}
function ava31(c,x,y,r,ch,col){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle='#fff';c.font=`800 ${r|0}px Man`;c.textAlign='center';c.fillText(ch,x,y+r*.36);c.textAlign='left';}

const DX={};
// 1 · переговорная своими глазами: веки открываются, коллеги за столом напротив
function meet31(c,t){glass31(c,t,{px:-8*t,sill:1420});
  c.save();c.globalCompositeOperation='screen';g1glow(c,760,600,700,'#ffe2b8',.35);c.restore();
  per(c,'col1',230,1760,1190);per(c,'col3',850,1760,1190);per(c,'col2',540,1720,1150);
  // стол: дальний край 1220, к нам шире
  c.fillStyle=LG(c,0,1220,0,HH,[[0,'#3c2a1f'],[1,'#1a110b']]);c.beginPath();c.moveTo(-40,1220);c.lineTo(1120,1220);c.lineTo(1500,HH);c.lineTo(-420,HH);c.closePath();c.fill();
  c.fillStyle='rgba(255,226,190,.22)';c.fillRect(-40,1220,1160,8);
  c.save();c.globalAlpha=.12;c.fillStyle='#fff3dc';for(const x of [180,520,860]){c.beginPath();c.moveTo(x,1230);c.lineTo(x+70,1230);c.lineTo(x+260,HH);c.lineTo(x+120,HH);c.closePath();c.fill();}c.restore();
  sheet31(c,300,1330,170,220,-.25,'СМЕТА');sheet31(c,560,1310,160,210,.05,'ДОГОВОР');sheet31(c,820,1340,170,220,.22,'СЧЁТ');}
let EYEB=null;
DX.eye=(c,t,u)=>{if(!EYEB)EYEB=mkc(W,H);const b=EYEB.getContext('2d');reset(b);meet31(b,t);
  const op=t<.25?0:t<.55?sm(.25,.55,t)*.55:t<.68?lp(.55,.35,sm(.55,.68,t)):sm(.68,1.15,t)*.65+.35;
  c.save();c.filter=`blur(${((1-op)*22).toFixed(1)}px)`;c.drawImage(EYEB,0,0);c.restore();
  if(op<1){const yt=lp(980,-120,op),yb=lp(960,2060,op);c.fillStyle='#000';
    c.beginPath();c.moveTo(-50,-50);c.lineTo(1130,-50);c.lineTo(1130,yt+60);c.quadraticCurveTo(540,yt-140,-50,yt+60);c.closePath();c.fill();
    c.beginPath();c.moveTo(-50,1970);c.lineTo(1130,1970);c.lineTo(1130,yb-60);c.quadraticCurveTo(540,yb+140,-50,yb-60);c.closePath();c.fill();}};
// 2 · стол сверху: к тебе ползут листы, телефон загорается
DX.papers=(c,t,u)=>{wood31(c,0,0,WW,HH,'#4a3528');c.fillStyle=RG(c,540,1000,200,1100,[[0,'rgba(255,220,180,.18)'],[1,'rgba(0,0,0,.45)']]);c.fillRect(0,0,WW,HH);
  const S=[['СМЕТА','клуб «MISHA»',WT('papers','уже'),[-420,820,-.7],[330,1010,-.16]],['КРЕДИТНЫЙ ДОГОВОР','«Рай миллионеров»',WT('papers','чего'),[560,-500,.4],[560,860,.04]],
    ['СЧЁТ','VELVET',WT('papers','тебя'),[1500,1120,.8],[770,1120,.18]]];
  for(const [ti,sb,ta,a,b] of S){const k=E.outC(cl((t-ta+.1)/.45));if(k<=0)continue;sheet31(c,lp(a[0],b[0],k),lp(a[1],b[1],k),420,560,lp(a[2],b[2],k),ti,{sub:sb});}
  // телефон лежит экраном вверх и вибрирует
  const tp=WT('papers','хот')-.15,on=cl((t-tp)/.15),vib=on>0&&on<1?0:t>tp?Math.sin(t*90)*4*Math.exp(-(t-tp)*3):0;c.save();c.translate(560+vib,1560);c.rotate(-.06);
  c.fillStyle='rgba(0,0,0,.35)';RR(c,-190,-330,400,680,52);c.fill();c.fillStyle='#14161b';RR(c,-200,-345,400,690,50);c.fill();c.fillStyle=on>0?'#20242c':'#06070a';RR(c,-180,-300,360,600,10);c.fill();
  if(on>0){const N=[['Шеф','Зайди ко мне. Есть дело.','#5e5ce6'],['Миша','Брат, выручай. Срочно!','#ff9f0a'],['Вадим','Вечером в VELVET?','#34c759']];
    N.forEach(([n,m,col],i)=>{const k=E.outB(cl((t-tp-i*.18)/.3));if(k<=0)return;c.save();c.translate(0,-210+i*140);c.scale(k,k);c.fillStyle='rgba(245,245,248,.95)';RR(c,-165,-55,330,115,22);c.fill();
      c.fillStyle=col;RR(c,-148,-38,52,52,12);c.fill();c.fillStyle='#111';c.font='800 30px Man';c.textAlign='left';c.fillText(n,-84,-6);c.fillStyle='#444';c.font='600 21px Man';c.fillText(m,-84,26);c.restore();});}
  c.restore();};
// 3 · кабинет шефа: стекло на Москву, кожаное кресло, шеф встал, договор едет к тебе
function office31(c,t){glass31(c,t,{px:-6*t,sill:1500,mul:[-6,300,620,940]});c.fillStyle='rgba(30,14,10,.18)';c.fillRect(0,0,WW,HH);
  c.save();c.globalCompositeOperation='screen';g1glow(c,820,1050,600,'#ffcf9a',.4);c.restore();
  // спинка кожаного кресла за шефом
  c.fillStyle='#2a1a14';RR(c,300,620,480,900,120);c.fill();c.fillStyle='#3a2419';RR(c,330,650,420,840,100);c.fill();
  c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=5;for(let y=760;y<1400;y+=150){c.beginPath();c.moveTo(350,y);c.quadraticCurveTo(540,y+30,730,y);c.stroke();}
  c.fillStyle='rgba(255,210,170,.12)';RR(c,340,660,90,800,40);c.fill();}
DX.boss=(c,t,u)=>{office31(c,t);per(c,'boss',540,1840,1360);
  wood31(c,0,1280,WW,HH-1280,'#3a271c');c.fillStyle='rgba(255,220,180,.25)';c.fillRect(0,1280,WW,6);
  const k=E.ioS(cl((t-WT('boss','подп')+.3)/.9));sheet31(c,lp(560,540,k),lp(1400,1700,k),lp(330,700,k),lp(440,930,k),lp(-.04,.03,k),'КРЕДИТНЫЙ ДОГОВОР',{sub:'посёлок «Рай миллионеров»'});
  c.save();c.translate(lp(780,880,k),lp(1420,1760,k));c.rotate(-.6);c.fillStyle='#14161a';RR(c,-9,-150,18,150,9);c.fill();c.fillStyle='#d8b45a';c.fillRect(-9,-100,18,10);c.restore();};
// 4 · настольный календарь листается до «ПЕНСИИ»
DX.pension=(c,t,u)=>{g1soft(c,14,.35,b=>{office31(b,t);per(b,'boss',540,1840,1360);});wood31(c,0,1250,WW,HH-1250,'#3a271c');
  const P=['14','15','16','17','18','19','20','21'],t0=WT('pension','кред')-.1,te=WT('pension','пенс')-.05,n=P.length,fi=(t-t0)/(te-t0)*n;
  const cx=540,cy=1090,pw=620,ph=520;c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(cx,cy+ph/2+60,380,40,0,0,TAU);c.fill();
  c.fillStyle='#2a1c14';c.beginPath();c.moveTo(cx-330,cy+ph/2+40);c.lineTo(cx+330,cy+ph/2+40);c.lineTo(cx+300,cy-ph/2-20);c.lineTo(cx-300,cy-ph/2-20);c.closePath();c.fill();
  const page=(lab,sy,last)=>{c.save();c.translate(cx,cy-ph/2);c.scale(1,sy);c.fillStyle=sy<0?'#d9d4ca':'#f4f1ea';c.fillRect(-pw/2,0,pw,ph);
    if(sy>0){c.fillStyle='#b8202a';c.fillRect(-pw/2,0,pw,90);c.fillStyle='#fff';c.font='800 44px Man';c.textAlign='center';c.fillText(last?'И ВСЁ':'АПРЕЛЬ',0,62);
      c.fillStyle='#16181d';if(last){c.font='900 118px Mont';c.fillText('ПЕНСИЯ',0,300);c.strokeStyle='#e8b21a';c.lineWidth=10;c.beginPath();c.arc(200,420,48,0,TAU);c.stroke();
        for(let i=0;i<8;i++){const a=i/8*TAU;c.beginPath();c.moveTo(200+Math.cos(a)*64,420+Math.sin(a)*64);c.lineTo(200+Math.cos(a)*86,420+Math.sin(a)*86);c.stroke();}
        c.strokeStyle='#2f7fd0';c.lineWidth=9;for(let j=0;j<2;j++){c.beginPath();for(let x=-240;x<=100;x+=10){const y=410+j*42+Math.sin(x*.05+j)*10;x>-240?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();}}
      else{c.font='900 300px Mont';c.fillText(lab,0,410);}}c.restore();};
  const k=Math.floor(cl(fi,0,n));page(P[n-1],1,true);for(let i=n-1;i>=k;i--){if(i>k)page(P[i],1);}
  if(fi<n){const f=fi-k;page(P[k],Math.cos(Math.PI*cl(f)),false);}
  c.fillStyle='#16181d';for(let i=0;i<9;i++){c.beginPath();c.arc(cx-260+i*65,cy-ph/2,14,0,TAU);c.fill();}
  const mk=cl((t-te-.15)/.35);if(mk>0){c.strokeStyle='#e8202a';c.lineWidth=12;c.lineCap='round';c.beginPath();c.ellipse(cx,cy-ph/2+260,340,110,-.04,-Math.PI*.6,-Math.PI*.6+TAU*mk);c.stroke();}};
// 5 · «Рай миллионеров» сверху: по кругу и вниз, огни зажигаются (посёлок v11)
DX.paradise=(c,t,u)=>{const e=E.ioS(u);g1village(c,t,{z:lp(.5,1.45,e),a:-.4+t*.1,lamps:.15+u*.75,cy:lp(900,1150,e)});
  c.fillStyle=LG(c,0,0,0,HH,[[0,'rgba(255,190,120,.22)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(20,10,30,.35)']]);c.fillRect(0,0,WW,HH);};
// 6 · подпись (договор v11 из главы 01 v3)
DX.sign=(c,t,u)=>{g1c1(c,'doc',8.6+u*1.8,u);};
// 7 · «не глядя»: смотришь в телефон, а внизу ручка сама дописывает
DX.nolook=(c,t,u)=>{c.fillStyle='#0b0d12';c.fillRect(0,0,WW,HH);
  c.save();c.filter='blur(7px)';wood31(c,0,1360,WW,HH-1360,'#3a271c');sheet31(c,560,1700,760,900,.03,'КРЕДИТНЫЙ ДОГОВОР',{sig:1});c.restore();
  c.save();c.translate(540,860);c.rotate(-.02);c.beginPath();RR(c,-440,-640,880,1280,40);c.clip();c.translate(-540,-860);c.translate(100,220);c.scale(.815,.815);
  scr31(c,t,{clock:'19:06'});c.fillStyle='#1a1d24';c.fillRect(0,130,WW,170);ava31(c,120,215,52,'М','#ff9f0a');c.fillStyle='#fff';c.font='800 44px Man';c.fillText('Миша',200,205);
  c.fillStyle='#8fd18f';c.font='600 28px Man';c.fillText('в сети',200,248);
  const bubble=(y,s,me,k)=>{if(k<=0)return;c.save();c.globalAlpha=cl(k*2);c.font='700 60px Man';const w=Math.min(900,c.measureText(s).width+80),x=me?1020-w:60;c.fillStyle=me?'#2f6fe0':'#2a2e38';RR(c,x,y+(1-E.outB(cl(k)))*40,w,120,46);c.fill();
    c.fillStyle='#fff';c.fillText(s,x+40,y+80+(1-E.outB(cl(k)))*40);c.restore();};
  bubble(420,'Ты где? Всё в силе?',true,1);bubble(620,'Брат, выручай.',false,cl((t-10.25)/.25));bubble(800,'Срочно! Клуб горит',false,cl((t-10.6)/.25));
  if(t>10.9){c.fillStyle='#2a2e38';RR(c,60,980,200,96,44);c.fill();for(let i=0;i<3;i++){c.fillStyle=`rgba(255,255,255,${.4+.5*Math.max(0,Math.sin(t*9-i))})`;c.beginPath();c.arc(112+i*48,1028,12,0,TAU);c.fill();}}
  c.restore();
  // ручка у края кадра дописывает подпись (не в фокусе)
  const sg=cl((t-10.2)/1.0);c.save();c.filter='blur(5px)';c.translate(380+sg*260,1770-Math.sin(sg*20)*12);c.rotate(-.7);c.fillStyle='#14161a';RR(c,-12,-260,24,260,12);c.fill();c.fillStyle='#d8b45a';c.fillRect(-12,-170,24,14);c.restore();};
// 8 · Миша на стройке своего клуба
DX.misha=(c,t,u)=>{const nk=WT('misha','миш');g1club(c,t,{neon:t>nk&&t<nk+1.2?(.6+.4*Math.sin(t*40)*Math.sin(t*13)):0});per(c,'misha',420,1820,1400);
  // искры сварки на лесах справа
  c.save();c.globalCompositeOperation='screen';g1glow(c,930,1020,160,'#a8d8ff',.5+.4*Math.sin(t*37));for(let i=0;i<26;i++){const p=((t*1.6+H1(i))%1),a=-2.4+H1(i*3)*1.6,v=380+H1(i*5)*300;
    const x=930+Math.cos(a)*v*p,y=1020+Math.sin(a)*v*p+700*p*p;c.fillStyle=`rgba(255,${200+H1(i)*55|0},120,${1-p})`;c.fillRect(x,y,5,5);}c.restore();
  c.fillStyle=LG(c,0,1500,0,HH,[[0,'rgba(10,12,16,0)'],[1,'rgba(10,12,16,.7)']]);c.fillRect(0,1500,WW,420);};
// 9 · табло «до открытия»: цифры щёлкают до 30
DX.opening=(c,t,u)=>{g1soft(c,16,.5,b=>g1club(b,t,{neon:0}));c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,WW,HH);
  const cx=540,cy=820;c.fillStyle='#0e0f12';RR(c,cx-420,cy-430,840,860,30);c.fill();c.strokeStyle='#2a2c32';c.lineWidth=6;RR(c,cx-420,cy-430,840,860,30);c.stroke();
  c.fillStyle='#e8e2d4';c.font='800 50px Man';c.textAlign='center';c.letterSpacing='8px';c.fillText('ДО ОТКРЫТИЯ',cx,cy-330);c.letterSpacing='0px';
  const ts=WT('opening','мес')-.1,v=t>=ts?30:Math.max(30,Math.round(99-(t-13.1)/(ts-13.1)*69)),ds=String(v).padStart(2,'0'),ph=(t*14)%1;
  for(let i=0;i<2;i++){const x=cx-170+i*340,y=cy+20,w=300,h=420;c.fillStyle='#1c1d22';RR(c,x-w/2,y-h/2,w,h,20);c.fill();c.fillStyle='#e8e2d4';c.font='900 360px Mont';c.fillText(ds[i],x,y+128);
    c.fillStyle='#0e0f12';c.fillRect(x-w/2,y-4,w,8);if(t<ts){c.fillStyle='rgba(0,0,0,.35)';c.fillRect(x-w/2,y-h/2,w,h/2*ph);}}
  const dk=cl((t-ts)/.25);c.globalAlpha=dk;c.fillStyle='#ffd23f';c.font='900 96px Mont';c.fillText('ДНЕЙ',cx,cy+340);c.globalAlpha=1;c.textAlign='left';};
// 10 · касса (кассовый аппарат): ящик вылетает — пусто, на дне дыра
function hole31(c,x,y,r,t){c.save();c.translate(x,y);c.fillStyle=RG(c,0,0,0,r,[[0,'#000'],[.7,'#050407'],[1,'rgba(20,10,8,0)']]);c.beginPath();c.ellipse(0,0,r,r*.6,0,0,TAU);c.fill();
  c.strokeStyle='rgba(255,140,60,.25)';c.lineWidth=4;for(let i=0;i<4;i++){c.beginPath();c.ellipse(0,0,r*(.3+i*.18),r*.6*(.3+i*.18),t*2+i,0,Math.PI*1.2);c.stroke();}c.restore();}
DX.till=(c,t,u)=>{g1soft(c,14,.45,b=>g1club(b,t,{neon:0}));c.fillStyle=LG(c,0,1300,0,HH,[[0,'#3a281c'],[1,'#1a110b']]);c.fillRect(0,1300,WW,HH);
  const td=WT('till','касс')-.05,dk=E.outB(cl((t-td)/.3)),hk=cl((t-WT('till','дыр')+.05)/.4);
  // корпус
  c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.ellipse(540,1330,430,50,0,0,TAU);c.fill();
  c.fillStyle='#c8c2b4';c.beginPath();c.moveTo(150,1320);c.lineTo(930,1320);c.lineTo(860,760);c.lineTo(220,760);c.closePath();c.fill();c.fillStyle='#ded8ca';c.beginPath();c.moveTo(220,760);c.lineTo(860,760);c.lineTo(840,700);c.lineTo(240,700);c.closePath();c.fill();
  // табло
  c.fillStyle='#2a2c30';RR(c,420,520,240,190,14);c.fill();c.fillStyle='#0f2a14';RR(c,440,545,200,100,8);c.fill();c.fillStyle='#5dff7a';c.font='600 56px JBM';c.textAlign='center';c.fillText('0.00',540,615);
  // клавиши
  for(let r=0;r<4;r++)for(let k=0;k<5;k++){const x=290+k*104+r*6,y=800+r*95;c.fillStyle=k===4?(r<2?'#c8343c':'#2f8a4a'):'#f2efe6';RR(c,x,y,82,70,12);c.fill();c.fillStyle='rgba(0,0,0,.15)';c.fillRect(x,y+60,82,10);
    if(k<4){c.fillStyle='#333';c.font='700 32px Man';c.fillText(String((r*4+k+1)%10),x+41,y+46);}}
  c.fillStyle='#ece6d6';c.beginPath();c.moveTo(270,700);c.lineTo(330,700);c.lineTo(330,600);c.lineTo(270,620);c.closePath();c.fill();c.textAlign='left';
  // ящик выезжает к нам
  const dy=lp(0,330,dk),sc=lp(1,1.18,dk);c.save();c.translate(540,1250+dy);c.scale(sc,sc);
  c.fillStyle='#8a8476';c.beginPath();c.moveTo(-380,-30);c.lineTo(380,-30);c.lineTo(420,40-dy*.6);c.lineTo(-420,40-dy*.6);c.closePath();c.fill();
  if(dk>.05){c.fillStyle='#2a2620';c.fillRect(-370,-30-dy*.55,740,dy*.55);for(let i=1;i<5;i++){c.fillStyle='#3a352c';c.fillRect(-370+i*148,-30-dy*.55,10,dy*.55);}
    if(hk>0)hole31(c,0,-30-dy*.3,lp(10,240,E.outC(hk)),t);}
  c.fillStyle='#b4ae9e';RR(c,-400,-30,800,150,16);c.fill();c.fillStyle='#6a6458';RR(c,-60,30,120,22,8);c.fill();c.restore();};
// 11 · дыра: купюры затягивает, «−600 000 $»
DX.hole=(c,t,u)=>{c.fillStyle=RG(c,540,960,0,1300,[[0,'#000'],[.5,'#140806'],[1,'#2a1208']]);c.fillRect(0,0,WW,HH);
  c.save();c.translate(540,960);for(let i=0;i<7;i++){c.strokeStyle=`rgba(255,120,50,${.06+i*.015})`;c.lineWidth=30-i*3;c.beginPath();for(let a=0;a<TAU*3;a+=.1){const r=40+a*55+i*8,x=Math.cos(a+t*2.2+i)*r,y=Math.sin(a+t*2.2+i)*r*.8;a?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();}
  for(let i=0;i<14;i++){const p=((t-16)*.55+H1(i))%1,r=lp(900,20,p),a=H1(i*7)*TAU+p*6;c.save();c.translate(Math.cos(a)*r,Math.sin(a)*r*.8);c.rotate(a*2);const s=lp(.5,.04,p);c.scale(s,s);c.globalAlpha=cl((1-p)*3);c.drawImage(F10billTex(),-310,-132);c.restore();}
  c.restore();const k=cl((t-WT('hole','шест')+.05)/.3);g1num(c,'−600 000 $',820,{k,s:170,max:780,col:'#ff3b30',cap:'В КАССЕ КЛУБА',cs:40});};
// 12 · Вадим в VIP
DX.vadim=(c,t,u)=>{g1vip(c,t);c.save();c.globalCompositeOperation='screen';g1glow(c,200,600,500,'#ff5ab0',.25);g1glow(c,900,700,500,'#6ab0ff',.25);c.restore();
  per(c,'vadim',540,1820,1400);c.fillStyle=LG(c,0,1500,0,HH,[[0,'rgba(10,8,20,0)'],[1,'rgba(10,8,20,.75)']]);c.fillRect(0,1500,WW,420);};
// 13 · «того же, что и ты»: два одинаковых стакана съезжаются; в зеркале за баром — ты и Вадим
function glass31r(c,x,y,s){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle='rgba(0,0,0,.3)';c.beginPath();c.ellipse(0,4,90,14,0,0,TAU);c.fill();
  c.fillStyle='rgba(220,235,245,.22)';c.beginPath();c.moveTo(-85,-180);c.lineTo(85,-180);c.lineTo(75,0);c.lineTo(-75,0);c.closePath();c.fill();
  c.fillStyle='#c97a22';c.beginPath();c.moveTo(-80,-95);c.lineTo(80,-95);c.lineTo(75,-12);c.lineTo(-75,-12);c.closePath();c.fill();c.fillStyle='#e8a040';c.fillRect(-80,-95,160,10);
  c.fillStyle='rgba(240,250,255,.55)';RR(c,-50,-130,58,52,8);c.fill();RR(c,6,-118,52,48,8);c.fill();c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-70,-170,10,150);c.restore();}
DX.same=(c,t,u)=>{c.fillStyle='#120c12';c.fillRect(0,0,WW,HH);
  // зеркало
  const mx=90,my=170,mw=900,mh=900;c.save();c.beginPath();c.rect(mx,my,mw,mh);c.clip();g1vip(c,t);per(c,'max',350,my+mh+620,1450);per(c,'vadim',730,my+mh+620,1450);
  c.fillStyle='rgba(150,170,200,.18)';c.fillRect(mx,my,mw,mh);c.fillStyle='rgba(255,255,255,.08)';c.beginPath();c.moveTo(mx+120,my);c.lineTo(mx+260,my);c.lineTo(mx+60,my+mh);c.lineTo(mx-80,my+mh);c.closePath();c.fill();c.restore();
  c.strokeStyle='#6a5a40';c.lineWidth=16;c.strokeRect(mx,my,mw,mh);
  // полки с бутылками под зеркалом
  c.fillStyle='#1c1418';c.fillRect(0,my+mh+10,WW,240);for(let i=0;i<12;i++){c.fillStyle=['#3a6a3a','#8a4a1a','#2a3a6a','#6a1a2a'][i%4];const x=60+i*84,h=120+H1(i)*60;RR(c,x,my+mh+230-h,46,h,10);c.fill();c.fillRect(x+16,my+mh+200-h,14,40);}
  // стойка
  c.fillStyle=LG(c,0,1330,0,HH,[[0,'#3a2418'],[1,'#140b07']]);c.fillRect(0,1330,WW,HH);c.fillStyle='rgba(255,200,150,.3)';c.fillRect(0,1330,WW,8);
  const tc=WT('same','ты')-.05,k=E.ioS(cl((t-18.95)/(tc-18.95))),hit=t>tc?Math.exp(-(t-tc)*12)*Math.sin((t-tc)*70)*6:0;
  glass31r(c,lp(-150,428,k)-hit,1560,1.25);glass31r(c,lp(1230,652,k)+hit,1560,1.25);
  if(t>tc&&t<tc+.5){c.save();c.globalCompositeOperation='screen';g1glow(c,540,1400,160*(1-(t-tc)*2),'#fff2c8',.9);c.restore();}};
// 14 · переводы: по 300 000 $ от тебя и от Вадима
DX.invest=(c,t,u)=>{scr31(c,t,{noclock:1,bg:'#f2f2f6'});c.fillStyle='#111';c.font='800 64px Man';c.fillText('Переводы',60,220);c.fillStyle='#8a8a92';c.font='600 32px Man';c.fillText('банк «Мегаполис»',60,270);
  const row=(y,who,col,ch,k)=>{if(k<=0)return;const e=E.outB(cl(k));c.save();c.translate((1-e)*300,0);c.globalAlpha=cl(k*2);c.fillStyle='#fff';RR(c,40,y,1000,300,36);c.fill();
    ava31(c,130,y+90,48,ch,col);c.fillStyle='#111';c.font='800 40px Man';c.fillText(who,210,y+80);c.fillStyle='#8a8a92';c.font='600 30px Man';c.fillText('→ Клуб Миши',210,y+125);
    c.fillStyle='#111';c.font='900 92px Mont';c.fillText('−300 000 $',90,y+250);const ok=cl((k-.5)*3);if(ok>0){c.fillStyle='#34c759';c.beginPath();c.arc(960,y+215,40*E.outB(ok),0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=9;c.beginPath();c.moveTo(942,y+215);c.lineTo(956,y+230);c.lineTo(980,y+200);c.stroke();}c.restore();};
  row(360,'Ты','#3a6ae0','Т',cl((t-WT('invest','вкла')+.1)/.4));row(720,'Вадим','#34c759','В',cl((t-WT('invest','трис')+.1)/.4));
  const tk=cl((t-WT('invest','тыс')-.15)/.3);if(tk>0){c.globalAlpha=tk;c.fillStyle='#111';c.font='800 44px Man';c.fillText('Итого в клуб:',60,1160);c.font='900 120px Mont';c.fillStyle='#e8202a';c.fillText('600 000 $',60,1300);c.globalAlpha=1;}};
// 15 · все чего-то хотят: над каждым по очереди включается прожектор
DX.all=(c,t,u)=>{c.fillStyle='#07070a';c.fillRect(0,0,WW,HH);c.fillStyle='#0d0d12';c.fillRect(0,1600,WW,HH);
  const L=[['boss',200,22.7],['misha',540,23.0],['vadim',880,23.3]];
  for(const [w,x,ta] of L){const on=cl((t-ta)/.08);c.save();c.globalCompositeOperation='screen';c.globalAlpha=on;c.fillStyle=LG(c,0,0,0,1650,[[0,'rgba(255,230,190,.05)'],[1,'rgba(255,230,190,.3)']]);
      c.beginPath();c.moveTo(x-70,0);c.lineTo(x+70,0);c.lineTo(x+250,1650);c.lineTo(x-250,1650);c.closePath();c.fill();c.fillStyle=RG(c,x,1640,0,260,[[0,'rgba(255,230,190,.5)'],[1,'rgba(255,230,190,0)']]);c.beginPath();c.ellipse(x,1640,260,50,0,0,TAU);c.fill();c.restore();
    c.save();per(c,w,x,1650,980);c.restore();if(on<1){c.save();c.globalAlpha=(1-on)*.92;c.fillStyle='#07070a';c.fillRect(x-200,600,400,1100);c.restore();}}};
// 16 · терминал: чёрная карта, «ОПЛАЧЕНО»
DX.pay=(c,t,u)=>{g1soft(c,14,.5,b=>{g1grad(b,[[0,'#2a1020'],[1,'#0a0608']]);for(let i=0;i<16;i++){b.fillStyle=['#3a6a3a','#8a4a1a','#2a3a6a','#6a1a2a','#c8a040'][i%5];const x=30+i*66,h=150+H1(i)*90;RR(b,x,700-h,44,h,10);b.fill();}
    b.save();b.globalCompositeOperation='screen';g1glow(b,540,300,500,'#ff4aa0',.4);b.restore();});
  c.fillStyle=LG(c,0,1250,0,HH,[[0,'#2a1810'],[1,'#0e0805']]);c.fillRect(0,1250,WW,HH);
  const tt=WT('pay','всё')-.1,k=E.ioS(cl((t-24.25)/(tt-24.25))),paid=t>tt+.25;
  c.save();c.translate(540,1050);c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.ellipse(0,470,260,40,0,0,TAU);c.fill();c.fillStyle='#24262b';RR(c,-230,-420,460,880,60);c.fill();
  c.fillStyle=paid?'#123a1c':'#0d1a26';RR(c,-180,-360,360,330,20);c.fill();c.fillStyle='#fff';c.textAlign='center';
  if(paid){c.fillStyle='#34c759';c.beginPath();c.arc(0,-230,60,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=12;c.beginPath();c.moveTo(-26,-230);c.lineTo(-6,-208);c.lineTo(30,-252);c.stroke();c.fillStyle='#fff';c.font='800 44px Man';c.fillText('ОПЛАЧЕНО',0,-100);}
  else{c.font='600 30px Man';c.fillText('СУММА',0,-290);c.font='900 72px Mont';c.fillText('48 500 ₽',0,-200);c.font='600 28px Man';c.fillText('приложите карту',0,-120);}
  for(let r=0;r<4;r++)for(let i=0;i<3;i++){c.fillStyle='#3a3c42';RR(c,-150+i*110,30+r*95,80,70,12);c.fill();}c.textAlign='left';c.restore();
  // карта
  const cx=lp(1150,560,k),cy=lp(250,820,k)-(paid?Math.min(1,(t-tt-.25)/.4)*180:0),r=lp(.6,-.2,k);c.save();c.translate(cx,cy);c.rotate(r);c.fillStyle='rgba(0,0,0,.35)';RR(c,-235,-140,480,300,26);c.fill();
  c.fillStyle='#121216';RR(c,-240,-150,480,300,26);c.fill();c.fillStyle='rgba(255,255,255,.06)';RR(c,-240,-150,480,140,26);c.fill();c.fillStyle='#c9a24a';RR(c,-180,-60,80,60,10);c.fill();
  c.fillStyle='#e8e2d4';c.font='800 34px Man';c.fillText('BLACK',100,110);c.restore();
  if(t>tt&&t<tt+.5){c.strokeStyle=`rgba(120,200,255,${1-(t-tt)*2})`;c.lineWidth=6;for(let i=1;i<4;i++){c.beginPath();c.arc(540,850,i*60*(1+(t-tt)*2),-.8,.8);c.stroke();}}};
// 17 · ночная Тверская своими глазами, веки закрываются
DX.blind=(c,t,u)=>{const k=E.ioS(cl(u*1.1));P11.tver(c,t,{E:[lp(1050,1250,k),lp(-175,-168,k),lp(0,2600,k)],T:[lp(200,900,k),lp(-1500,-400,k),lp(16000,5200,k)]});
  c.fillStyle='rgba(10,20,60,.2)';c.fillRect(0,0,WW,HH);const cl0=cl((t-26.55)/.6),op=1-E.inQ(cl0);
  if(op<1){const yt=lp(980,-120,op),yb=lp(960,2060,op);c.fillStyle='#000';c.beginPath();c.moveTo(-50,-50);c.lineTo(1130,-50);c.lineTo(1130,yt+60);c.quadraticCurveTo(540,yt-140,-50,yt+60);c.closePath();c.fill();
    c.beginPath();c.moveTo(-50,1970);c.lineTo(1130,1970);c.lineTo(1130,yb-60);c.quadraticCurveTo(540,yb+140,-50,yb-60);c.closePath();c.fill();}};
DX.title=(c,t,u)=>{c.fillStyle='#050507';c.fillRect(0,0,WW,HH);const lt=t-27.3,k=E.outC(cl(lt/.5));c.save();c.translate(540,920);const s=lp(1.25,1,k);c.scale(s,s);c.globalAlpha=k;
  c.textAlign='center';c.font='900 170px Mont';c.fillStyle='#ffffff';c.fillText('ДУХLESS',0,0);c.restore();
  c.globalAlpha=cl((lt-.4)/.3);c.fillStyle='#ffd23f';c.fillRect(540-160,980,320,5);c.font='700 40px Man';c.textAlign='center';c.letterSpacing='10px';c.fillText('01 · ВСЕ ХОТЯТ',540,1060);c.letterSpacing='0px';c.textAlign='left';c.globalAlpha=1;};

/* ================= монтаж: кадр в буфер, камера, переходы ================= */
let DLB=null;function dlBuf(i){if(!DLB)DLB=[mkc(W,H),mkc(W,H),mkc(W,H),mkc(W,H)];const x=DLB[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
const DLK=[[4.2,8],[10.2,6],[11.3,8],[14.7+.5,12],[16.0,14],[19.6,6],[22.7,9],[23.0,9],[23.3,9],[24.2,8]];
function dlShake(t){let x=0,y=0;for(const [te,a] of DLK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*9);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te);}return [x,y];}
function dlShot(c,i,t){const [a,name]=DLS[i],b=DLS[i+1][0],u=cl((t-a)/(b-a)),q=DLC[name]||[1,1.06,540,960,0,0,0,0],e=E.ioS(u),h=c2hh(t,.3),sk=dlShake(t);
  const z=lp(q[0],q[1],e),r=lp(q[4],q[5],e),A=dlBuf(i%2);A.save();DX[name](A,t,u);A.restore();reset(A);
  c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);c.translate(q[2]+h[0]+sk[0]+lp(q[8]||0,q[6],e),q[3]+h[1]+sk[1]+lp(0,q[7],e));c.rotate(r);c.scale(z,z);c.translate(-q[2],-q[3]);c.drawImage(A.canvas,0,0);c.restore();}
let DLM=null;function dlMid(){if(!DLM)DLM=[mkc(W,H),mkc(W,H)];return DLM;}
function dlWhip(c,i0,t,tc,vert){const d=.14,p=cl((t-(tc-d))/(2*d)),D=vert?H:W,s=D*E.ioC(p),v=D*(E.ioC(cl(p+.02))-E.ioC(cl(p-.02)))/.04/(2*d);
  const [MA,MB]=dlMid();dlShot(MA.getContext('2d'),i0,t);dlShot(MB.getContext('2d'),i0+1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(320,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(MA,0,o);c.drawImage(MB,0,o+H);}else{c.drawImage(MA,o,0);c.drawImage(MB,o+W,0);}}c.globalAlpha=1;}
function dlZoom(c,i0,t,tc){const d=.22,p=cl((t-(tc-d))/(2*d)),[MA,MB]=dlMid();dlShot(MA.getContext('2d'),i0,t);dlShot(MB.getContext('2d'),i0+1,t);
  const za=lp(1,3.2,E.inC(cl(p*2))),zb=lp(.55,1,E.outC(cl(p*2-1)));c.fillStyle='#000';c.fillRect(0,0,W,H);
  if(p<.5){c.save();c.translate(540,960);c.scale(za,za);c.translate(-540,-960);c.filter=`blur(${(p*2*14).toFixed(1)}px)`;c.drawImage(MA,0,0);c.restore();}
  else{c.save();c.translate(540,960);c.scale(zb,zb);c.translate(-540,-960);c.filter=`blur(${((1-p)*2*14).toFixed(1)}px)`;c.drawImage(MB,0,0);c.restore();}
  c.fillStyle=`rgba(255,240,220,${.45*Math.exp(-Math.pow((p-.5)*7,2))})`;c.fillRect(0,0,W,H);}
// HUD: место слева сверху (без года), внизу — тонкая строка главы
function dlHud(c,t,loc){if(!loc||t>=27.3)return;c.save();reset(c);c.fillStyle=LG(c,0,0,0,200,[[0,'rgba(4,6,10,.55)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,200);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();c.font='700 28px Man';c.letterSpacing='2px';c.fillStyle='rgba(255,255,255,.92)';c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=10;c.fillText(loc,82,102);
  c.shadowBlur=0;c.font='700 22px Man';c.letterSpacing='4px';c.fillStyle='rgba(255,255,255,.55)';c.fillText('ДУХLESS · 01 / ВСЕ ХОТЯТ',60,1858);c.fillStyle='rgba(255,255,255,.15)';c.fillRect(60,1872,960,3);c.fillStyle='#ffd23f';c.fillRect(60,1872,960*cl(t/27.3),3);
  c.letterSpacing='0px';c.restore();}
// субтитры: мельче, место — у каждого кадра своё (не на главном предмете)
function dlSubs(c,t){const ch=DLCH.find(g=>t>=g[0].a-.05&&t<g[g.length-1].b+.12);if(!ch)return;const y=DLS[ch[0].shot][5]||1560;
  c.save();reset(c);c.font='900 64px Mont';const sp=20,ws=ch.map(w=>({s:w.t.toUpperCase(),on:t>=w.a-.02,key:w.acc,a:w.a})),m=ws.map(w=>c.measureText(w.s).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,940/tot);
  const pop=1+.05*Math.exp(-Math.max(0,t-ch[0].a)*20);c.translate(540,y);c.scale(sc*pop,sc*pop);let x=-tot/2;c.textBaseline='middle';c.lineJoin='round';c.textAlign='center';
  ws.forEach((w,i)=>{c.lineWidth=12;c.strokeStyle='rgba(6,8,12,.92)';c.strokeText(w.s,x+m[i]/2,0);c.fillStyle=w.on?(w.key?'#ffd23f':'#ffffff'):'rgba(205,210,218,.6)';c.fillText(w.s,x+m[i]/2,0);x+=m[i]+sp;});c.restore();}

CLIP.init=async()=>{await DUH31.readyB;F10billTex();g1villTex(false);};
CLIP.draw=(c,t,fi)=>{D31.t=t;let i=0;while(i+2<DLS.length&&t>=DLS[i+1][0])i++;const [a,,loc]=DLS[i],tn=DLS[i+1][0],Tn=DLS[i+1][4],Tc=DLS[i][4];
  const wh=T=>T==='whip'||T==='whipv';
  if(wh(Tn)&&t>tn-.14&&i+2<DLS.length)dlWhip(c,i,t,tn,Tn==='whipv');else if(wh(Tc)&&t<a+.14)dlWhip(c,i-1,t,a,Tc==='whipv');
  else if(Tn==='zoom'&&t>tn-.22)dlZoom(c,i,t,tn);else if(Tc==='zoom'&&t<a+.22)dlZoom(c,i-1,t,a);
  else if(Tc==='cut'&&t<a+.16){const [MA]=dlMid();dlShot(MA.getContext('2d'),i,t);const z=1+.07*Math.pow(1-(t-a)/.16,2);c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(MA,0,0);c.restore();}
  else dlShot(c,i,t);
  if(Tc==='flash'&&t<a+.2){c.fillStyle=`rgba(255,250,244,${.8*Math.pow(1-(t-a)/.2,2)})`;c.fillRect(0,0,W,H);}
  reset(c);vignette(c,.35);dlHud(c,t,loc);dlSubs(c,t);grain(c,fi||0,.04);
  if(t>29.5){c.fillStyle=`rgba(0,0,0,${(t-29.5)/.5})`;c.fillRect(0,0,W,H);}};
