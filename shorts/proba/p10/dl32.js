"use strict";
/* dl32 — «Духless», проба 30 с, v3 (04.12; Андрей: «первое и третье» из вариантов Gemini + «объёмные, как архив v15, Александр, лес, Тверская;
   переходы норм и режиссура»). Текст и монтаж — как в dl31 (его Gemini похвалил), места — объёмные сцены three.js (dl32s.js), предметы — dl32p.js.
   Стиль: A — люди «картонками» из принятого Макса (duh8); B — безликие низкополигональные люди. Фиксы разбора dl31: клавиатура кассы,
   белый костюм Миши без чёрного треугольника, разные стойки, ручка лежит на листе / пишет по нему, субтитры не на неоне, несказанные слова #B8B8C0,
   ничего поверх HUD. Кадры: node render.mjs dl32 A|B <папка> shots t1,…   Ролик: N=900 NW=3 node render.mjs dl32 A|B out.mp4 */
CLIP.fonts=['900 40px Mont','800 40px Mont','700 40px Mont','600 40px Man','700 40px Man','800 40px Man','600 40px JBM','800 170px Osw'];
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a,b,k)=>a+(b-a)*k,sm=(a,b,t)=>{const k=cl((t-a)/(b-a));return k*k*(3-2*k);};
const V3=(a,b,k)=>[lp(a[0],b[0],k),lp(a[1],b[1],k),lp(a[2],b[2],k)];
// [начало, имя, место, фраза (*ключевое*), переход В этот кадр, высота субтитра]
const DLS=[
  [0.00,'eye','БАНК «МЕГАПОЛИС» · 09:14','Ты открываешь *глаза,* а все вокруг',null,1580],
  [2.60,'papers','БАНК «МЕГАПОЛИС» · 09:15','уже чего-то от тебя *хотят*','whip',330],
  [4.20,'boss','КАБИНЕТ ШЕФА · 19:05','*Шеф* хочет твою подпись','whip',1600],
  [5.90,'pension','КАБИНЕТ ШЕФА · 19:05','последний кредит перед *пенсией*','cut',1700],
  [7.40,'paradise','ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»','посёлок «*Рай* *миллионеров*»','zoom',1600],
  [9.00,'sign','КАБИНЕТ ШЕФА · 19:06','Ты подписываешь','cut',330],
  [10.20,'nolook','КАБИНЕТ ШЕФА · 19:06','не *глядя*','cut',330],
  [11.30,'misha','КЛУБ MISHA · СТРОЙКА','Друг *Миша* хочет твои деньги','whip',1610],
  [13.10,'opening','КЛУБ MISHA · СТРОЙКА','до открытия клуба *месяц*','whipv',1560],
  [14.70,'till','КЛУБ MISHA · СТРОЙКА','а в кассе *дыра*','cut',1660],
  [16.00,'hole','КЛУБ MISHA · СТРОЙКА','в шестьсот тысяч *долларов*','zoom',1560],
  [17.60,'vadim','КЛУБ MISHA · VIP','Лучший друг *Вадим*','flash',1610],
  [18.90,'same','КЛУБ MISHA · VIP','хочет того же, что и *ты*','cut',330],
  [20.40,'invest','КЛУБ MISHA · VIP','и вы вкладываете по *триста* тысяч','whipv',1680],
  [22.60,'all','МОСКВА · НОЧЬ','Все чего-то *хотят*','flash',330],
  [24.20,'pay','БАР VELVET · 01:20','и ты за *всё* платишь','whip',330],
  [25.80,'blind','ТВЕРСКАЯ · 03:47','не *глядя*','cut',1580],
  [27.30,'title','','',null,0],
  [30.00,'end','','',null,0]];
const DLW=[];{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюяaeiouy]/gi)||[]).length);
  for(let i=0;i<DLS.length-1;i++){const [t0,,,ph]=DLS[i],t1=DLS[i+1][0];if(!ph)continue;const ws=ph.split(' ').map(w=>({t:w.replace(/\*/g,''),acc:/\*/.test(w),s:syl(w)}));
    const a=t0+.12,b=t1-.18,S=ws.reduce((q,w)=>q+w.s+.6,0);let x=a;for(const w of ws){const d=(b-a)*(w.s+.6)/S;DLW.push({...w,a:x,b:x+d,shot:i});x+=d;}}}
const WT=(name,pre)=>{const i=DLS.findIndex(q=>q[1]===name),w=DLW.find(w=>w.shot===i&&w.t.toLowerCase().replace(/[«»,]/g,'').startsWith(pre));return w?w.a:DLS[i][0];};
const DLCH=[];{let cur=[];for(let i=0;i<DLW.length;i++){const w=DLW[i];cur.push(w);const nx=DLW[i+1];if(!nx||nx.shot!==w.shot||cur.length>=3||/[,:—]$/.test(w.t)){DLCH.push(cur);cur=[];}}}
// ручная камера: мелкая дрожь взгляда (в 3D — сдвиг точки взгляда)
const hh3=(t,a)=>[a*(Math.sin(t*1.7)*.6+Math.sin(t*3.1+1)*.4)*.012,a*(Math.sin(t*1.3+2)*.6+Math.sin(t*2.7)*.4)*.009];

/* ---------- кадры: место, камера, что двигается, что поверх ---------- */
const SH={};
SH.eye={set:'meet',v:(u,t)=>{const op=EYE(t);return {p:V3([0,1.25,3.1],[0,1.27,2.85],sm(0,1,u)),l:[0,1.0,-4],fov:50,ap:lp(.06,.0035,sm(.1,1.3,t)),mb:.016,f:5.2,bl:.5};},
  post:(c,u,t)=>lids(c,EYE(t))};
function EYE(t){if(t<.25)return 0;if(t<.55)return sm(.25,.55,t)*.4;if(t<.75)return .4-sm(.55,.75,t)*.35;return .05+.95*sm(.75,1.35,t);}
SH.papers={set:'meet',pre:(S,u,t)=>{S.sheets.forEach((s,i)=>{const k=E.outC(cl((t-2.7-i*.22)/.55));s.position.set(lp(-.3+i*.3,-.17+i*.15,k),.777+i*.0012,lp(-.6,.78+(i%2)*.06,k));s.rotation.z=lp(.6-i*.5,.22-i*.2,k);});
    phoneNotes(t,[[2.95,'Шеф','Зайди ко мне. Срочно','#3a6ad8'],[3.25,'Миша','Брат, есть тема на миллион','#d8343a'],[3.55,'Вадим','Вечером — в клуб?','#2fae5a']],'09:15');S.ph.T.draw(t);},
  v:(u,t)=>({p:V3([.1,1.08,1.42],[.08,1.02,1.3],sm(0,1,u)),l:[.06,.78,.55],fov:50,f:.62,ap:.012,mb:.014,bl:.4})};
SH.boss={set:'boss',pre:(S,u,t)=>{S.doc.set(0,'lie');S.doc.G.position.z=lp(-1.5,-1.18,E.outC(cl((t-4.75)/.6)));},
  v:(u,t)=>({p:V3([.12,1.46,1.9],[.05,1.42,.9],E.ioS(u)),l:[-.12,1.3,-2.3],fov:42,f:lp(4.3,3.3,u),ap:.004,bl:.5})};
SH.pension={set:'boss',pre:(S,u,t)=>{S.doc.set(0,'lie');S.doc.G.position.z=-1.18;const k=lp(0,6,E.inC(cl((t-6.0)/1.15)));S.cal.set(Math.min(6,k));},
  v:(u,t)=>({p:V3([.5,.97,-1.1],[.56,.94,-1.2],sm(0,1,u)),l:[.73,.9,-1.53],fov:38,near:.01,f:.36,ap:.03,mb:.02,bl:.4,ex:1.0})};
SH.paradise={set:'village',pre:(S,u,t)=>{S.lamps=lp(.05,1,sm(.15,.95,u));},
  v:(u,t)=>{const e=E.ioS(u);return {p:V3([38,62,150],[0,15,100],e),l:V3([0,0,0],[0,6.5,56],e),fov:lp(46,40,e),ap:0,mb:0,bl:.6,far:1200};}};
SH.sign={set:'boss',pre:(S,u,t)=>{S.doc.G.position.z=-1.18;S.doc.set(sm(9.15,10.05,t),'write');},
  v:(u,t)=>({p:V3([.22,1.1,-.84],[.2,1.04,-.9],sm(0,1,u)),l:[.17,.79,-1.1],fov:34,near:.01,f:.36,ap:.02,mb:.015,bl:.3,ex:.85})};
SH.nolook={set:'boss',pre:(S,u,t)=>{S.doc.G.position.z=-1.18;S.doc.set(1,'lie');phoneNotes(t,[[10.3,'Миша','Брат, ну что, подписал?','#d8343a']],'19:06');S.ph.T.draw(t);},
  v:(u,t)=>({p:V3([-.06,.98,-.82],[-.1,.96,-.9],sm(0,1,u)),l:[-.4,.8,-1.17],fov:38,near:.01,f:lp(.42,.48,u),ap:.03,mb:.02,bl:.4,ex:.95})};
SH.misha={set:'club',pre:(S,u,t)=>{const nk=WT('misha','миш');S.neon=t>nk&&t<nk+1.1?(.6+.4*Math.sin(t*40)*Math.sin(t*13)):0;},
  v:(u,t)=>({p:V3([.12,1.42,1.5],[.18,1.4,.4],E.ioS(u)),l:[.32,1.32,-4.2],fov:40,f:lp(5.7,4.6,u),ap:.006,bl:.75})};
SH.opening={set:'club',pre:(S,u,t)=>{S.neon=0;const f=cl((t-13.95)/.28);S.flapT.draw(31,f);},
  v:(u,t)=>({p:V3([-.4,2.2,-3.2],[-.55,2.5,-4.9],E.ioS(u)),l:[-.6,2.95,-10.4],fov:40,f:lp(7.2,5.5,u),ap:.006,bl:.7})};
SH.till={set:'club',pre:(S,u,t)=>{S.neon=0;S.reg.set(sm(15.15,15.5,t));},
  v:(u,t)=>({p:V3([1.72,1.72,-6.55],[1.64,1.62,-6.85],E.ioS(u)),l:[1.6,1.16,-7.62],fov:38,near:.01,f:lp(1.4,1.1,u),ap:.01,mb:.015,bl:.6})};
SH.hole={set:'club',pre:(S,u,t)=>{S.neon=0;S.reg.set(1);},
  v:(u,t)=>{const e=E.inC(cl(u*1.3));return {p:V3([1.62,1.48,-7.2],[1.6,1.24,-7.5],e),l:V3([1.6,1.14,-7.62],[1.6,1.1,-7.56],e),fov:36,near:.005,f:.3,ap:.02,bl:.6};},
  post:(c,u,t)=>{const k=sm(16.05,16.5,t);c.save();c.fillStyle=rg(c,540,960,lp(1400,240,k),540,960,lp(1600,980,k),[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.96)']]);c.fillRect(0,0,W,H);c.restore();
    const wk=WT('hole','шест')-.05;bigNum(c,'−600 000 $',920,'#ff3b30','В КАССЕ КЛУБА',cl((t-wk)/.35));}};
SH.vadim={set:'vip',pre:(S)=>{S.glasses.forEach(g=>g.visible=false);S.card.visible=false;},
  v:(u,t)=>({p:V3([.55,1.52,1.35],[.72,1.5,.35],E.ioS(u)),l:[.92,1.38,-1.6],fov:40,f:lp(3.4,2.4,u),ap:.008,bl:.8})};
SH.same={set:'vip',pre:(S,u,t)=>{const k=E.inOutC?0:0;const m=E.ioC(cl((t-19.35)/.6)),hit=t>19.95;S.glasses.forEach((g,i)=>{g.visible=true;const s=i?1:-1;const x=-2+s*lp(.62,.043,m)+(hit?s*.02*Math.exp(-(t-19.95)*10)*Math.sin((t-19.95)*60):0);g.position.set(x,1.11,2.36);g.rotation.z=hit?s*.15*Math.exp(-(t-19.95)*8):0;});},
  v:(u,t)=>{const k=sm(19.3,19.85,t);return {p:V3([-2.0,1.62,2.0],[-2.0,1.56,1.62],k),l:V3([-2.0,1.55,4.8],[-2.0,1.12,2.42],k),fov:lp(34,40,k),f:lp(5.3,.9,k),ap:.012,mb:.016,bl:.75};}};
SH.invest={draw:(c,u,t)=>bankUI(c,t)};
SH.all={set:'stage',pre:(S,u,t)=>{S.on=[sm(22.66,22.78,t),sm(22.98,23.1,t),sm(23.3,23.42,t)];},
  v:(u,t)=>({p:V3([0,1.6,7.4],[0,1.52,5.9],E.ioS(u)),l:[0,1.15,-.2],fov:40,f:lp(7.6,6.1,u),ap:.004,bl:.9})};
SH.pay={set:'vip',pre:(S,u,t)=>{S.glasses.forEach(g=>g.visible=false);const C=S.card;C.visible=true;const a=E.outC(cl((t-24.3)/.45)),b=E.inC(cl((t-25.0)/.4));
    C.position.set(lp(-1.82,-1.555,a)+b*.3,lp(1.26,1.16,a)+b*.1,lp(2.3,2.47,a)-b*.06);C.rotation.set(lp(.5,.04,a)-b*.4,lp(.6,.2,a),lp(-.3,0,a)+b*.4);S.term.T.draw(t>24.85?'ok':'pay');},
  v:(u,t)=>({p:V3([-1.47,1.43,2.07],[-1.5,1.37,2.17],E.ioS(u)),l:[-1.56,1.115,2.48],fov:36,near:.01,f:lp(.47,.36,u),ap:.02,mb:.012,bl:.25,ex:.85})};
SH.blind={set:'tver',v:(u,t)=>{const e=sm(0,1,u);return {p:[Math.sin(t*.7)*.6,lp(11,7.5,e),lp(40,-2,e)],l:[0,lp(6,5,e),lp(-80,-122,e)],fov:48,ap:0,mb:0,bl:.85,far:1600};},post:(c,u,t)=>lids(c,1-sm(26.75,27.3,t))};
SH.title={set:'tver',v:(u,t)=>({p:[0,7,-2-(t-27.3)*3],l:[0,5,-130],fov:48,f:40,ap:.06,mb:.03,bl:.9,far:1600}),
  post:(c,u,t)=>{c.fillStyle=`rgba(4,4,6,${lp(1,.55,sm(27.3,28.4,t))})`;c.fillRect(0,0,W,H);const lt=t-27.3,k=E.outC(cl(lt/.5));c.save();c.translate(540,920);const s=lp(1.25,1,k);c.scale(s,s);c.globalAlpha=k;
    c.textAlign='center';c.font='900 170px Mont';c.fillStyle='#ffffff';c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=30;c.fillText('ДУХLESS',0,0);c.restore();
    c.save();c.globalAlpha=cl((lt-.4)/.3);c.fillStyle='#ffd23f';c.fillRect(540-160,980,320,5);c.font='700 40px Man';c.textAlign='center';c.letterSpacing='10px';c.fillText('01 · ВСЕ ХОТЯТ',540,1060);c.restore();}};

/* ---------- то, что поверх ---------- */
function phoneNotes(t,list,clock){PH_STATE.clock=clock;PH_STATE.day=clock==='09:15'?'понедельник, 16 апреля':'понедельник, 16 апреля';PH_STATE.notes=list.map(([t0,a,m,c])=>({a,m,c,k:cl((t-t0)/.25),when:'сейчас'}));}
let LIDB=null;function lids(c,k){if(k>=.999)return;if(!LIDB)LIDB=mk(270,480);const g=LIDB.getContext('2d');reset(g);g.clearRect(0,0,270,480);g.fillStyle='#020203';g.fillRect(0,0,270,480);
  if(k>0){g.globalCompositeOperation='destination-out';g.filter='blur(7px)';g.beginPath();g.ellipse(135,240,190,Math.max(1,300*k),0,0,TAU);g.fill();g.filter='none';g.globalCompositeOperation='source-over';}
  c.save();reset(c);c.drawImage(LIDB,0,0,W,H);c.restore();}
function bigNum(c,s,y,col,cap,k){if(k<=0)return;c.save();reset(c);const e=E.outB(k);c.translate(540,y);c.scale(lp(1.6,1,e),lp(1.6,1,e));c.globalAlpha=cl(k*2.5);c.textAlign='center';c.textBaseline='middle';
  c.font='900 150px Mont';const w=c.measureText(s).width,sc=Math.min(1,900/w);c.scale(sc,sc);c.shadowColor=col;c.shadowBlur=60;c.fillStyle=col;c.fillText(s,0,0);c.shadowBlur=0;c.fillStyle='#fff3f0';c.globalAlpha*=.25;c.fillText(s,0,-4);c.restore();
  if(cap){c.save();reset(c);c.globalAlpha=cl((k-.4)*3);c.font='700 34px Man';c.letterSpacing='8px';c.textAlign='center';c.fillStyle='rgba(255,255,255,.75)';c.fillText(cap,540,y+130);c.restore();}}
// экран банка на весь кадр, тёмный (без «чёлки» и года); строки вылетают на «вкладываете» и «триста»
function bankUI(c,t){c.fillStyle='#0d0f14';c.fillRect(0,0,W,H);c.fillStyle='rgba(255,255,255,.85)';c.font='700 34px Man';c.textAlign='left';c.fillText('20:41',70,96);c.textAlign='right';c.fillText('▮▮▮▯  87%',1010,96);
  c.textAlign='left';c.fillStyle='#fff';c.font='800 70px Man';c.fillText('Переводы',70,270);c.fillStyle='#8a8f9c';c.font='600 32px Man';c.fillText('АКБ «Мегаполис» · клуб MISHA',70,322);
  const row=(y,who,col,ch,k)=>{if(k<=0)return;const e=E.outB(cl(k));c.save();c.translate((1-e)*320,0);c.globalAlpha=cl(k*2);c.fillStyle='#181b23';rr(c,50,y,980,290,40);c.fill();
    c.fillStyle=col;c.beginPath();c.arc(140,y+92,50,0,TAU);c.fill();c.fillStyle='#fff';c.font='800 48px Man';c.textAlign='center';c.fillText(ch,140,y+109);c.textAlign='left';
    c.fillStyle='#fff';c.font='800 42px Man';c.fillText(who,220,y+82);c.fillStyle='#8a8f9c';c.font='600 30px Man';c.fillText('→ клуб Миши · вложение',220,y+128);
    c.fillStyle='#ff5a5a';c.font='900 92px Mont';c.fillText('−300 000 $',96,y+246);const ok=cl((k-.5)*3);if(ok>0){c.fillStyle='#34c759';c.beginPath();c.arc(955,y+212,40*E.outB(ok),0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(937,y+212);c.lineTo(951,y+227);c.lineTo(975,y+197);c.stroke();}c.restore();};
  row(420,'Ты','#3a6ae0','Т',cl((t-WT('invest','вкла')+.1)/.4));row(760,'Вадим','#2fae5a','В',cl((t-WT('invest','трис')+.1)/.4));
  const k=cl((t-21.65)/.35);if(k>0){c.save();c.globalAlpha=k;c.fillStyle='#8a8f9c';c.font='600 34px Man';c.fillText('Итого вложено в клуб',70,1170);c.fillStyle='#ffd23f';c.font='900 120px Mont';c.fillText('600 000 $',62,1300);c.restore();}}

/* ---------- монтаж: кадр в буфер, камера, переходы ---------- */
let DLB=null;function dlBuf(i){if(!DLB)DLB=[mk(W,H),mk(W,H),mk(W,H),mk(W,H)];const x=DLB[i].getContext('2d');reset(x);x.fillStyle='#000';x.fillRect(0,0,W,H);return x;}
const DLK=[[4.2,8],[10.2,6],[11.3,8],[13.95+.2,10],[15.2,12],[16.0,14],[19.95,7],[22.7,9],[23.0,9],[23.3,9],[24.2,8],[24.82,5]];
function dlShake(t){let x=0,y=0;for(const [te,a] of DLK){const d=t-te;if(d<0||d>.6)continue;const e=a*Math.exp(-d*9);x+=e*Math.sin(d*71+te);y+=e*Math.cos(d*59+te);}return [x,y];}
function dlShot(c,i,t){const [a,name]=DLS[i],b=DLS[i+1][0],u=cl((t-a)/(b-a)),S=SH[name],A=dlBuf(i%2);
  if(S.draw)S.draw(A,u,t);else{const set=D32.sets[S.set];set.t=t;if(S.pre)S.pre(set,u,t);const v=S.v(u,t),h=hh3(t,1);
    const d=[v.l[0]-v.p[0],v.l[1]-v.p[1],v.l[2]-v.p[2]],L=Math.hypot(...d);v.l=[v.l[0]+h[0]*L,v.l[1]+h[1]*L,v.l[2]];A.drawImage(d32render(set,v),0,0);}
  if(S.post){reset(A);S.post(A,u,t);}reset(A);
  const sk=dlShake(t),z=1.035;c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);c.translate(540+sk[0],960+sk[1]);c.scale(z,z);c.translate(-540,-960);c.drawImage(A.canvas,0,0);c.restore();}
let DLM=null;function dlMid(){if(!DLM)DLM=[mk(W,H),mk(W,H)];return DLM;}
function dlWhip(c,i0,t,tc,vert){const d=.14,p=cl((t-(tc-d))/(2*d)),D=vert?H:W,s=D*E.ioC(p),v=D*(E.ioC(cl(p+.02))-E.ioC(cl(p-.02)))/.04/(2*d);
  const [MA,MB]=dlMid();dlShot(MA.getContext('2d'),i0,t);dlShot(MB.getContext('2d'),i0+1,t);c.fillStyle='#000';c.fillRect(0,0,W,H);const L=Math.min(320,v/30*.55),n=L>6?11:1;
  for(let j=0;j<n;j++){const o=-s+(n>1?L*(j/(n-1)-.5):0);c.globalAlpha=1/(j+1);if(vert){c.drawImage(MA,0,o);c.drawImage(MB,0,o+H);}else{c.drawImage(MA,o,0);c.drawImage(MB,o+W,0);}}c.globalAlpha=1;}
function dlZoom(c,i0,t,tc){const d=.22,p=cl((t-(tc-d))/(2*d)),[MA,MB]=dlMid();dlShot(MA.getContext('2d'),i0,t);dlShot(MB.getContext('2d'),i0+1,t);
  const za=lp(1,3.2,E.inC(cl(p*2))),zb=lp(.55,1,E.outC(cl(p*2-1)));c.fillStyle='#000';c.fillRect(0,0,W,H);
  if(p<.5){c.save();c.translate(540,960);c.scale(za,za);c.translate(-540,-960);c.filter=`blur(${(p*2*14).toFixed(1)}px)`;c.drawImage(MA,0,0);c.restore();}
  else{c.save();c.translate(540,960);c.scale(zb,zb);c.translate(-540,-960);c.filter=`blur(${((1-p)*2*14).toFixed(1)}px)`;c.drawImage(MB,0,0);c.restore();}
  c.fillStyle=`rgba(255,240,220,${.45*Math.exp(-Math.pow((p-.5)*7,2))})`;c.fillRect(0,0,W,H);}
// HUD: место слева сверху на тёмной подложке (читается и на светлом), внизу — строка главы
function dlHud(c,t,loc){if(!loc||t>=27.3)return;c.save();reset(c);c.fillStyle=lg(c,0,0,0,210,[[0,'rgba(4,6,10,.62)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,210);
  c.fillStyle=lg(c,0,H-170,0,H,[[0,'rgba(4,6,10,0)'],[1,'rgba(4,6,10,.55)']]);c.fillRect(0,H-170,W,170);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();c.font='700 28px Man';c.letterSpacing='2px';c.fillStyle='rgba(255,255,255,.94)';c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=10;c.fillText(loc,82,102);
  c.shadowBlur=6;c.font='700 22px Man';c.letterSpacing='4px';c.fillStyle='rgba(255,255,255,.62)';c.fillText('ДУХLESS · 01 / ВСЕ ХОТЯТ',60,1858);c.shadowBlur=0;c.fillStyle='rgba(255,255,255,.18)';c.fillRect(60,1872,960,3);c.fillStyle='#ffd23f';c.fillRect(60,1872,960*cl(t/27.3),3);
  c.letterSpacing='0px';c.restore();}
// субтитры: несказанные слова — светло-серые #B8B8C0, ключевые — жёлтые
function dlSubs(c,t){const ch=DLCH.find(g=>t>=g[0].a-.05&&t<g[g.length-1].b+.12);if(!ch)return;const y=DLS[ch[0].shot][5]||1560;
  c.save();reset(c);c.font='900 64px Mont';const sp=20,ws=ch.map(w=>({s:w.t.toUpperCase(),on:t>=w.a-.02,key:w.acc,a:w.a})),m=ws.map(w=>c.measureText(w.s).width),tot=m.reduce((a,b)=>a+b,0)+sp*(ws.length-1),sc=Math.min(1,940/tot);
  const pop=1+.05*Math.exp(-Math.max(0,t-ch[0].a)*20);c.translate(540,y);c.scale(sc*pop,sc*pop);let x=-tot/2;c.textBaseline='middle';c.lineJoin='round';c.textAlign='center';
  ws.forEach((w,i)=>{c.lineWidth=12;c.strokeStyle='rgba(6,8,12,.92)';c.strokeText(w.s,x+m[i]/2,0);c.fillStyle=w.on?(w.key?'#ffd23f':'#ffffff'):'#B8B8C0';c.globalAlpha=w.on?1:.85;c.fillText(w.s,x+m[i]/2,0);c.globalAlpha=1;x+=m[i]+sp;});c.restore();}

CLIP.init=async()=>{await DUH32.ready;await DUH31.ready;await d32png();d32gl();buildMeet();buildBoss();buildVillage();buildClub();buildVip();buildStage();buildTver();
  const M=D32.sets.meet;M.sheets=[0,1,2].map(i=>{const T=contractTex(['СМЕТА','ДОГОВОР','СЧЁТ'][i],['отдел кредитования','на подпись · срочно','к оплате до пятницы'][i]);const s=add3(M.S,new T3.PlaneGeometry(.21,.297),new T3.MeshStandardMaterial({map:T,roughness:.85}),0,.778,0,{rx:-Math.PI/2});return s;});
  M.ph=phone3(M.S,.21,.785,.46,{ry:-.2,draw:phoneLock});const B=D32.sets.boss;B.ph.T.draw(0);};
CLIP.draw=(c,t,fi)=>{let i=0;while(i+2<DLS.length&&t>=DLS[i+1][0])i++;const [a,,loc]=DLS[i],tn=DLS[i+1][0],Tn=DLS[i+1][4],Tc=DLS[i][4];
  const wh=T=>T==='whip'||T==='whipv';
  if(wh(Tn)&&t>tn-.14&&i+2<DLS.length)dlWhip(c,i,t,tn,Tn==='whipv');else if(wh(Tc)&&t<a+.14)dlWhip(c,i-1,t,a,Tc==='whipv');
  else if(Tn==='zoom'&&t>tn-.22)dlZoom(c,i,t,tn);else if(Tc==='zoom'&&t<a+.22)dlZoom(c,i-1,t,a);
  else if(Tc==='cut'&&t<a+.16){const [MA]=dlMid();dlShot(MA.getContext('2d'),i,t);const z=1+.07*Math.pow(1-(t-a)/.16,2);c.save();reset(c);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.drawImage(MA,0,0);c.restore();}
  else dlShot(c,i,t);
  if(Tc==='flash'&&t<a+.2){c.fillStyle=`rgba(255,250,244,${.8*Math.pow(1-(t-a)/.2,2)})`;c.fillRect(0,0,W,H);}
  reset(c);vig(c,.3);dlHud(c,t,loc);dlSubs(c,t);grain(c,fi||0,.035);
  if(t>29.5){c.fillStyle=`rgba(0,0,0,${(t-29.5)/.5})`;c.fillRect(0,0,W,H);}};
