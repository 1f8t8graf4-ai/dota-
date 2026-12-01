"use strict";
/* «Духless» — проба v10 под Династию (01.12, ночь): три кадра из сценария v10 (dlx8/scen10.py), в каждом — человек.
   1) мусоровоз, пресс → вертикальная шторка → Макс со спины у окна Сити;  2) Миша по пояс в профиль, ладонь «давай» →
   стройка, неоновые контуры будущего клуба гаснут → «−600 000 $»;  3) ночной коридор больницы: Макс с сумкой → «РЕАНИМАЦИЯ».
   Ролик: N=612 NW=3 node render.mjs pr10 all out.mp4;  кадры: node render.mjs pr10 all <папка> shots 2,7.5,10,13,17 */
CLIP.fonts=['700 98px Osw','500 28px JBM','700 30px Man'];
const PT={T:20.4,s1:0,wipe:5.3,win:5.8,s2:9.0,s3:14.6};
// ---------- субтитры: время слов — по слогам внутри строки, ключевые слова — цветом ----------
const SUB=[
 {a:.3,b:3.4,t:'Ты открываешь глаза в кузове мусоровоза — и на тебя ползёт пресс.',k:['мусоровоза','пресс']},
 {a:3.6,b:5.25,t:'А ведь ещё недавно всё было наоборот.',k:['наоборот']},
 {a:5.95,b:8.8,t:'Ты открываешь глаза — а все вокруг уже чего-то от тебя хотят.',k:['хотят']},
 {a:9.15,b:14.25,t:'Друг Миша хочет твои деньги: до открытия клуба месяц, а в кассе дыра в шестьсот тысяч долларов.',k:['Миша','деньги','месяц','шестьсот','тысяч','долларов']},
 {a:14.9,b:19.9,t:'Ты везёшь деньги Лёше — но он в реанимации и уже не проснётся. Сумка остаётся у входа.',k:['реанимации','проснётся']}];
const VV='аеёиоуыэюяaeiouy';
for(const L of SUB){const ws=L.t.replace(/—/g,' ').split(/\s+/).filter(w=>/[A-Za-zА-Яа-яЁё0-9]/.test(w));
  const wt=ws.map(w=>.55+[...w.toLowerCase()].filter(ch=>VV.includes(ch)).length+(/[.,:!?]$/.test(w)?.9:0));const S=wt.reduce((a,b)=>a+b,0);let x=L.a;
  L.w=ws.map((w,i)=>{const d=(L.b-L.a)*wt[i]/S,o={t:w.replace(/[.,:!?«»]/g,''),a:x,b:x+d*.82,acc:L.k.some(k=>w.toLowerCase().startsWith(k.toLowerCase()))};x+=d;return o;});
  // куски по 1–3 слова, рвём на знаках
  L.ch=[];let cur=[];ws.forEach((w,i)=>{cur.push(i);if(cur.length===3||/[.,:!?]$/.test(w)||i===ws.length-1){L.ch.push(cur);cur=[];}});}
const wAt=(i,j)=>SUB[i].w[j];
function subDraw(c,t){for(const L of SUB){if(t<L.a-.05||t>L.b+.35)continue;
  let ci=L.ch.findIndex(ch=>t<L.w[ch[ch.length-1]].b+.05);if(ci<0)ci=L.ch.length-1;
  const ws=L.ch[ci].map(j=>({t:L.w[j].t.toUpperCase(),on:t>=L.w[j].a,acc:L.w[j].acc}));
  c.save();reset(c);const fa=cl((L.b+.35-t)/.2);c.globalAlpha=fa;dySub(c,ws,{y:1290,s:96});c.restore();}}
const wordT=(li,word)=>{const w=SUB[li].w.find(x=>x.t.toLowerCase().startsWith(word));return w?w.a:SUB[li].a;};
// ---------- HUD сверху: место и год ----------
function hud(c,label,a=1){c.save();reset(c);c.globalAlpha=a;c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=10;font(c,{f:'J',w:500,s:27,ls:2});c.textBaseline='middle';
  c.fillStyle='#ff4b2b';c.beginPath();c.arc(66,118,8,0,TAU);c.fill();c.fillStyle='#ffffff';c.textAlign='left';c.fillText(label,86,119);c.textAlign='right';c.fillText('2012',1014,119);c.restore();}
// ---------- общий финиш ----------
function finP(c,i,warm,cool,ga,vg){grade(c,warm,cool,ga);vignette(c,vg);}
const BUF=[mkc(WW,HH),mkc(WW,HH),mkc(WW,HH)].map(cv=>cv.getContext('2d'));

/* ================= 1. МУСОРОВОЗ ================= */
function bagBlob(c,x,y,r,col,hi,rot,seed){c.save();c.translate(x,y);c.rotate(rot);const n=9,pts=[];for(let i=0;i<n;i++){const a=i/n*TAU,rr=r*(.78+.3*H1(seed+i*3.7));pts.push([Math.cos(a)*rr*1.25,Math.sin(a)*rr*.85]);}
  const P=FIG.cr(pts);c.fillStyle=col;c.fill(P);c.clip(P);c.fillStyle=RG(c,-r*.35,-r*.45,r*.1,r*1.6,[[0,rgba(hi,.55)],[.35,rgba(hi,.12)],[1,'rgba(0,0,0,.55)']]);c.fillRect(-r*2,-r*2,r*4,r*4);
  c.strokeStyle=rgba(hi,.55);c.lineWidth=r*.05;c.beginPath();c.moveTo(-r*.7,-r*.3);c.quadraticCurveTo(-r*.2,-r*.75,r*.5,-r*.55);c.stroke();
  c.strokeStyle='rgba(0,0,0,.45)';c.lineWidth=r*.04;for(let k=0;k<3;k++){c.beginPath();c.moveTo(-r*.3+k*r*.3,r*.1);c.quadraticCurveTo(-r*.1+k*r*.3,r*.45,r*.1+k*r*.25,r*.7);c.stroke();}c.restore();}
function truck(c,u){const bx=Math.sin(u*TAU*1.25),pr=E.ioS(cl(u/5.4)),sh=u>2.4?(u-2.4)*2.4:0,bc=Math.max(0,Math.sin(u*TAU*1.25))**3;
  const g=BUF[0];reset(g);
  g.save();g.translate(sn(u,1)*sh,sn(u,2)*sh);
  g.fillStyle='#060708';g.fillRect(-80,-80,WW+160,HH+160);
  // проём кузова сверху: серое утро, рыжая мигалка снаружи
  g.fillStyle=LG(g,0,0,0,760,[[0,'#7d8794'],[1,'#b9b0a4']]);poly(g,[[40,0],[1040,0],[930,700],[150,700]]);g.fill();
  glowDot(g,lp(300,820,bx*.5+.5),120,760,'#ff7a1a',.85*bc+.1);glowDot(g,lp(300,820,bx*.5+.5),90,160,'#ffd2a0',.9*bc);glowDot(g,150,40,500,'#9fb6cc',.25);
  // стенки кузова: сталь с рёбрами, сходятся вверх
  for(const sd of [-1,1]){const x0=sd<0?0:WW,x1=sd<0?150:930;g.fillStyle=LG(g,x0,0,x1,0,[[0,'#0d0e10'],[1,'#26292e']]);poly(g,[[x0,0],[x1,700],[x1+sd*-40,HH],[x0,HH]]);g.fill();
    for(let i=0;i<6;i++){const k=(i+1)/7,xa=lp(x0,x1,k),xb=lp(x0,x1+sd*-40,k);g.strokeStyle=`rgba(255,255,255,${.06+.05*bc})`;g.lineWidth=10;g.beginPath();g.moveTo(xa,lp(0,700,k));g.lineTo(xb,HH);g.stroke();
      g.strokeStyle='rgba(0,0,0,.5)';g.lineWidth=6;g.beginPath();g.moveTo(xa+sd*-9,lp(0,700,k));g.lineTo(xb+sd*-9,HH);g.stroke();}}
  // плита пресса: верхний край дальше, нижняя кромка едет на тебя; над ней — проём и гидроцилиндры
  const y0=lp(270,40,pr),y1=lp(740,1240,pr),w0=lp(760,1000,pr),w1=lp(880,1440,pr),cx=540;
  for(const sd of [-1,1]){const ax=cx+sd*500,ay=-60,ex=cx+sd*w0*.3,ey=y0+30;
    g.lineCap='round';g.strokeStyle='#121316';g.lineWidth=60;g.beginPath();g.moveTo(ax,ay);g.lineTo(lp(ax,ex,.6),lp(ay,ey,.6));g.stroke();
    g.strokeStyle='#2c2f34';g.lineWidth=44;g.stroke();g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=6;g.beginPath();g.moveTo(ax-sd*12,ay);g.lineTo(lp(ax,ex,.6)-sd*12,lp(ay,ey,.6));g.stroke();
    g.strokeStyle='#aab0b8';g.lineWidth=22;g.beginPath();g.moveTo(lp(ax,ex,.55),lp(ay,ey,.55));g.lineTo(ex,ey);g.stroke();
    g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=4;g.beginPath();g.moveTo(lp(ax,ex,.55)-sd*6,lp(ay,ey,.55));g.lineTo(ex-sd*6,ey);g.stroke();
    g.strokeStyle=`rgba(255,140,60,${.75*bc})`;g.lineWidth=4;g.beginPath();g.moveTo(lp(ax,ex,.55)+sd*7,lp(ay,ey,.55));g.lineTo(ex+sd*7,ey);g.stroke();}
  const PQ=[[cx-w0/2,y0],[cx+w0/2,y0],[cx+w1/2,y1],[cx-w1/2,y1]];
  g.save();poly(g,PQ);g.clip();g.fillStyle=LG(g,0,y0,0,y1,[[0,'#3c4046'],[.55,'#50555c'],[1,'#26292d']]);g.fillRect(0,0,WW,HH);
  g.globalCompositeOperation='overlay';for(let i=0;i<70;i++){const x=cx+(H1(i*2.7)-.5)*w1,y=lp(y0,y1,H1(i*5.1));g.strokeStyle=`rgba(255,255,255,${.04+.06*H1(i)})`;g.lineWidth=1+2*H1(i*3);g.beginPath();g.moveTo(x-40,y);g.lineTo(x+60+80*H1(i*7),y+6);g.stroke();}
  g.globalCompositeOperation='source-over';
  for(let i=0;i<9;i++){const x=cx+(H1(i*4.3)-.5)*w1*.8,y=lp(y0,y1,.15+.75*H1(i*6.1)),r=40+90*H1(i*8.9);g.fillStyle=RG(g,x,y,0,r,[[0,`rgba(40,24,12,${.35+.2*H1(i)})`],[1,'rgba(40,24,12,0)']]);g.beginPath();g.ellipse(x,y,r*1.6,r,0,0,TAU);g.fill();}
  for(const v of [.2,.52,.82]){const y=lp(y0,y1,v),hw=lp(w0,w1,v)/2,th=lp(24,52,v)*lp(1,1.4,pr);
    g.fillStyle='rgba(0,0,0,.5)';g.fillRect(cx-hw,y+th*.5,hw*2,th*.55);g.fillStyle=LG(g,0,y-th/2,0,y+th/2,[[0,'#868b93'],[.3,'#5a5f66'],[1,'#25282c']]);g.fillRect(cx-hw,y-th/2,hw*2,th);
    for(let k=-6;k<=6;k++){const xb=cx+k*hw/6.6;g.fillStyle='#1e2023';g.beginPath();g.arc(xb,y,th*.16,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.arc(xb-th*.04,y-th*.05,th*.06,0,TAU);g.fill();}}
  g.fillStyle='rgba(0,0,0,.35)';g.fillRect(cx-3,y0,6,y1-y0);
  g.globalCompositeOperation='screen';const rx=cx+bx*w1*.55;g.fillStyle=LG(g,rx-260,0,rx+260,0,[[0,'rgba(255,122,26,0)'],[.5,`rgba(255,130,40,${.55*bc+.08})`],[1,'rgba(255,122,26,0)']]);g.fillRect(0,0,WW,HH);g.restore();
  g.strokeStyle='rgba(205,220,235,.6)';g.lineWidth=4;g.beginPath();g.moveTo(PQ[0][0],PQ[0][1]+2);g.lineTo(PQ[1][0],PQ[1][1]+2);g.stroke();
  // кромка-нож: толстая сталь, под ней тень на мусор
  const lip=lp(34,70,pr);g.fillStyle=LG(g,0,y1,0,y1+lip,[[0,'#9aa0a8'],[.25,'#5c6168'],[1,'#141518']]);poly(g,[[cx-w1/2,y1],[cx+w1/2,y1],[cx+w1/2-10,y1+lip],[cx-w1/2+10,y1+lip]]);g.fill();
  g.fillStyle=`rgba(255,150,80,${.5*bc})`;g.fillRect(cx-w1/2,y1,w1,3);
  g.fillStyle=LG(g,0,y1+lip,0,y1+lip+420,[[0,'rgba(0,0,0,.85)'],[1,'rgba(0,0,0,0)']]);g.fillRect(0,y1+lip,WW,420);
  // пыль в свете из проёма
  dust(g,u*30,540,0,Math.PI/2,1.1,900,60,7,.5);
  g.restore();
  // мусор спереди — в расфокусе
  const g2=BUF[1];reset(g2);g2.clearRect(0,0,WW,HH);
  const BG=[[120,1700,190,'#121418','#9fb0c4',.3],[470,1840,240,'#0e1b2a','#7aa0d0',-.2],[860,1660,210,'#141416','#c0c8d0',.5],[1010,1880,200,'#1a1c20','#a8b0bc',-.4],[300,1960,230,'#101215','#8a96a6',.1],[700,2010,220,'#0f1010','#9aa2ac',-.1]];
  for(let i=0;i<BG.length;i++){const b=BG[i];bagBlob(g2,b[0]+sn(u,i)*sh*.6,b[1]-lp(0,40,pr),b[2],b[3],b[4],b[5],i*7+1);}
  g2.save();g2.translate(560,1600);g2.rotate(-.25);g2.fillStyle='#6a5a44';g2.fillRect(-150,-60,300,120);g2.fillStyle='rgba(0,0,0,.35)';g2.fillRect(-150,10,300,50);g2.restore();
  g.save();g.filter='blur(7px)';g.drawImage(g2.canvas,0,0);g.restore();
  // глаза открываются: веки + фокус
  const op=u<.15?0:u<.65?E.outC((u-.15)/.5)*.55:u<.8?.55:u<.95?lp(.55,.08,(u-.8)/.15):u<1.4?lp(.08,1,E.outC((u-.95)/.45)):1;
  const bl=u<1.6?lp(16,0,cl((u-.1)/1.5)):0;
  reset(c);c.save();if(bl>.3)c.filter=`blur(${bl.toFixed(1)}px)`;c.drawImage(g.canvas,0,0);c.restore();
  finP(c,0,'#ff8a3c','#2c3e56',.2,.82);
  if(op<1){const a=lp(980,-60,op),b=lp(940,1980,op);c.save();c.filter='blur(26px)';c.fillStyle='#000';
    c.beginPath();c.moveTo(-100,-100);c.lineTo(WW+100,-100);c.lineTo(WW+100,a-180);c.quadraticCurveTo(540,a+120,-100,a-180);c.closePath();c.fill();
    c.beginPath();c.moveTo(-100,HH+100);c.lineTo(WW+100,HH+100);c.lineTo(WW+100,b+180);c.quadraticCurveTo(540,b-120,-100,b+180);c.closePath();c.fill();c.restore();}}

/* ================= 1б. ОКНО НА СИТИ, МАКС СО СПИНЫ ================= */
const TOW=[ // x, ширина, высота над горизонтом, верх: s — шпиль, t — ступени, f — плоский, w — скос, e — «Эволюция»
 [470,64,330,'e'],[560,78,430,'t'],[628,70,330,'t'],[702,86,640,'s'],[772,66,420,'w'],[848,92,560,'t'],[930,72,500,'f'],[996,66,360,'f'],[396,56,230,'f'],[1060,60,260,'w']];
function towerPath(x,w,h,top,hz){const p=new Path2D(),l=x-w/2,r=x+w/2,y=hz-h;
  if(top==='s'){p.moveTo(l,hz);p.lineTo(l+w*.08,y+h*.08);p.lineTo(x-4,y);p.lineTo(x-3,y-90);p.lineTo(x+3,y-90);p.lineTo(x+4,y);p.lineTo(r-w*.08,y+h*.08);p.lineTo(r,hz);}
  else if(top==='t'){p.moveTo(l,hz);p.lineTo(l,y+60);p.lineTo(l+w*.2,y+60);p.lineTo(l+w*.2,y+24);p.lineTo(l+w*.45,y+24);p.lineTo(l+w*.45,y);p.lineTo(r-w*.2,y);p.lineTo(r-w*.2,y+36);p.lineTo(r,y+36);p.lineTo(r,hz);}
  else if(top==='w'){p.moveTo(l,hz);p.lineTo(l,y+40);p.lineTo(r,y);p.lineTo(r,hz);}
  else if(top==='e'){p.moveTo(l,hz);p.bezierCurveTo(l-8,hz-h*.4,l+18,y+h*.3,l+10,y);p.lineTo(r-10,y+8);p.bezierCurveTo(r-16,y+h*.3,r+8,hz-h*.45,r,hz);}
  else{p.moveTo(l,hz);p.lineTo(l,y);p.lineTo(r,y);p.lineTo(r,hz);}p.closePath();return p;}
function city(g,u,par){const hz=1150,sx=par*30;
  g.fillStyle=LG(g,0,0,0,hz+40,[[0,'#24375e'],[.42,'#6b5a78'],[.75,'#d9845a'],[1,'#f7c27a']]);g.fillRect(0,0,WW,HH);
  const sunX=690+sx,sunY=1105;glowDot(g,sunX,sunY,900,'#ffb066',.55);glowDot(g,sunX,sunY,260,'#ffe6b8',.9);g.fillStyle='#fff4dc';g.beginPath();g.arc(sunX,sunY,46,0,TAU);g.fill();
  // дальние башни Сити — силуэты, кромка со стороны солнца, редкие окна
  for(let i=0;i<TOW.length;i++){const [x,w,h,top]=TOW[i],X=x+sx,P=towerPath(X,w,h,top,hz+30);
    g.fillStyle=LG(g,X-w/2,0,X+w/2,0,[[0,'#2e3550'],[1,'#454a66']]);g.fill(P);g.save();g.clip(P);
    g.fillStyle=LG(g,sunX,0,X,0,[[0,'rgba(255,190,120,.0)'],[1,'rgba(255,190,120,0)']]);
    const side=X<sunX?1:-1;g.fillStyle=LG(g,X+side*w/2,0,X-side*w*.1,0,[[0,'rgba(255,196,130,.55)'],[1,'rgba(255,196,130,0)']]);g.fillRect(X-w,0,w*2,HH);
    for(let k=0;k<26;k++){if(H1(i*31+k)>.55)continue;g.fillStyle=`rgba(255,214,150,${.25+.5*H1(k*7+i)})`;g.fillRect(X-w/2+6+(w-14)*H1(i+k*1.7),hz+30-h*.95*H1(k*3.1+i),4,3);}
    g.fillStyle='rgba(255,180,120,.12)';g.fillRect(X-w/2,0,w,HH);g.restore();}
  // нижний город в дымке и река
  for(let r=0;r<3;r++){g.fillStyle=['#5a4b5c','#3b3446','#241f2c'][r];g.beginPath();g.moveTo(0,HH);for(let x=0;x<=WW+40;x+=34){const hh=20+60*H1(x*.37+r*9)+r*30;g.lineTo(x+sx*(.3+r*.2),hz+20+r*50-hh);g.lineTo(x+34+sx*(.3+r*.2),hz+20+r*50-hh);}g.lineTo(WW,HH);g.closePath();g.fill();}
  g.fillStyle=LG(g,0,hz+110,0,hz+190,[[0,'rgba(255,190,120,.0)'],[.5,'rgba(255,200,140,.55)'],[1,'rgba(255,190,120,0)']]);g.fillRect(0,hz+110,WW,80);
  for(let i=0;i<40;i++){const x=H1(i*5.5)*WW,y=hz+140+H1(i*2.1)*200;glowDot(g,x+sx*.5,y,10,i%3?'#ffd59a':'#ff6a4a',.6);}
  g.fillStyle=LG(g,0,hz-200,0,hz+200,[[0,'rgba(255,200,150,0)'],[.6,'rgba(255,200,150,.28)'],[1,'rgba(255,200,150,0)']]);g.fillRect(0,hz-200,WW,400);}
function notif(c,y,name,k){if(k<=0)return;const e=E.outB(cl(k),1.4),x=lp(1120,600,e);c.save();reset(c);c.globalAlpha=cl(k*2);
  c.fillStyle='rgba(16,18,24,.78)';RR(c,x,y,420,104,26);c.fill();c.strokeStyle='rgba(255,255,255,.14)';c.lineWidth=2;c.stroke();
  c.fillStyle=LG(c,0,y+24,0,y+80,[[0,'#7af07e'],[1,'#2fbf45']]);RR(c,x+20,y+24,56,56,14);c.fill();c.fillStyle='#fff';c.beginPath();c.ellipse(x+48,y+51,16,12,0,0,TAU);c.fill();
  font(c,{f:'M',w:700,s:30});c.textAlign='left';c.fillStyle='#fff';c.fillText(name,x+96,y+48);font(c,{f:'M',w:500,s:24});c.fillStyle='rgba(235,238,245,.72)';c.fillText('новое сообщение',x+96,y+82);
  c.textAlign='right';c.fillStyle='rgba(235,238,245,.5)';c.fillText('сейчас',x+400,y+46);c.restore();}
const LT_WIN={L:[.12,-1],R:[.15,-1],rc:'#ffd8a6',ra:1,rw:8,ka:.22,sa:.9,fill:['#22324c',.38]};
function windowScene(c,u){const g=BUF[2];reset(g);const push=E.ioS(cl((u+.6)/3.9));
  g.save();g.translate(450,1180);g.scale(1+.06*push,1+.06*push);g.translate(-450,-1180);
  city(g,u,push);
  // окно: рама и импосты, потолок, подоконник
  g.fillStyle='#07080b';g.fillRect(0,0,WW,150);g.fillStyle=LG(g,0,150,0,190,[[0,'#0b0c10'],[1,'rgba(11,12,16,0)']]);g.fillRect(0,150,WW,40);
  for(const x of [210,800]){g.fillStyle='#0a0b0f';g.fillRect(x-14,150,28,1300);g.fillStyle='rgba(255,200,140,.35)';g.fillRect(x+10,150,3,1300);}
  // пол — тёмный глянец, отражение окна
  g.fillStyle=LG(g,0,1440,0,HH,[[0,'#2a2224'],[.25,'#151215'],[1,'#07070a']]);g.fillRect(0,1440,WW,HH-1440);g.fillStyle='#050507';g.fillRect(0,1430,WW,14);
  g.save();g.globalCompositeOperation='screen';g.fillStyle=LG(g,0,1444,0,1900,[[0,'rgba(255,170,100,.42)'],[1,'rgba(255,170,100,0)']]);for(const [a,b] of [[0,196],[224,786],[814,WW]])g.fillRect(a,1444,b-a,460);
  glowDot(g,690,1520,520,'#ffb066',.35);g.restore();
  // отражение Макса на полу
  g.save();g.beginPath();g.rect(0,1444,WW,HH);g.clip();g.translate(0,2*1690);g.scale(1,-1);g.globalAlpha=.22;g.filter='blur(5px)';FIG.back(g,452,1690,1040,{breath:u*.35,LT:LT_WIN,shadowA:0});g.restore();
  FIG.back(g,452,1690,1040,{breath:u*.35,LT:LT_WIN,shadowA:.6});
  // свет солнца обтекает силуэт
  g.save();g.globalCompositeOperation='screen';glowDot(g,690,1105,700,'#ffae60',.35);g.restore();
  dust(g,u*25,690,1105,Math.PI*.9,1.4,900,50,3,.55);
  g.restore();reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ffa860','#26385a',.16,.7);
  notif(c,640,'Шеф',(u-1.15)/.45);notif(c,770,'Миша',(u-1.5)/.45);notif(c,900,'Вадим',(u-1.85)/.45);}

/* ================= 2. СТРОЙКА КЛУБА, МИША ================= */
const SITE={xl:-420,xr:420,h:420,z0:80,z1:2300,LAMPS:[700,1150,1650]};
let BANNER=null;function banner(){if(BANNER)return BANNER;const cv=mkc(900,220),x=cv.getContext('2d');x.fillStyle='#d8d2c4';x.fillRect(0,0,900,220);x.fillStyle='rgba(0,0,0,.12)';for(let i=0;i<9;i++)x.fillRect(i*100,0,3,220);
  x.fillStyle='#b8231c';x.fillRect(0,0,900,22);x.fillRect(0,198,900,22);x.fillStyle='#16181c';x.font="700 84px Osw";x.textAlign='center';x.textBaseline='middle';x.fillText('ОТКРЫТИЕ ЧЕРЕЗ 30 ДНЕЙ',450,112);return BANNER=cv;}
function siteCam(u){const d=E.ioC(cl((u-1.75)/1.0));return C3([lp(-60,50,d),-150,lp(140,300,d)],[lp(20,70,d),-165,1500],950);}
function siteEnv(g,cam,u,dim){const camz=cam.o.z,FOG=h3('#1c1612'),D=2600,lamp=z=>lampSum(z,SITE.LAMPS,170);
  g.fillStyle='#08070a';g.fillRect(0,0,WW,HH);
  corridor(g,cam,{z0:SITE.z0,z1:SITE.z1,n:110,xl:SITE.xl,xr:SITE.xr,h:SITE.h,
    ceil:z=>s3(surf(h3('#0d0c0d'),h3('#4a423a'),.05+.22*lamp(z),z,camz,FOG,D)),
    floor:z=>s3(surf(h3('#100e0e'),h3('#6e6152'),.06+.5*lamp(z),z,camz,FOG,D)),
    wallL:z=>s3(surf(h3('#121010'),h3('#5e5246'),.05+.42*lamp(z),z,camz,FOG,D)),
    wallR:z=>s3(surf(h3('#100e0f'),h3('#4e463e'),.05+.36*lamp(z),z,camz,FOG,D)),end:s3(h3('#17120f'))});
  // балки потолка, колонны
  for(let z=300;z<SITE.z1;z+=400){const f=1-fogK(z-camz,D);box3(g,cam,[SITE.xl,SITE.xr,-SITE.h+40,-SITE.h,z-20,z+20],{front:s3(m3(h3('#1c1917'),FOG,1-f)),top:null});}
  for(let z=1900;z>=500;z-=400)for(const x of [-260,260]){const f=1-fogK(z-camz,D),L=lamp(z);box3(g,cam,[x-30,x+30,0,-SITE.h,z-30,z+30],{front:s3(m3(m3(h3('#26221e'),h3('#7c6e5e'),.25*L),FOG,1-f)),left:s3(m3(h3('#1a1715'),FOG,1-f)),right:s3(m3(h3('#3a332c'),FOG,1-f))});}
  // строительные леса справа и баннер
  for(let z=700;z<=1500;z+=200){ln3(g,cam,[360,0,z],[360,-330,z],'#5b5348',4);ln3(g,cam,[395,0,z],[395,-330,z],'#3e3832',4);}
  for(const y of [-130,-300])ln3(g,cam,[360,y,700],[360,y,1500],'#6a6156',4);
  texPlane(g,cam,banner(),[356,-290,1380],[0,0,-560],[0,140,0],10,3);
  // кабели и лампочки под потолком
  g.strokeStyle='rgba(20,18,16,.9)';g.lineWidth=3;g.beginPath();for(let z=200;z<=2100;z+=60){const q=cam.P(-40+Math.sin(z*.01)*20,-390+30*Math.sin(z*.013),z);if(q[2]>3){z===200?g.moveTo(q[0],q[1]):g.lineTo(q[0],q[1]);}}g.stroke();
  for(let z=300;z<=2100;z+=300)glow3(g,cam,[-40,-372,z],40,'#ffcf8a',.8);
  // прожекторы на треногах: свет на полу и конус
  for(const [x,y,z] of [[-200,-175,700],[230,-195,1150],[-70,-150,1650]]){const b=cam.P(x,0,z),q=cam.P(x,y,z);if(q[2]<=3)continue;
    g.strokeStyle='#1a1816';g.lineWidth=4*q[3];g.beginPath();g.moveTo(q[0],q[1]);g.lineTo(b[0]-30*q[3],b[1]);g.moveTo(q[0],q[1]);g.lineTo(b[0]+30*q[3],b[1]);g.moveTo(q[0],q[1]);g.lineTo(b[0],b[1]);g.stroke();
    glowDot(g,q[0],q[1],300*q[3],'#ffc070',1);glowDot(g,q[0],q[1],80*q[3],'#fff1d6',1.2);pool(g,b[0],b[1],460*q[3],130*q[3],'#ffb860',.8);}
  haze3(g,cam,1100,-200,.09,'#ffd3a0',8,5,u);haze3(g,cam,1800,-220,.07,'#ffc890',6,9,u);
  if(dim>0){g.fillStyle=`rgba(0,0,0,${dim})`;g.fillRect(0,0,WW,HH);}}
// неон будущего клуба: отрезки в 3D → экран
function neon(cam,u){const S=[],box=(x0,x1,y0,y1,z0,z1,col)=>{const P=[[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]];
    for(const [a,b] of [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]])S.push([P[a],P[b],col]);};
  const M='#ff3ea5',CY='#3fd6ff',GO='#ffcf5a';
  box(-330,-250,0,-110,480,1050,M);for(const y of [-170,-230])S.push([[-418,y,480],[-418,y,1050],M]);
  for(let z=520;z<=1000;z+=80){S.push([[-212,0,z],[-212,-70,z],M]);for(let k=0;k<6;k++){const a=k/6*TAU,b=(k+1)/6*TAU;S.push([[-212+18*Math.cos(a),-74,z+18*Math.sin(a)],[-212+18*Math.cos(b),-74,z+18*Math.sin(b)],M]);}}
  box(-260,260,0,-60,1350,1520,CY);box(-80,80,-60,-140,1380,1430,CY);box(-250,-190,-60,-270,1360,1420,CY);box(190,250,-60,-270,1360,1420,CY);
  for(let x=-180;x<=180;x+=72)S.push([[x,0,800],[x,0,1250],CY]);for(let z=800;z<=1250;z+=75)S.push([[-180,0,z],[180,0,z],CY]);
  for(let k=0;k<14;k++){const a=k/14*TAU,b=(k+1)/14*TAU;S.push([[38*Math.cos(a),-300+38*Math.sin(a),1050],[38*Math.cos(b),-300+38*Math.sin(b),1050],GO]);}S.push([[0,-338,1050],[0,-418,1050],GO]);
  const out=[];for(const [a,b,col] of S){const p=cam.P(...a),q=cam.P(...b);if(p[2]>3&&q[2]>3)out.push([p,q,col]);}return out;}
function dancer(g,x,y,s,col,ph,a){g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha*=a;g.lineCap='round';g.lineJoin='round';const b=Math.sin(ph)*8,arm=Math.sin(ph*.5)*.5;
  const st=()=>{g.beginPath();g.arc(0,-168+b,15,0,TAU);g.moveTo(0,-150+b);g.lineTo(0,-90+b);g.moveTo(0,-140+b);g.lineTo(-30,-185+b+arm*20);g.moveTo(0,-140+b);g.lineTo(32,-180+b-arm*24);
    g.moveTo(0,-90+b);g.lineTo(-18,-40);g.lineTo(-22,0);g.moveTo(0,-90+b);g.lineTo(20,-44);g.lineTo(18,0);};
  g.strokeStyle=rgba(col,.35);g.lineWidth=14;st();g.stroke();g.strokeStyle=col;g.lineWidth=4;st();g.stroke();g.strokeStyle='#ffffff';g.lineWidth=1.6;st();g.stroke();g.restore();}
function neonDraw(g,segs,cam,u,on){g.save();g.globalCompositeOperation='screen';g.lineCap='round';
  segs.forEach(([p,q,col],i)=>{const k=on(i);if(k<=0)return;const w=Math.max(1.4,3*Math.min(p[3],q[3]));
    g.globalAlpha=k*.45;g.strokeStyle=col;g.lineWidth=w*5;g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke();
    g.globalAlpha=k;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke();g.strokeStyle='#ffffff';g.lineWidth=w*.4;g.stroke();});
  const DZ=[[-120,900],[-30,1060],[70,950],[150,1150],[-150,1180],[20,1210],[115,860]];
  DZ.forEach(([x,z],i)=>{const p=cam.P(x,0,z);if(p[2]<=3)return;const k=on(segs.length*.6+i*3);if(k<=0)return;dancer(g,p[0],p[1],p[3]*1.0,i%2?'#3fd6ff':'#ff3ea5',u*7.5+i*1.7,k);});
  g.restore();}
let TXT=null;function txtPts(){if(TXT)return TXT;const cv=mkc(1080,420),x=cv.getContext('2d');x.font="700 190px Osw";x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText('−600 000 $',540,210);
  const d=x.getImageData(0,0,1080,420).data,P=[];for(let y=0;y<420;y+=5)for(let i=0;i<1080;i+=5)if(d[(y*1080+i)*4+3]>128)P.push([i,y+700]);
  const r=rng(77);for(let i=P.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[P[i],P[j]]=[P[j],P[i]];}return TXT={pts:P};}
function bigNumP(c,a,sh){c.save();reset(c);c.translate(sn(sh*8,3)*sh*10,sn(sh*8,4)*sh*10);c.globalAlpha=a;font(c,{f:'O',w:700,s:190});c.textAlign='center';c.textBaseline='middle';
  c.shadowColor='rgba(255,30,30,.85)';c.shadowBlur=60;c.fillStyle='#ff2a2a';c.fillText('−600 000 $',540,910);c.shadowBlur=14;c.shadowColor='rgba(0,0,0,.6)';
  c.fillStyle=LG(c,0,830,0,990,[[0,'#ffb3a0'],[.45,'#ff3b30'],[1,'#b0120c']]);c.fillText('−600 000 $',540,910);
  font(c,{f:'J',w:500,s:30,ls:4});c.fillStyle='rgba(255,220,210,.85)';c.shadowBlur=0;c.fillText('ДЫРА В КАССЕ КЛУБА',540,1040);c.restore();}
const LT_MIS={L:[.85,-.45],R:[-.95,-.25],rc:'#8fbaff',ra:.9,rw:5,ka:.62,sa:.82,hot:'#ffe0b8',fill:['#2a1c14',.18]};
function site(c,u){const cam=siteCam(u),tM=wordT(3,'месяц')-PT.s2,tS=wordT(3,'шестьсот')-PT.s2,p0=tM+.08,arr=Math.max(tS+.3,p0+1.15);
  const g=BUF[2];reset(g);siteEnv(g,cam,u,u>tS?lp(0,.45,cl((u-tS)/.4)):0);
  // неон: появляется по частям, на «месяц» мигает и гаснет
  const segs=neon(cam,u),n=segs.length,on0=tM-1.25;
  const on=i=>{const s=on0+i/n*.75;if(u<s)return 0;let k=cl((u-s)/.12);if(u>tM){const f=(u-tM)/.3;k*=f>1?0:(H1(Math.floor(u*40)+i*.3)>.45+f*.5?1:0)*(1-f*.6);}return k;};
  if(u>on0&&u<tM+.35)neonDraw(g,segs,cam,u,on);
  reset(c);const bf=u<1.75?8:lp(8,0,E.ioC(cl((u-1.75)/.8)));c.save();if(bf>.3)c.filter=`blur(${bf.toFixed(1)}px)`;c.drawImage(g.canvas,0,0);c.restore();
  // Миша — передний план: в фокусе, потом уезжает влево и размывается
  if(u<2.9){const d=E.ioC(cl((u-1.75)/.95)),mx=lp(250,-460,d),mb=lp(0,16,d);
    const arm=E.ioC(cl((u-.2)/.6)),fl=u>.95&&u<1.9?Math.max(0,Math.sin((u-.95)/.95*TAU*2-Math.PI/2)*.5+.5):0;
    const words=SUB[3].w.filter(w=>w.a-PT.s2<2.6),tk=words.some(w=>u>=w.a-PT.s2&&u<w.b-PT.s2)?(.45+.45*Math.abs(Math.sin(u*17))):0;
    const bl=u>2.0&&u<2.13?1:0;
    c.save();if(mb>.3)c.filter=`blur(${mb.toFixed(1)}px)`;FIG.side(c,mx,240,1.25,{arm,flick:fl,talk:tk,brow:cl((u-.6)/.3)*(u<2.2?1:0),blink:bl,LT:LT_MIS});c.restore();}
  // частицы неона летят в «−600 000 $»
  if(u>p0){const segs0=neon(siteCam(tM-.05),tM-.05),T=txtPts(),K=Math.min(760,T.pts.length),r=rng(5),src=[];
    for(let i=0;i<K;i++){const s=segs0[Math.floor(r()*segs0.length)],k=r();src.push([lp(s[0][0],s[1][0],k),lp(s[0][1],s[1][1],k),s[2]]);}
    const f=cl((u-p0)/(arr-p0)),fa=u<arr?1:cl(1-(u-arr)/.35);
    if(fa>0){c.save();c.globalCompositeOperation='screen';c.lineCap='round';const P=(i,dd)=>{const p=T.pts[i],s=src[i];return [lp(s[0],p[0],dd)+Math.sin(i+dd*6)*40*(1-dd),lp(s[1],p[1],dd)-Math.sin(dd*Math.PI)*140*H1(i*.7)];};
      for(let i=0;i<K;i++){const d=E.ioC(cl(f*1.2-H1(i*1.3)*.2)),d0=E.ioC(cl(f*1.2-H1(i*1.3)*.2-.05)),a1=P(i,d),a0=P(i,d0);
      c.strokeStyle=d>.9?'#ff5a3c':src[i][2];c.globalAlpha=fa*(.55+.45*H1(i));c.lineWidth=3.2;c.beginPath();c.moveTo(a0[0],a0[1]);c.lineTo(a1[0],a1[1]);c.stroke();}c.restore();}
    if(u>arr-.12)bigNumP(c,cl((u-arr+.12)/.2),Math.max(0,1-(u-arr)/.5));}
  finP(c,0,'#ffa860','#1e2c44',.18,.78);}

/* ================= 3. НОЧНОЙ КОРИДОР БОЛЬНИЦЫ ================= */
let SIGN=null;function signTex(){if(SIGN)return SIGN;const cv=mkc(640,120),x=cv.getContext('2d');x.fillStyle='#f2f4f2';x.fillRect(0,0,640,120);x.fillStyle='#b3201b';x.font="700 74px Osw";x.textAlign='center';x.textBaseline='middle';x.fillText('РЕАНИМАЦИЯ',320,64);return SIGN=cv;}
const LT_HOS={L:[0,-1],R:[0,-1],rc:'#d6f3ff',ra:.75,rw:6,ka:.45,sa:.78,fill:['#1c3a3a',.25]};
function hosp(c,u){const walkE=3.0,zM=760+170*Math.min(u,walkE)-(u>walkE-.5?85*E.inQ(cl((u-walkE+.5)/.5)):0),camZ=lp(330,1000,E.outC(cl(u/5.8)));
  const cam=C3([0,-150,camZ],[0,-140,camZ+1000],1060),camz=camZ,FOG=h3('#030707'),D=1300,LAMPS=[300,620,940,1260],fl=(H1(Math.floor(u*14))>.82)?.35:1;
  const lamp=z=>{let s=0;for(const zl of LAMPS){const d=(z-zl)/68;s+=(zl===940?fl:1)/(1+d*d*d*d);}return s;};
  const g=BUF[2];reset(g);g.fillStyle='#030606';g.fillRect(0,0,WW,HH);
  const low=z=>s3(surf(h3('#030a0a'),h3('#2f6a62'),.02+.5*lamp(z),z,camz,FOG,D)),up=z=>s3(surf(h3('#060909'),h3('#9fb7b2'),.02+.55*lamp(z),z,camz,FOG,D));
  corridor(g,cam,{z0:60,z1:1500,n:120,xl:-150,xr:150,h:290,ceil:z=>s3(surf(h3('#040606'),h3('#b9c9c5'),.02+.6*lamp(z),z,camz,FOG,D)),
    floor:z=>s3(surf(h3('#030606'),h3('#46625e'),.02+.45*lamp(z),z,camz,FOG,D)),wallL:up,wallR:up,end:s3(h3('#0d1615'))});
  for(const x of [-149,149])corridor(g,cam,{z0:60,z1:1500,n:90,xl:x,xr:x,h:110,[x<0?'wallL':'wallR']:low});
  grid3(g,cam,{plane:'floor',x0:-150,x1:150,z0:60,z1:1500,s:50,camz,D,col:'#000000',a:.35,w:1.4});
  for(const x of [-147,147])ln3(g,cam,[x,-112,60],[x,-112,1500],'#3a2e22',6);
  // лампы на потолке и их отражения на полу
  for(const z of LAMPS){const k=z===940?fl:1;fq(g,cam,[[-45,-289,z-40],[45,-289,z-40],[45,-289,z+40],[-45,-289,z+40]],rgba('#e8fbff',.9*k));glow3(g,cam,[0,-285,z],230,'#cfefff',.5*k);refl3(g,cam,[0,-285,z],120,'#bfe6ff',.32*k,5);}
  // двери палат
  for(let i=4;i>=0;i--)for(const sd of [-1,1]){const z0=260+i*250+(sd>0?110:0),z1=z0+100,x=sd*149,f=1-fogK(z0-camz,D);
    fq(g,cam,[[x,0,z0],[x,0,z1],[x,-212,z1],[x,-212,z0]],s3(m3(h3('#2a2f2c'),FOG,1-f)));fq(g,cam,[[x,-140,z0+30],[x,-140,z1-30],[x,-190,z1-30],[x,-190,z0+30]],s3(m3(h3('#0b1418'),FOG,1-f)));}
  // в конце: двустворчатая дверь, матовые окна светятся, табличка и красная лампа
  fq(g,cam,[[-110,0,1499],[110,0,1499],[110,-235,1499],[-110,-235,1499]],'#1b2523');
  for(const sd of [-1,1]){fq(g,cam,[[sd*6,0,1498],[sd*104,0,1498],[sd*104,-228,1498],[sd*6,-228,1498]],'#2c3634');
    const w=fq(g,cam,[[sd*30,-120,1497],[sd*84,-120,1497],[sd*84,-200,1497],[sd*30,-200,1497]],'#bfe9ea');if(w){g.save();PP(g,w);g.clip();g.fillStyle='rgba(120,200,210,.35)';g.fillRect(0,0,WW,HH);g.restore();}
    fq(g,cam,[[sd*14,-96,1497],[sd*30,-96,1497],[sd*30,-110,1497],[sd*14,-110,1497]],'#8a9894');}
  glow3(g,cam,[0,-160,1490],260,'#9fe6ee',.35);
  texPlane(g,cam,signTex(),[-80,-262,1496],[160,0,0],[0,30,0],6,2);glow3(g,cam,[0,-248,1490],180,'#ffffff',.25);
  const rp=.75+.25*Math.sin(u*TAU*.8);glow3(g,cam,[0,-280,1494],34,'#ff2a1a',1.2*rp);glow3(g,cam,[0,-280,1494],260,'#ff2a1a',.45*rp);refl3(g,cam,[0,-280,1494],140,'#ff2a1a',.35*rp,5);
  // Макс идёт к двери с сумкой; у двери сумка соскальзывает на пол
  const q=cam.P(16,0,zM),hgt=182*q[3],ph=u<walkE?(u*.95)%1:undefined,drop=cl((u-3.15)/.45),bow=E.ioS(cl((u-3.7)/.9));
  g.save();g.beginPath();g.rect(0,q[1],WW,HH);g.clip();g.translate(0,2*q[1]);g.scale(1,-1);g.globalAlpha=.2;g.filter='blur(4px)';FIG.back(g,q[0],q[1],hgt,{walk:ph,bag:1,drop,bow,LT:LT_HOS,shadowA:0});g.restore();
  FIG.back(g,q[0],q[1],hgt,{walk:ph,bag:1,drop,bow,LT:LT_HOS,shadowA:.55});
  haze3(g,cam,900,-200,.08,'#bfe6ff',6,3,u);
  reset(c);c.drawImage(g.canvas,0,0);finP(c,0,'#ffb07a','#0f3a44',.16,.82);}

/* ================= монтаж ================= */
CLIP.init=async()=>{banner();signTex();txtPts();};
CLIP.draw=(c,t,i)=>{reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);let lab='',la=1;
  if(t<PT.s2){if(t<PT.win){truck(c,t);lab='МУСОРОВОЗ · МОСКВА';}
    // вертикальная шторка: слева направо открывается окно на Сити
    if(t>=PT.wipe){const k=E.ioC(cl((t-PT.wipe)/.5)),x=lp(WW,0,k);const tmp=BUF[1];reset(tmp);windowScene(tmp,t-PT.win);
      c.save();c.beginPath();c.rect(x,0,WW-x,HH);c.clip();c.drawImage(tmp.canvas,0,0);c.restore();
      if(k<1){c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(c,x-60,0,x+20,0,[[0,'rgba(255,220,180,0)'],[.7,'rgba(255,230,200,.85)'],[1,'rgba(255,255,255,0)']]);c.fillRect(x-60,0,80,HH);c.restore();}
      if(k>.5)lab='МОСКВА-СИТИ · УТРО';}
    // уход: быстрый смаз влево
    if(t>PT.s2-.14){const k=(t-PT.s2+.14)/.14,cv=BUF[0];reset(cv);cv.drawImage(c.canvas,0,0);reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);c.save();c.filter=`blur(${(18*k).toFixed(0)}px)`;c.drawImage(cv.canvas,-k*260,0);c.restore();}}
  else if(t<PT.s3){site(c,t-PT.s2);lab='КЛУБ МИШИ · СТРОЙКА';
    if(t<PT.s2+.14){const k=1-(t-PT.s2)/.14,cv=BUF[0];reset(cv);cv.drawImage(c.canvas,0,0);reset(c);c.fillStyle='#000';c.fillRect(0,0,WW,HH);c.save();c.filter=`blur(${(18*k).toFixed(0)}px)`;c.drawImage(cv.canvas,k*260,0);c.restore();}
    if(t>PT.s3-.25){c.save();reset(c);c.fillStyle=`rgba(0,0,0,${cl((t-PT.s3+.25)/.25)})`;c.fillRect(0,0,WW,HH);c.restore();}}
  else{hosp(c,t-PT.s3);lab='ДЕТСКАЯ БОЛЬНИЦА · НОЧЬ';if(t<PT.s3+.3){c.save();reset(c);c.fillStyle=`rgba(0,0,0,${1-(t-PT.s3)/.3})`;c.fillRect(0,0,WW,HH);c.restore();}
    if(t>PT.T-.5){c.save();reset(c);c.fillStyle=`rgba(0,0,0,${cl((t-PT.T+.5)/.5)})`;c.fillRect(0,0,WW,HH);c.restore();}}
  hud(c,lab,la);subDraw(c,t);grain(c,i||0,.045);};
