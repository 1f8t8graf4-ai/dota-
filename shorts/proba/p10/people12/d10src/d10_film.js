// ---------------- ролик 30 с: глава 01 «Все хотят» на новых героях (стиль film) ----------------
// [начало, кадр, место, фраза (*ключевое*), переход В этот кадр, высота субтитра]
const FL=[
  [0.00,'eye','БАНК «МЕГАПОЛИС» · 09:14','Ты открываешь *глаза,* а все вокруг',null,1560],
  [2.60,'papers','БАНК «МЕГАПОЛИС» · 09:15','уже чего-то от тебя *хотят*','whip',300],
  [4.20,'boss','КАБИНЕТ ШЕФА · 19:05','*Шеф* хочет твою подпись','whip',300],
  [5.90,'pension','КАБИНЕТ ШЕФА · 19:05','последний кредит перед *пенсией*','cut',1560],
  [7.40,'paradise','ПОСЁЛОК «РАЙ МИЛЛИОНЕРОВ»','посёлок «*Рай* *миллионеров*»','zoom',1580],
  [9.00,'sign','КАБИНЕТ ШЕФА · 19:06','Ты подписываешь','cut',1700],
  [10.20,'nolook','КАБИНЕТ ШЕФА · 19:06','не *глядя*','cut',1560],
  [11.30,'misha','КЛУБ MISHA · СТРОЙКА','Друг *Миша* хочет твои деньги','whip',1620],
  [13.10,'opening','КЛУБ MISHA · СТРОЙКА','до открытия клуба *месяц*','whipv',1560],
  [14.70,'till','КЛУБ MISHA · СТРОЙКА','а в кассе *дыра*','cut',300],
  [16.00,'hole','КЛУБ MISHA · СТРОЙКА','в шестьсот тысяч *долларов*','zoom',1560],
  [17.60,'vadim','КЛУБ MISHA · VIP','Лучший друг *Вадим*','flash',300],
  [18.90,'same','КЛУБ MISHA · VIP','хочет того же, что и *ты*','cut',300],
  [20.40,'invest','КЛУБ MISHA · VIP','и вы вкладываете по *триста* тысяч','whipv',1700],
  [22.60,'all','МОСКВА · НОЧЬ','Все чего-то *хотят*','flash',300],
  [24.20,'pay','БАР VELVET · 01:20','и ты за *всё* платишь','whip',300],
  [25.80,'blind','ТВЕРСКАЯ · 03:47','не *глядя*','cut',1560],
  [27.30,'title','','',null,0],
  [30.00,'end','','',null,0]];
// время слов — по слогам внутри кадра (голоса нет)
const FW=[];{const syl=w=>Math.max(1,(w.match(/[аеёиоуыэюяaeiouy]/gi)||[]).length);
  for(let i=0;i<FL.length-1;i++){const [t0,,,ph]=FL[i],t1=FL[i+1][0];if(!ph)continue;const ws=ph.split(' ').map(w=>({t:w.replace(/\*/g,''),acc:/\*/.test(w),s:syl(w)}));
    const a=t0+.12,b=t1-.2,S=ws.reduce((q,w)=>q+w.s+.6,0);let x=a;for(const w of ws){const d=(b-a)*(w.s+.6)/S;FW.push({...w,a:x,b:x+d,shot:i});x+=d;}}}
const FCH=[];{let cur=[];for(let i=0;i<FW.length;i++){const w=FW[i];cur.push(w);const nx=FW[i+1];if(!nx||nx.shot!==w.shot||cur.length>=3||/[,:—]$/.test(w.t)){FCH.push(cur);cur=[];}}}
const fe=t=>t<0?0:t>1?1:t*t*(3-2*t),fo=t=>1-Math.pow(1-cl(t),3);
// ---- люди ----
function pStand(ch,x,t,o={}){const br=t*TAU/3.6+(o.ph||0);
  return Object.assign({hx:x,tl:1.5,hinge:.5,look:o.look||0,br,fn:[x+.14*ch.lk,ch.AH],ff:[x-.12*ch.lk,ch.AH+FAR.gy],an:{a1:3+.9*Math.sin(br),e:11},af:{a1:-4+.9*Math.sin(br+.6),e:13}},o.P||{});}
function camOn(R,S,fx,fy,yAt,xAt){const hx=xAt!=null?xAt:R.JA[0]-.1,hy=yAt!=null?yAt:R.JA[1]-.2;CAM={S,ox:W*fx-hx*S,oy:H*fy+hy*S,cx:hx};setCam();}
// отрисовка в отдельный холст (для зеркала): герой, повёрнутый вправо
const FB={};function fbuf(k){if(!FB[k])FB[k]=mk(W,H);const b=FB[k],x=b.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);return b;}
function drawTo(buf,fn){const g0=G2;G2=buf.getContext('2d');D.setG(G2);D.mode('cel');try{fn();}finally{G2=g0;D.setG(g0);D.mode('cel');}}
function mirrorPerson(R,o,ax){const b=fbuf('m');drawTo(b,()=>drawPerson(R,o));const c=G2;c.save();reset(c);c.translate(2*ax,0);c.scale(-1,1);c.drawImage(b,0,0);c.restore();}
// ---- фоны (в пикселях) ----
function bgClub(t){const c=G2;c.save();reset(c);
  c.fillStyle=lg(c,0,0,0,H,[[0,'#1b1d22'],[.7,'#141518'],[1,'#0d0e10']]);c.fillRect(0,0,W,H);
  for(let i=0;i<6;i++){const x=i*200-40;c.fillStyle=i%2?'#1e2026':'#1a1c21';c.fillRect(x,0,190,H*.78);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(x+186,0,6,H*.78);}   // бетонные плиты
  c.strokeStyle='#2a2c31';c.lineWidth=14;for(const x of[160,700]){c.beginPath();c.moveTo(x,0);c.lineTo(x,H*.78);c.stroke();}   // леса
  c.lineWidth=8;for(let y=260;y<H*.78;y+=330){c.beginPath();c.moveTo(150,y);c.lineTo(710,y);c.stroke();}
  // неоновая вывеска — не горит, мигнула раз
  const on=(t%2.4)>2.25?.8:.05;c.lineJoin='round';c.lineCap='round';
  txt(c,'MISHA',540,420,{font:'800 190px Man',fill:'rgba(0,0,0,0)',sw:16,stroke:'#3a2430',ls:14});
  if(on>.1)txt(c,'MISHA',540,420,{font:'800 190px Man',fill:'rgba(0,0,0,0)',sw:10,stroke:'#ff4fa0',ls:14,shadow:'#ff4fa0',sb:30,a:on});
  for(const[x,y]of[[300,700],[860,640]]){const g=c.createRadialGradient(x,y,4,x,y,260);g.addColorStop(0,'rgba(255,214,150,.55)');g.addColorStop(1,'rgba(255,214,150,0)');c.fillStyle=g;c.fillRect(x-260,y-260,520,520);
    c.strokeStyle='#0c0d10';c.lineWidth=3;c.beginPath();c.moveTo(x,0);c.lineTo(x,y-14);c.stroke();c.fillStyle='#ffe6b8';c.beginPath();c.arc(x,y,12,0,TAU);c.fill();}   // лампы-переноски
  c.fillStyle=lg(c,0,H*.78,0,H,[[0,'#24262b'],[1,'#121316']]);c.fillRect(0,H*.78,W,H*.22);
  c.fillStyle='rgba(220,225,235,.06)';for(const[x,w]of[[60,240],[820,200]])c.fillRect(x,H*.2,w,H*.58);   // плёнка
  c.restore();}
function bgVip(t){const c=G2;c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#8d939b'],[.55,'#6d737b'],[1,'#3a3e44']]);c.fillRect(0,0,W,H);
  const s=150;for(let y=-s;y<H*.8;y+=s/2)for(let x=-s;x<W+s;x+=s){const ox=(Math.round(y/(s/2))%2)?s/2:0;   // стёганая стена
    c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.moveTo(x+ox,y-s/2);c.lineTo(x+ox+s/2,y);c.lineTo(x+ox,y+s/2);c.lineTo(x+ox-s/2,y);c.closePath();c.fill();
    c.fillStyle='rgba(0,0,0,.18)';c.beginPath();c.arc(x+ox,y,5,0,TAU);c.fill();}
  const g=c.createRadialGradient(540,330,40,540,330,420);g.addColorStop(0,'rgba(255,250,240,1)');g.addColorStop(.25,'rgba(255,248,235,.75)');g.addColorStop(1,'rgba(255,248,235,0)');c.fillStyle=g;c.fillRect(0,0,W,900);   // круглая лампа
  c.fillStyle='#fffaf0';c.beginPath();c.arc(540,330,90,0,TAU);c.fill();
  c.fillStyle=lg(c,0,H*.8,0,H,[[0,'#2b2e33'],[1,'#17191c']]);c.fillRect(0,H*.8,W,H*.2);c.restore();}
function bgNight(){const c=G2;c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#060912'],[1,'#0d1220']]);c.fillRect(0,0,W,H);
  if(CITY)c.drawImage(CITY,-600,H*.42-900,3000,1160);c.fillStyle='rgba(6,9,18,.35)';c.fillRect(0,0,W,H);c.restore();}
function bgDark(t,spots){const c=G2;c.save();reset(c);c.fillStyle='#0a0b0f';c.fillRect(0,0,W,H);
  for(const x of spots){const g=c.createLinearGradient(x,0,x,H);c.fillStyle='rgba(255,236,200,.07)';c.beginPath();c.moveTo(x-40,0);c.lineTo(x+40,0);c.lineTo(x+260,H*.86);c.lineTo(x-260,H*.86);c.closePath();c.fill();
    const e=c.createRadialGradient(x,H*.86,10,x,H*.86,300);e.addColorStop(0,'rgba(255,236,200,.25)');e.addColorStop(1,'rgba(255,236,200,0)');c.fillStyle=e;c.fillRect(x-300,H*.86-120,600,240);}
  c.restore();}
// ---- предметы ----
function wood(c){c.fillStyle=lg(c,0,0,W,H,[[0,'#4a3526'],[1,'#2a1d14']]);c.fillRect(0,0,W,H);c.strokeStyle='rgba(0,0,0,.18)';c.lineWidth=3;
  for(let y=40;y<H;y+=110){c.beginPath();c.moveTo(0,y);c.bezierCurveTo(300,y+30,700,y-30,W,y+10);c.stroke();}}
function pPension(u){const c=G2;c.save();reset(c);wood(c);
  c.translate(540,900);c.rotate(-.05);c.fillStyle='rgba(0,0,0,.35)';rr(c,-330,-380,680,820,18);c.fill();
  c.fillStyle='#f3efe6';rr(c,-340,-400,680,820,18);c.fill();c.fillStyle='#c8342c';rr(c,-340,-400,680,160,18);c.fill();c.fillRect(-340,-290,680,50);
  txt(c,'АПРЕЛЬ',0,-322,{font:'800 72px Man',fill:'#fff',ls:6});
  for(let r=0;r<5;r++)for(let k=0;k<7;k++){const d=r*7+k-1;if(d<1||d>30)continue;txt(c,String(d),-270+k*90,-180+r*120,{font:'700 44px Man',fill:d===30?'#1a1a1a':'#8c877d'});}
  const p=fe((u-.15)/.6),cx=-270+3*90,cy=-180+4*120;c.strokeStyle='#d0261d';c.lineWidth=9;c.lineCap='round';c.beginPath();c.ellipse(cx,cy,58,48,-.2,-1.6,-1.6+TAU*1.08*p);c.stroke();
  if(u>.55)txt(c,'ПЕНСИЯ!',40,cy+140,{font:'700 96px Cav',fill:'#d0261d',a:fe((u-.55)/.25)});
  c.restore();}
function pParadise(u){const c=G2;c.save();reset(c);const z=1+.12*u;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  c.fillStyle=lg(c,0,0,0,H,[[0,'#f6c98a'],[.45,'#f4a978'],[.62,'#8fb6c9'],[1,'#3d6b55']]);c.fillRect(0,0,W,H);
  const sun=c.createRadialGradient(540,760,10,540,760,320);sun.addColorStop(0,'rgba(255,240,200,1)');sun.addColorStop(1,'rgba(255,240,200,0)');c.fillStyle=sun;c.fillRect(0,400,W,700);
  c.fillStyle='#2f4d3e';c.fillRect(0,1180,W,800);
  const V=[[90,1180,250,170],[380,1150,300,210],[730,1185,260,165]];
  for(const[x,y,w,h]of V){c.fillStyle='#f4efe6';c.fillRect(x,y-h,w,h);c.fillStyle='#d8d1c4';c.fillRect(x+w*.62,y-h,w*.38,h);c.fillStyle='#3b3a3e';c.beginPath();c.moveTo(x-20,y-h);c.lineTo(x+w+20,y-h);c.lineTo(x+w*.5,y-h-w*.32);c.closePath();c.fill();
    c.fillStyle='rgba(255,214,140,.9)';for(let i=0;i<3;i++)c.fillRect(x+18+i*w*.28,y-h*.62,w*.16,h*.3);}
  c.fillStyle='#6fc3d6';rr(c,240,1260,600,110,50);c.fill();c.fillStyle='rgba(255,255,255,.35)';c.fillRect(300,1290,220,10);
  c.fillStyle='rgba(20,30,25,.55)';rr(c,110,250,860,300,24);c.fill();
  txt(c,'ПОСЁЛОК',540,330,{font:'700 54px Man',fill:'#f3e6c4',ls:16});
  txt(c,'РАЙ МИЛЛИОНЕРОВ',540,440,{font:'800 80px Man',fill:'#ffd36b',ls:2,shadow:'rgba(0,0,0,.5)',sb:12});
  c.restore();}
function pSign(u){const c=G2;c.save();reset(c);wood(c);c.translate(540,940);c.rotate(.04);
  c.fillStyle='rgba(0,0,0,.35)';c.fillRect(-370,-560,760,1140);c.fillStyle='#f6f3ec';c.fillRect(-380,-580,760,1140);
  txt(c,'ДОГОВОР КРЕДИТА № 4417',0,-480,{font:'800 40px Man',fill:'#222'});
  c.fillStyle='#c9c4ba';for(let i=0;i<13;i++){const w=i%4===3?380:620;c.fillRect(-310,-400+i*58,w,14);}
  txt(c,'Заёмщик',-200,420,{font:'600 30px Man',fill:'#555'});c.fillStyle='#999';c.fillRect(-60,440,380,3);
  const p=fe(u/.85),S=[];for(let i=0;i<=60;i++){const s=i/60,x=-40+s*330,y=420-18*Math.sin(s*TAU*2.2)-10*Math.sin(s*TAU*5.1)+s*10;S.push([x,y]);}
  const n=Math.max(1,Math.floor(p*S.length));c.strokeStyle='#1d2b6b';c.lineWidth=6;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(S[0][0],S[0][1]);for(let i=1;i<n;i++)c.lineTo(S[i][0],S[i][1]);c.stroke();
  const q=S[n-1];c.save();c.translate(q[0],q[1]);c.rotate(-.75);c.fillStyle='#16181d';c.fillRect(-8,-300,16,290);c.fillStyle='#c9a24a';c.fillRect(-8,-300,16,26);c.fillStyle='#d8d8dc';c.beginPath();c.moveTo(-8,-10);c.lineTo(8,-10);c.lineTo(0,6);c.closePath();c.fill();c.restore();
  c.restore();}
function flap(c,x,y,w,h,s,k){c.fillStyle='#141518';rr(c,x,y,w,h,10);c.fill();c.fillStyle='#000';c.fillRect(x,y+h/2-2,w,4);
  c.save();c.beginPath();c.rect(x,y,w,h);c.clip();txt(c,s,x+w/2,y+h/2+4,{font:'800 '+(h*.72|0)+'px Man',fill:'#f3efe6'});
  if(k>0&&k<1){c.fillStyle='rgba(0,0,0,'+(.6*Math.sin(k*Math.PI))+')';c.fillRect(x,y,w,h/2);}c.restore();}
function pOpening(u){const c=G2;c.save();reset(c);bgClub(u+13);c.fillStyle='rgba(0,0,0,.45)';c.fillRect(0,0,W,H);
  txt(c,'ДО ОТКРЫТИЯ',540,640,{font:'800 70px Man',fill:'#f3efe6',ls:8});
  const d=u<.45?'31':'30',k=(u-.38)/.14;flap(c,300,720,220,320,d[0],k);flap(c,560,720,220,320,d[1],k);
  txt(c,'ДНЕЙ',540,1130,{font:'800 70px Man',fill:'#ff6b6b',ls:8});c.restore();}
function pTill(u){const c=G2;c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#2a2c31'],[1,'#121316']]);c.fillRect(0,0,W,H);
  const o=fo(u/.4)*260;c.fillStyle='#3a3d44';rr(c,110,560,860,520,24);c.fill();c.fillStyle='#22242a';rr(c,140,590,800,90,12);c.fill();
  txt(c,'0,00',800,636,{font:'700 54px JBM',fill:'#7dffa8'});for(let r=0;r<3;r++)for(let k=0;k<3;k++){c.fillStyle='#4a4e57';rr(c,170+k*120,720+r*100,100,80,10);c.fill();txt(c,String(7-r*3+k),220+k*120,762+r*100,{font:'700 40px Man',fill:'#cfd3da'});}
  c.fillStyle='#2b2e34';rr(c,90,1080+o*.2,900,420,20);c.fill();c.fillStyle='#16171a';for(let k=0;k<4;k++){rr(c,130+k*210,1120+o*.2,190,300,12);c.fill();}
  c.fillStyle='#b8862e';c.beginPath();c.ellipse(240,1380+o*.2,24,10,0,0,TAU);c.fill();
  c.restore();}
function pHole(u){const c=G2;c.save();reset(c);c.fillStyle='#120708';c.fillRect(0,0,W,H);const g=c.createRadialGradient(540,900,40,540,900,700);g.addColorStop(0,'rgba(200,30,40,.35)');g.addColorStop(1,'rgba(200,30,40,0)');c.fillStyle=g;c.fillRect(0,0,W,H);
  const v=Math.round(600000*fo(u/.7)/1000)*1000;txt(c,'−'+fmt(v)+' $',540,900,{font:'800 150px Man',fill:'#ff3b3b',shadow:'rgba(255,40,40,.6)',sb:40});
  txt(c,'КАССА КЛУБА',540,1060,{font:'700 44px Man',fill:'rgba(255,255,255,.6)',ls:10});c.restore();}
function pInvest(u){const c=G2;c.save();reset(c);c.fillStyle='#0b0c10';c.fillRect(0,0,W,H);
  c.fillStyle='#16181f';rr(c,90,120,900,1680,70);c.fill();c.fillStyle='#0f1116';rr(c,110,140,860,1640,56);c.fill();
  txt(c,'Переводы',180,300,{font:'800 64px Man',fill:'#fff',align:'left'});txt(c,'сегодня, 23:41',180,370,{font:'600 34px Man',fill:'#8a8f9a',align:'left'});
  const rows=[['Клуб MISHA','от тебя'],['Клуб MISHA','от Вадима']];
  rows.forEach(([a,b],i)=>{const k=fo((u-.12-i*.28)/.25);if(k<=0)return;const y=470+i*230;c.save();c.globalAlpha=k;c.translate((1-k)*120,0);
    c.fillStyle='#1b1e26';rr(c,150,y,780,190,30);c.fill();c.fillStyle='#ff3b3b';c.beginPath();c.arc(240,y+95,48,0,TAU);c.fill();txt(c,'M',240,y+97,{font:'800 48px Man',fill:'#fff'});
    txt(c,a,320,y+70,{font:'700 42px Man',fill:'#fff',align:'left'});txt(c,b,320,y+125,{font:'600 32px Man',fill:'#8a8f9a',align:'left'});txt(c,'−300 000 $',900,y+95,{font:'800 46px Man',fill:'#ff5b5b',align:'right'});c.restore();});
  if(u>.75){const k=fo((u-.75)/.2);txt(c,'Итого: −600 000 $',540,1000,{font:'800 56px Man',fill:'#ffd23f',a:k});}
  c.restore();}
function pPay(u){const c=G2;c.save();reset(c);c.fillStyle=lg(c,0,0,0,H,[[0,'#1a0f14'],[1,'#0b0709']]);c.fillRect(0,0,W,H);
  for(let i=0;i<22;i++){const x=(i*173)%W,y=200+(i*331)%900,r=30+(i*17)%50;const g=c.createRadialGradient(x,y,2,x,y,r);g.addColorStop(0,i%3?'rgba(255,180,90,.4)':'rgba(255,90,150,.35)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);}   // огни бара
  c.fillStyle='#22242a';rr(c,300,700,480,820,40);c.fill();c.fillStyle='#0f1013';rr(c,340,750,400,300,20);c.fill();
  const ok=u>.5;txt(c,ok?'ОПЛАЧЕНО':'14 800 ₽',540,900,{font:'800 '+(ok?56:62)+'px Man',fill:ok?'#5dff9a':'#f3efe6'});
  for(let r=0;r<3;r++)for(let k=0;k<3;k++){c.fillStyle='#33363e';rr(c,360+k*125,1100+r*120,105,95,14);c.fill();}
  const k=fe(u/.45),y=lerp(1800,1420,k);c.save();c.translate(540,y);c.rotate(-.12+.1*k);c.fillStyle='#111';rr(c,-260,-160,520,320,26);c.fill();c.fillStyle=lg(c,-260,-160,260,160,[[0,'#2b2b2f'],[1,'#0d0d10']]);rr(c,-252,-152,504,304,22);c.fill();
  c.fillStyle='#c9a24a';rr(c,-190,-60,80,60,10);c.fill();txt(c,'BLACK',150,110,{font:'800 34px Man',fill:'#c9c9cf',ls:6});c.restore();c.restore();}
function pTitle(u){const c=G2;c.save();reset(c);c.fillStyle='#050507';c.fillRect(0,0,W,H);const k=fo(u/.5);
  txt(c,'ДУХLESS',540,900,{font:'800 150px Man',fill:'#f3efe6',ls:6+20*(1-k),a:k});
  txt(c,'ГЛАВА 01 · ВСЕ ХОТЯТ',540,1030,{font:'700 40px Man',fill:'#ffd23f',ls:10,a:fe((u-.3)/.3)});c.restore();}
// ---- кадры ----
function shot(name,u,d,T){const c=G2;
  switch(name){
  case 'eye':{const ch=CHS.max,R=build(ch,pStand(ch,0,T,{look:2}));camOn(R,lerp(820,880,u/d),.5,.44);world({lamp:2.6,lampDraw:false});drawPerson(R,{blink:u<.45?1:u<.9?1-fe((u-.45)/.45):blinkAt(u,[2.1])});return;}
  case 'papers':return void shotA(1.6+u*1.1);
  case 'boss':return void shotBoss(u+.4);
  case 'nolook':{const ch=CHS.max,R=build(ch,pStand(ch,0,T,{look:-6}));camOn(R,lerp(900,960,u/d),.5,.44);world({lamp:-6,lampDraw:false,wx:.4});drawPerson(R,{blink:1});return;}
  case 'misha':{const ch=CHS.misha,ga=Math.sin(u*TAU/1.1);bgClub(T);const R=build(ch,pStand(ch,0,T,{look:4,P:{an:{a1:-38-6*ga,e:62+10*ga},tl:3}}));camOn(R,lerp(330,360,u/d),.56,.52,R.Jw[2][1]+.3);drawPerson(R,{blink:blinkAt(u,[1.2])});return;}
  case 'vadim':{const ch=CHS.vadim;bgVip(T);const R=build(ch,pStand(ch,0,T,{look:3}));camOn(R,lerp(360,330,u/d),.54,.5,R.Jw[2][1]+.35);drawPerson(R,{blink:blinkAt(u,[.7])});return;}
  case 'same':{bgVip(T);const m=CHS.max,v=CHS.vadim;const Rm=build(m,pStand(m,1.62,T,{look:3})),Rv=build(v,pStand(v,0,T,{look:3,ph:1}));
    CAM={S:280,ox:W*.5-(.8)*280,oy:H*.5+Rm.Jw[2][1]*280,cx:.65};setCam();
    // Вадим смотрит вправо (зеркало), Макс — влево: друг на друга
    mirrorPerson(Rv,{blink:blinkAt(u,[.9])},pix([.0,0])[0]);drawPerson(Rm,{blink:blinkAt(u,[1.2])});
    {const c2=G2;c2.save();reset(c2);c2.fillStyle='#16181c';c2.fillRect(0,1520,W,400);c2.fillStyle='rgba(255,255,255,.18)';c2.fillRect(0,1520,W,4);
     for(const x of[380,700]){c2.fillStyle='rgba(230,200,140,.85)';rr(c2,x-30,1430,60,90,8);c2.fill();}c2.restore();}return;}
  case 'all':{bgDark(T,[250,540,830]);const L=[['boss',-2.45,.2],['misha',0,1.1],['vadim',2.4,2]];const S=150,pan=lerp(.25,-.25,u/d);
    CAM={S,ox:W/2-pan*S,oy:1650,cx:pan};setCam();
    for(const[k,x,ph]of L){const ch=CHS[k],R=build(ch,pStand(ch,x,T,{ph,look:2}));shadowOf(R,.6);drawPerson(R,{blink:blinkAt(u,[.4+ph*.5])});}return;}
  case 'blind':{const ch=CHS.max;bgNight();const R=build(ch,pStand(ch,0,T,{look:-4}));camOn(R,lerp(880,940,u/d),.5,.44);drawPerson(R,{blink:u<.7?0:fe((u-.7)/.4)});
    {const c2=G2;c2.save();reset(c2);c2.fillStyle='rgba(30,60,140,.18)';c2.fillRect(0,0,W,H);c2.restore();}return;}
  case 'pension':return pPension(u/d);
  case 'paradise':return pParadise(u/d);
  case 'sign':return pSign(u/d);
  case 'opening':return pOpening(u/d);
  case 'till':return pTill(u/d);
  case 'hole':return pHole(u/d);
  case 'invest':return pInvest(u/d);
  case 'pay':return pPay(u/d);
  case 'title':case 'end':return pTitle(u/d);}}
function hud(c,i){const s=FL[i][2];if(!s)return;c.save();reset(c);c.fillStyle='rgba(0,0,0,.42)';c.font='700 26px Man';const w=c.measureText(s).width+70;rr(c,40,96,w,52,26);c.fill();
  c.fillStyle='#ff4b4b';c.beginPath();c.arc(66,122,7,0,TAU);c.fill();txt(c,s,84,123,{font:'700 26px Man',fill:'rgba(255,255,255,.88)',align:'left',ls:1});c.restore();}
function subs(c,t,i){const ch=FCH.find(q=>q[0].a-.05<=t&&t<q[q.length-1].b+.12&&q[0].shot===i);if(!ch)return;const y=FL[i][5];c.save();reset(c);c.font='800 64px Man';
  const sp=18,ws=ch.map(w=>c.measureText(w.t).width),tot=ws.reduce((a,b)=>a+b,0)+sp*(ch.length-1);let x=540-tot/2;
  ch.forEach((w,k)=>{const said=t>=w.a,col=w.acc?(said?'#ffd23f':'#b8a35a'):(said?'#ffffff':'#b8b8c0');
    const pop=said?1+.08*Math.max(0,1-(t-w.a)/.12):1;c.save();c.translate(x+ws[k]/2,y);c.scale(pop,pop);
    txt(c,w.t,0,0,{font:'800 64px Man',fill:col,sw:10,stroke:'rgba(0,0,0,.75)'});c.restore();x+=ws[k]+sp;});c.restore();}
function film(T){const c=G2;let i=0;while(i<FL.length-2&&T>=FL[i+1][0])i++;const [t0,name,,,tr]=FL[i],d=FL[i+1][0]-t0,u=T-t0;
  const tin=.22;let k=tr&&u<tin?u/tin:1;
  if(k<1&&tr!=='cut'&&tr!=='flash'){const b=fbuf('s');drawTo(b,()=>shot(name,u,d,T));c.save();reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);const e=fo(k);
    if(tr==='zoom'){const z=1.35-.35*e;c.translate(540,960);c.scale(z,z);c.translate(-540,-960);c.globalAlpha=.4+.6*e;c.drawImage(b,0,0);}
    else{const vx=tr==='whipv'?0:1,vy=tr==='whipv'?1:0,off=(1-e)*(vx?W:H)*.9;for(let g=3;g>=0;g--){c.globalAlpha=g?.18:1;c.drawImage(b,vx*(off+g*60*(1-e)),vy*(off+g*60*(1-e)));}}
    c.restore();}
  else shot(name,u,d,T);
  if(tr==='flash'&&u<.25){c.save();reset(c);c.fillStyle='rgba(255,255,255,'+(1-u/.25)+')';c.fillRect(0,0,W,H);c.restore();}
  vig(c,.42);grain(c,Math.floor(T*30),.035);if(name!=='title'&&name!=='end'){hud(c,i);subs(c,T,i);}}
