"use strict";
/* dl30 — «Духless», проба 30 с в трёх видах людей (04.12, Андрей: «пробный тест 30 секунд… стиль повествования — Династия:
   что говорится, то показывается, быстрая смена кадров, перспектива, режиссура»).
   Кадры:  node render.mjs dl30 A|B|C <папка> shots t1,…     Ролик: N=900 NW=3 node render.mjs dl30 A|B|C out.mp4
   A — Макс другого Claude (duh8, anime-cel, лицо переделано), B — люди «Александра» (bust8 / man8 в костюмах),
   C — простая мультяшка как в примере Андрея (dl30c.js).
   Сюжет — утверждённая глава 01 «Все хотят» (dlx8/syuzhet-UTVERZHDEN-29.11.md), слово в слово, без голоса (субтитры).
   Вещи и места — из ch01v7 (уровень v15); люди подменяются через bust7. На каждый кадр — своя камера и свой переход:
   это главный урок «Александра» (там была смена слайдов, у Династии — движение). */
const DL={st:(Q.get('style')||'C').toUpperCase()};
// ---------- кадры: [начало, имя, место для HUD, фраза (ключевое — *слово*), переход В этот кадр] ----------
const DLS=[
  [0.00,'city','06:40 · МОСКВА-СИТИ','',null],
  [1.00,'eye','06:40 · МОСКВА-СИТИ','Ты открываешь *глаза*','zoom'],
  [1.85,'meet','09:14 · БАНК «МЕГАПОЛИС»','а все вокруг','blink'],
  [2.85,'three','09:15 · БАНК «МЕГАПОЛИС»','уже чего-то от тебя *хотят*','whip'],
  [4.30,'boss','19:05 · КАБИНЕТ ШЕФА','*Шеф* хочет твою подпись','cut'],
  [5.90,'pension','19:05 · КАБИНЕТ ШЕФА','последний кредит перед *пенсией*','whipv'],
  [7.45,'paradise','19:06 · КАБИНЕТ ШЕФА','посёлок «*Рай* *миллионеров*»','zoom'],
  [9.05,'notlook','19:06 · КАБИНЕТ ШЕФА','Ты подписываешь','cut'],
  [10.20,'sign','19:06 · КАБИНЕТ ШЕФА','не *глядя*','cut'],
  [11.30,'misha','23:40 · КЛУБ МИШИ · ВИП','Друг *Миша* хочет твои деньги','whip'],
  [13.15,'opening','23:41 · КЛУБ МИШИ','до открытия клуба *месяц*','whipv'],
  [14.75,'till','23:52 · КЛУБ МИШИ','а в кассе *дыра*','cut'],
  [16.05,'hole','23:52 · КЛУБ МИШИ','в шестьсот тысяч *долларов*','flash'],
  [17.65,'vadim','23:58 · КЛУБ МИШИ · ВИП','Лучший друг *Вадим*','whip'],
  [18.95,'same','23:58 · КЛУБ МИШИ · ВИП','хочет того же, что и *ты*','cut'],
  [20.45,'invest','00:04 · КЛУБ МИШИ · ВИП','и вы вкладываете по *триста* тысяч','whipv'],
  [22.65,'all','00:30 · МОСКВА','Все чего-то *хотят*','flash'],
  [24.30,'pay','01:20 · БАР VELVET','и ты за *всё* платишь','whip'],
  [25.90,'blind','03:47 · ТВЕРСКАЯ','не *глядя*','cut'],
  [27.30,'title','','',null],
  [30.00,'end','','',null]];
const DLT=30;
// камера кадра поверх сцены: [зум от, зум до, центр x, центр y, поворот от, поворот до, сдвиг x до, сдвиг y до]
const DLC={city:[1,2.7,640,900,-.02,.03,0,0],eye:[1.08,1.0,540,980,.02,0,0,0],meet:[1.0,1.18,540,980,0,0,0,30],three:[1.02,1.08,540,960,0,0,0,0],
  boss:[1.0,1.22,540,800,-.015,.01,0,40],pension:[1.25,1.0,560,900,.03,-.01,-30,0],paradise:[1.0,1.35,540,1000,0,.02,0,-40],notlook:[1.15,1.0,560,900,-.02,.01,40,0],
  sign:[1.0,1.25,500,1250,.0,-.03,0,0],misha:[1.0,1.18,520,820,.02,-.01,-30,0],opening:[1.3,1.0,540,700,0,0,0,0],till:[1.0,1.3,540,1000,0,.02,0,0],
  hole:[1.0,1.12,540,820,0,0,0,0],vadim:[1.15,1.0,560,820,-.02,.01,30,0],same:[1.0,1.12,540,900,0,0,0,0],invest:[1.0,1.2,540,1000,.02,-.02,0,0],
  all:[1.45,1.0,540,1150,0,0,0,0],pay:[1.0,1.22,520,980,0,.02,0,0],blind:[1.0,1.12,540,960,0,0,0,0],title:[1.06,1.0,540,960,0,0,0,0]};
// кадры ch01v7, которые берём: время их ролика [a,b] — сцена получает то же положение внутри кадра
const DL7={meet:[2.14,3.33],boss:[4.8,5.9],pension:[5.9,7.34],paradise:[7.34,8.6],sign:[8.6,10.4],misha:[10.4,12.06],opening:[12.06,14],till:[14,15.25],
  hole:[15.25,16.8],vadim:[16.8,18.13],invest:[19.4,21.6],pay:[22.94,24.48]};
const DLF={city:{warm:'#ffb878',cool:'#2a3a6a',ga:.14,vig:.55,bloom:.2},eye:{warm:'#ffd8b0',cool:'#4a5a7a',ga:.12,vig:.6,bloom:.16},three:{warm:'#ffcf98',cool:'#2a3050',ga:.1,vig:.5,bloom:.1},
  notlook:{warm:'#ffb46a',cool:'#2a2a4a',ga:.15,vig:.6,bloom:.18},same:{warm:'#ffb050',cool:'#3a2440',ga:.15,vig:.55,bloom:.22},all:{warm:'#ffb878',cool:'#2a2030',ga:.14,vig:.62,bloom:.16},
  blind:{warm:'#7fb6ff',cool:'#0e1a34',ga:.15,vig:.66,bloom:.2},title:{warm:'#ffd9a0',cool:'#101018',ga:.1,vig:.7,bloom:.25}};

// ---------- слова и время: слоги → длительность, внутри кадра ----------
const DLW=[];{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюяaeiouy]/gi)||[]).length);
  for(let i=0;i<DLS.length-1;i++){const [t0,,,ph]=DLS[i],t1=DLS[i+1][0];if(!ph)continue;const ws=ph.split(' ').map(w=>({t:w.replace(/\*/g,''),acc:/\*/.test(w),s:syl(w)}));
    const a=t0+.12,b=t1-.18,S=ws.reduce((q,w)=>q+w.s+.6,0);let x=a;for(const w of ws){const d=(b-a)*(w.s+.6)/S;DLW.push({...w,a:x,b:x+d,shot:i});x+=d;}}}
// куски субтитров по 1–3 слова
const DLCH=[];{let cur=[];for(let i=0;i<DLW.length;i++){const w=DLW[i];cur.push(w);const nx=DLW[i+1];if(!nx||nx.shot!==w.shot||cur.length>=3||(cur.length>=2&&w.t.length+cur[0].t.length>12)||/[,:—]$/.test(w.t)){DLCH.push(cur);cur=[];}}}

// ---------- люди: один интерфейс на три вида ----------
// STY.face(c,who,x,y,s,t,o) — голова крупно (s — высота головы); STY.bust(...) — по пояс; STY.full(c,who,x,y,h,t,o) — целиком, стопы в (x,y)
const STY={C:{face:(c,w,x,y,s,t,o)=>CC.head(c,w,x,y,s,o),bust:(c,w,x,y,s,t,o)=>CC.bust(c,w,x,y,s,t,o),full:(c,w,x,y,h,t,o)=>CC.full(c,w,x,y,h,t,o)},B:STYB,A:STYA};
const CH=()=>STY[DL.st]||STY.C;
// ch01v7 рисует людей через bust7(c,x,y,s,fn,P) — подменяем на выбранный вид
const DLWHO=new Map();
bust7=function(c,x,y,s,fn,P){const JK={'#1e222b':'boss','#3a3f4a':'col1','#23272f':'col2','#2b3446':'col3'},who=fn===c2misha?'misha':fn===vadim7?'vadim':(JK[P.jk&&P.jk.c]||'max'),blink=(P.open??1)<.2;
  const mood=P.smile?'smirk':who==='misha'?'smirk':'neutral';
  CH().bust(c,who,x+(P.dx||0)*s*2,y-10.4*s,24*s,DL.t,{talk:P.talk||0,open:blink?0:1,mood,look:[cl(P.look||0,-1,1)*2,0],tilt:(P.tilt||0)+(P.nod||0)*.04,pose:P.talk>.1?'talk':'stand'});};

// ---------- новые кадры ----------
const DX={};
DX.city=(c,t,u)=>{c.fillStyle=LG(c,0,0,0,H,[[0,'#18233f'],[.45,'#5a5f86'],[.7,'#e59a6e'],[.82,'#ffcf96'],[1,'#3a2a30']]);c.fillRect(0,0,W,H);
  glowDot(c,250,1340,700,'#ffd9a0',.55);glowDot(c,250,1340,220,'#fff4d8',.9);
  cityFar(c,1420,{col:'#2a2a3e',seed:3});c.save();c.globalAlpha=.85;cityDay11(c,560,1500,1.15);c.restore();
  c.fillStyle=LG(c,0,1300,0,1550,[[0,'rgba(255,190,140,0)'],[1,'rgba(255,190,140,.35)']]);c.fillRect(0,1300,W,250);
  // ближняя жилая башня: окна, одно светится — туда летим
  c.fillStyle='#14151d';c.fillRect(470,560,340,1400);for(let r=0;r<34;r++)for(let k=0;k<6;k++){const on=H1(r*7+k)>.78,me=r===8&&k===3;c.fillStyle=me?'#ffd7a0':on?'rgba(255,200,140,.55)':'rgba(120,140,180,.18)';c.fillRect(486+k*54,580+r*40,38,26);}
  glowDot(c,656,915,90,'#ffcf90',.7);c.fillStyle=LG(c,0,1500,0,H,[[0,'rgba(20,16,24,.0)'],[1,'rgba(20,16,24,.9)']]);c.fillRect(0,1500,W,H-1500);
  dyDust(c,t,30,'#ffd9a0',3,.7);};
function dlRoom(c,t,warm){c.fillStyle=LG(c,0,0,0,H,[[0,warm?'#3a2a24':'#1c2230'],[1,warm?'#120c0a':'#08090d']]);c.fillRect(0,0,W,H);
  c7soft(c,24,x=>{x.save();x.globalCompositeOperation='screen';x.fillStyle=RG(x,860,520,0,700,[[0,'rgba(255,214,170,.6)'],[1,'rgba(255,214,170,0)']]);x.fillRect(0,0,W,H);
    for(let i=0;i<5;i++){x.fillStyle=`rgba(255,226,190,${.12+.05*i})`;x.fillRect(680+i*80,0,40,1100);}x.restore();});}
DX.eye=(c,t,u)=>{dlRoom(c,t,true);const op=c2k(t,[[1.0,0],[1.12,0],[1.2,.45],[1.28,.08],[1.34,.1],[1.5,1]]);
  // лёжа: голова чуть наклонена, свет из окна справа
  CH().face(c,'max',520,1060,1650,t,{open:op,look:[.15,-.1],tilt:-.08,mood:'neutral',xcu:1});
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,980,500,0,800,[[0,'rgba(255,220,180,.35)'],[1,'rgba(255,220,180,0)']]);c.fillRect(0,0,W,H);c.restore();
  if(op<1)c7lids(c,cl(op*1.6),14);};
DX.three=(c,t,u)=>{c.fillStyle='#0a0a0e';c.fillRect(0,0,W,H);const R=[['boss',2.92,'#2a1c14','#ff9a52','ШЕФ — ПОДПИСЬ',-1],['misha',3.35,'#24102a','#ff5ab0','МИША — ДЕНЬГИ',1],['vadim',3.8,'#122030','#7ac0ff','ВАДИМ — ДОЛЯ',-1]],bh=H/3;
  R.forEach(([w,ta,bg,ac,lab,sd],i)=>{const k=eo(cl((t-ta)/.28));if(k<=0)return;const y0=i*bh,dx=(1-k)*W*sd;c.save();c.beginPath();c.rect(0,y0,W,bh);c.clip();c.translate(dx,0);
    c.fillStyle=LG(c,0,y0,0,y0+bh,[[0,bg],[1,'#050507']]);c.fillRect(-W,y0,3*W,bh);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sd<0?880:200,y0+bh*.3,0,520,[[0,rgba(ac,.45)],[1,rgba(ac,0)]]);c.fillRect(-W,y0,3*W,bh);c.restore();
    const tl=t-ta;CH().bust(c,w,sd<0?380:700,y0+bh*.52,bh*.55,t,{talk:tl>.15&&tl<.9?.5+.5*Math.sin(tl*22):0,mood:w==='boss'?'neutral':'smirk',look:[sd<0?.5:-.5,0],pose:'talk'});
    tag3(c,lab,sd<0?820:250,y0+bh*.86,{s:24,a:cl((tl-.1)/.2)});c.restore();
    c.fillStyle='rgba(255,255,255,.18)';c.fillRect(0,y0+bh-2,W,4);});};
DX.notlook=(c,t,u)=>{c7soft(c,8,x=>{c1city(x,1000,false,11);x.save();x.globalCompositeOperation='screen';x.drawImage(bokeh('nlb',W,1100,40,['#ffb35a','#ff8a4a','#ffd9a0'],16,70,5,3),0,0);x.restore();});
  c.fillStyle='rgba(20,12,8,.9)';for(const x of [0,540,1080])c.fillRect(x-22,0,44,1300);
  // Макс за столом шефа: смотрит в телефон, а рука подписывает — сам на бумагу не смотрит
  CH().bust(c,'max',560,800,330,t,{pose:'phone',look:[.7,.6],mood:'smirk',open:1});
  const TY=1300;c.save();c.beginPath();c.rect(0,TY,W,H-TY);c.clip();c.drawImage(walnut10(),0,0,700,2200,-100,TY,W+200,1600);c.fillStyle=LG(c,0,TY,0,H,[[0,'rgba(255,190,130,.2)'],[1,'rgba(0,0,0,.6)']]);c.fillRect(0,TY,W,H-TY);c.restore();
  c.save();c.translate(470,1560);c.rotate(-.08);c.fillStyle='#f2ede2';c.fillRect(-240,-110,480,600);c.fillStyle='#16181d';c.fillRect(-190,-60,260,12);for(let i=0;i<7;i++)c.fillRect(-190,-20+i*30,360,5);
  const sg=cl((t-9.4)/.7);c.strokeStyle='#14184a';c.lineWidth=5;c.lineCap='round';c.beginPath();for(let i=0;i<=40*sg;i++){const a=i/40,px=-150+a*260,py=250+Math.sin(a*22)*14-a*10;i?c.lineTo(px,py):c.moveTo(px,py);}c.stroke();
  const pa=-150+sg*260,pyy=250+Math.sin(sg*22)*14-sg*10;c.translate(pa,pyy);c.rotate(-.7);c.fillStyle='#14161a';RR(c,-10,-230,20,230,10);c.fill();c.fillStyle='#d8b45a';c.fillRect(-10,-150,20,14);c.restore();
  beam(c,150,1080,0,1.1,700,'#ffd9a0',.45);};
DX.same=(c,t,u)=>{c.fillStyle='#0c070c';c.fillRect(0,0,W,H);const k=eio(cl((t-18.95)/.35)),sl=lp(W,540,k);
  const half=(x0,x1,w,bg,ac,flip)=>{c.save();c.beginPath();c.rect(x0,0,x1-x0,H);c.clip();c.fillStyle=LG(c,0,0,0,H,[[0,bg],[1,'#050306']]);c.fillRect(0,0,W,H);
    c.save();c.globalCompositeOperation='screen';c.drawImage(bokeh('sm'+w,W,H,22,[ac,'#ffffff'],20,90,w==='max'?3:9,0),0,0);c.restore();
    const cx=(x0+x1)/2,tl=t-18.95;CH().bust(c,w,cx+(flip?-20:20),900,300,t,{mood:'smirk',look:[flip?.6:-.6,0],talk:tl>.6&&tl<1.2&&w==='vadim'?.5+.5*Math.sin(tl*20):0,pose:'cross'});c.restore();};
  half(0,sl,'max','#1a1028','#ffb35a',false);half(sl,W,'vadim','#10202e','#7ac0ff',true);
  c.fillStyle='#ffd27a';c.fillRect(sl-3,0,6,H);glowDot(c,sl,900,300,'#ffcf7a',.4);
  tag3(c,'ТЫ',sl*.5,1340,{s:26,a:cl((t-19.5)/.2)});tag3(c,'ВАДИМ',sl+(W-sl)*.5,1340,{s:26,a:cl((t-19.5)/.2)});
  const eq=cl((t-19.7)/.25);if(eq>0)gold3(c,'=',540,1180,170*eo(eq),{});};
DX.all=(c,t,u)=>{c.fillStyle='#07060a';c.fillRect(0,0,W,H);const lt=t-22.65;
  // круг света сверху на тебя, вокруг из темноты выходят те, кому ты нужен
  c.save();c.globalCompositeOperation='screen';const g=LG(c,540,0,540,1500,[[0,'rgba(255,220,170,.0)'],[.4,'rgba(255,220,170,.18)'],[1,'rgba(255,220,170,.32)']]);c.fillStyle=g;c.beginPath();c.moveTo(420,0);c.lineTo(660,0);c.lineTo(860,1520);c.lineTo(220,1520);c.closePath();c.fill();c.restore();
  c.fillStyle=RG(c,540,1510,0,380,[[0,'rgba(255,220,170,.45)'],[1,'rgba(255,220,170,0)']]);c.beginPath();c.ellipse(540,1510,380,90,0,0,TAU);c.fill();
  const Ps=[['boss',150,1440,560,0],['vadim',930,1440,560,1],['misha',290,1600,640,0],['col2',800,1610,640,1]];
  for(const [w,x0,y,h,fl] of Ps){const k=eo(cl((lt-.1-H1(x0)*.3)/.6)),x=lp(x0+(fl?160:-160),x0,k);c.save();c.globalAlpha=cl(k*1.5);CH().full(c,w,x,y,h,t,{pose:'reach',flip:!fl,mood:'smirk',ph:x0});c.restore();}
  CH().full(c,'max',540,1500,600,t,{pose:'stand',mood:'worry',look:[0,.3]});
  dyDust(c,t,30,'#ffd9a0',7,.6);};
DX.blind=(c,t,u)=>{c.fillStyle='#04060c';c.fillRect(0,0,W,H);const op=c2k(t,[[25.9,1],[26.4,1],[27.0,.25],[27.25,0]]);
  CH().face(c,'max',540,980,1500,t,{open:op,look:[0,.5],mood:'worry',xcu:1});
  c.save();c.globalCompositeOperation='source-atop';c.fillStyle=LG(c,0,0,0,H,[[0,'rgba(10,20,60,.55)'],[.7,'rgba(10,20,60,.15)'],[1,'rgba(80,140,255,.15)']]);c.fillRect(0,0,W,H);c.restore();
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,540,1950,0,1000,[[0,'rgba(90,150,255,.5)'],[1,'rgba(90,150,255,0)']]);c.fillRect(0,0,W,H);c.restore();
  const dk=cl((t-26.9)/.4);c.fillStyle=`rgba(0,0,0,${dk*.85})`;c.fillRect(0,0,W,H);};
DX.title=(c,t,u)=>{c.fillStyle='#050507';c.fillRect(0,0,W,H);const lt=t-27.3,k=eo(cl(lt/.5));
  if(DL.st==='C'){tx(c,'ДУХLESS',540,900,{f:'M',w:900,s:150*lp(1.3,1,k),c:'#ffffff',a:k,glow:'rgba(255,40,40,.7)',gb:40});
    tx(c,'ЧАСТЬ 1 · ВСЕ ХОТЯТ',540,1010,{f:'M',w:800,s:44,c:'#ff3a3a',a:cl((lt-.4)/.3)});}
  else{gold3(c,'ДУХLESS',540,900,150*lp(1.2,1,k),{});tx(c,'01 · ВСЕ ХОТЯТ',540,1030,{f:'J',w:600,s:34,ls:6,c:'rgba(240,240,240,.85)',a:cl((lt-.4)/.3)});}
  dyDust(c,t,40,'#ffd9a0',5,.6);};

// ---------- кадр: сцена в буфер, сверху камера и тряска ----------
let DLB=null;function dlBuf(i){if(!DLB)DLB=[mkc(W,H),mkc(W,H),mkc(W,H),mkc(W,H)];const x=DLB[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
function dlScene(c,i,t){const [a,name]=DLS[i],b=DLS[i+1][0],u=cl((t-a)/(b-a));
  if(DX[name])DX[name](c,t,u);else if(DL7[name]){const [p,q]=DL7[name];c1nofin(()=>C7[name](c,p+u*(q-p),u));}
  fin10(c,t,{...(DLF[name]||C7FIN[name]||{}),gr:0});}
const DLK=[[4.30,10],[10.20,9],[11.3,8],[14.75,12],[16.05,16],[18.95,9],[22.65,12],[24.3,9],[25.9,8]];
function dlShake(t){let x=0,y=0;for(const [te,a] of DLK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*9);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te);}return [x,y];}
function dlShot(c,i,t){const [a,name]=DLS[i],b=DLS[i+1][0],u=cl((t-a)/(b-a)),q=DLC[name]||[1,1.1,540,960,0,0,0,0],e=eio(u),h=c2hh(t,.35),sk=dlShake(t);
  const z=lp(q[0],q[1],e),r=lp(q[4],q[5],e),A=dlBuf(i%2);dlScene(A,i,t);
  c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);c.translate(q[2]+h[0]+sk[0]+lp(0,q[6],e),q[3]+h[1]+sk[1]+lp(0,q[7],e));c.rotate(r);c.scale(z,z);c.translate(-q[2],-q[3]);c.drawImage(A.canvas,0,0);c.restore();}
// переходы: смаз вбок/вверх, проход сквозь (зум), моргание, вспышка, склейка с толчком
let DLM=null;function dlMid(){if(!DLM)DLM=[mkc(W,H),mkc(W,H)];return DLM;}
function dlWhip(c,i0,t,tc,vert){const d=.14,p=cl((t-(tc-d))/(2*d)),D=vert?H:W,s=D*eio(p),v=D*(eio(cl(p+.02))-eio(cl(p-.02)))/.04/(2*d);
  const [MA,MB]=dlMid(),A=MA.getContext('2d'),B=MB.getContext('2d');dlShot(A,i0,t);dlShot(B,i0+1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(320,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(MA,0,o);c.drawImage(MB,0,o+H);}else{c.drawImage(MA,o,0);c.drawImage(MB,o+W,0);}}c.globalAlpha=1;}
function dlZoom(c,i0,t,tc){const d=.22,p=cl((t-(tc-d))/(2*d)),[MA,MB]=dlMid(),A=MA.getContext('2d'),B=MB.getContext('2d');dlShot(A,i0,t);dlShot(B,i0+1,t);
  const za=lp(1,3.2,ei(cl(p*2))),zb=lp(.55,1,eo(cl(p*2-1)));c.fillStyle='#000';c.fillRect(0,0,W,H);
  if(p<.5){c.save();c.translate(540,960);c.scale(za,za);c.translate(-540,-960);c.filter=`blur(${(p*2*14).toFixed(1)}px)`;c.drawImage(MA,0,0);c.restore();}
  else{c.save();c.translate(540,960);c.scale(zb,zb);c.translate(-540,-960);c.filter=`blur(${((1-p)*2*14).toFixed(1)}px)`;c.drawImage(MB,0,0);c.restore();}
  c.fillStyle=`rgba(255,240,220,${.5*Math.exp(-Math.pow((p-.5)*7,2))})`;c.fillRect(0,0,W,H);}
// ---------- HUD и субтитры по видам ----------
function dlSubs(c,t){const ch=DLCH.find(g=>t>=g[0].a-.05&&t<g[g.length-1].b+.12);if(!ch)return;const ws=ch.map(w=>({t:w.t,on:t>=w.a,acc:w.acc}));
  if(DL.st==='C'){c.save();reset(c);const y=1180;font(c,{f:'M',w:900,s:78});const sp=44,m=ws.map(w=>c.measureText(w.t.toUpperCase()).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,960/tot);
    c.translate(540,y);c.scale(sc,sc);let x=-tot/2;c.textBaseline='middle';c.lineJoin='round';
    ws.forEach((w,i)=>{const T=w.t.toUpperCase(),pop=w.on?1+.18*Math.exp(-(t-ch[i].a)*14):1;c.save();c.translate(x+m[i]/2,0);c.scale(pop,pop);c.textAlign='center';
      c.lineWidth=14;c.strokeStyle='rgba(0,0,0,.85)';c.strokeText(T,0,0);c.fillStyle=!w.on?'rgba(255,255,255,.35)':w.acc?(/глядя|дыра|хотят/i.test(w.t)?'#ff3b30':'#ffd23a'):'#ffffff';c.fillText(T,0,0);c.restore();x+=m[i]+sp;});c.restore();}
  else{c.save();reset(c);dySub(c,ws,{y:1250});c.restore();}}
function dlHud(c,t,loc){if(t>=27.3||!loc)return;c.save();reset(c);
  if(DL.st==='C'){const pill=(s,y,f,bg,col)=>{font(c,{f:'M',w:800,s:f});const w=c.measureText(s).width+40;c.fillStyle=bg;RR(c,540-w/2,y-f*.95,w,f*1.75,f*.9);c.fill();c.strokeStyle='rgba(255,255,255,.25)';c.lineWidth=2;c.stroke();tx(c,s,540,y+f*.12,{f:'M',w:800,s:f,c:col});};
    pill('ДУХLESS · ЧАСТЬ 1',120,24,'rgba(10,10,14,.75)','#ffffff');pill(loc.split(' · ').slice(1).join(' · ')+', 2012',178,22,'rgba(10,10,14,.55)','rgba(255,255,255,.9)');}
  else dyHud(c,t,loc,'2012','01 / 04 · ВСЕ ХОТЯТ',t/27.3,'00:00:'+String(Math.floor(t)).padStart(2,'0'));
  c.restore();}
// штамп «НЕ ГЛЯДЯ» и т. п. — наклейка с ударом
const DLST=[[10.55,'НЕ ГЛЯДЯ',540,700,-.12,'#e8202a'],[15.5,'ПУСТО',540,560,.1,'#e8202a'],[26.6,'НЕ ГЛЯДЯ',540,560,-.08,'#e8202a']];
function dlStamp(c,t){for(const [ta,s,x,y,r,col] of DLST){const d=t-ta,end=Math.min(1.4,(DLS.find(q=>q[0]>ta)||[99])[0]-ta);if(d<0||d>end)continue;const k=d<.12?lp(2.2,1,eo(d/.12)):1;c.save();reset(c);c.translate(x,y);c.rotate(r);c.scale(k,k);c.globalAlpha=cl(d/.06)*cl((end-d)/.12);
  font(c,{f:'M',w:900,s:96});const w=c.measureText(s).width+60;c.strokeStyle=col;c.lineWidth=10;RR(c,-w/2,-70,w,140,16);c.stroke();tx(c,s,0,34,{f:'M',w:900,s:96,c:col});c.restore();}}

CLIP.draw=(c,t)=>{DL.t=t;let i=0;while(i+2<DLS.length&&t>=DLS[i+1][0])i++;const [a,name,loc]=DLS[i],tn=DLS[i+1][0],Tn=DLS[i+1][4],Tc=DLS[i][4];
  const wh=T=>T==='whip'||T==='whipv';
  if(wh(Tn)&&t>tn-.14&&i+2<DLS.length)dlWhip(c,i,t,tn,Tn==='whipv');else if(wh(Tc)&&t<a+.14)dlWhip(c,i-1,t,a,Tc==='whipv');
  else if(Tn==='zoom'&&t>tn-.22)dlZoom(c,i,t,tn);else if(Tc==='zoom'&&t<a+.22)dlZoom(c,i-1,t,a);
  else if(Tc==='cut'&&t<a+.16){const [MA]=dlMid(),A=MA.getContext('2d');dlShot(A,i,t);const z=1+.07*Math.pow(1-(t-a)/.16,2);c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(MA,0,0);c.restore();}
  else dlShot(c,i,t);
  if(Tc==='flash'&&t<a+.2){c.fillStyle=`rgba(255,250,244,${.8*Math.pow(1-(t-a)/.2,2)})`;c.fillRect(0,0,W,H);}
  if(Tn==='blink'&&t>tn-.12){c7lids(c,1-(t-(tn-.12))/.12,10);}if(Tc==='blink'&&t<a+.18){c7lids(c,(t-a)/.18,10);}
  if(DL.st!=='C'){const n=DLS[i][1];dyFin(c,t,[]);}
  dlHud(c,t,loc);dlStamp(c,t);dlSubs(c,t);grain(c,0,.04);
  if(t>29.5){c.fillStyle=`rgba(0,0,0,${(t-29.5)/.5})`;c.fillRect(0,0,W,H);}};
CLIP.init=async()=>{await DUH.ready;};
