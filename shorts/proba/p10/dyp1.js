"use strict";
/* «Духless» — проба кадра «Кабинет шефа» как у Династии (01.12; Андрей на v10: «человек стоит хуй знает где,
   шеф только по аудио, лампа хуй знает где»). Шеф за столом лицом к нам, по пояс и крупно, плоско, 1–2 цвета на сцену;
   лампа стоит на столе, город за окном мягкий; на «подпись» договор едет к нам по столу.
   Кадр: node render.mjs dyp1 - <папка> shots 0.5,2.6   Ролик: N=105 node render.mjs dyp1 - out.mp4 */
const DP={};
CLIP.init=async()=>{};

// ---------- окно и город (мягко, как размытый фон) ----------
function dpCity(){return cache('dp1city',1080,1200,(c,w,h)=>{
  c.fillStyle=LG(c,0,0,0,h,[[0,'#4b3f7c'],[.45,'#b0709a'],[.72,'#ef9f7a'],[.86,'#ffc98a'],[1,'#ffd9a0']]);c.fillRect(0,0,w,h);
  c.fillStyle=RG(c,640,930,0,420,[[0,'rgba(255,236,190,.95)'],[.25,'rgba(255,200,140,.5)'],[1,'rgba(255,170,120,0)']]);c.fillRect(0,0,w,h);
  c.filter='blur(5px)';
  const T=[[150,640,70],[230,560,60],[300,700,80],[390,480,64],[470,600,90],[560,430,70],[640,380,58],[700,520,84],[790,620,66],[860,470,76],[950,660,70]];
  for(const [x,y,tw] of T){c.fillStyle=LG(c,0,y,0,1100,[[0,'#d9a3b6'],[1,'#9a6c93']]);c.fillRect(x-tw/2,y,tw,1100-y);
    c.fillStyle='rgba(255,240,215,.55)';for(let j=y+30;j<1080;j+=26)for(let i=x-tw/2+10;i<x+tw/2-8;i+=16)if(H2(i,j)>.62)c.fillRect(i,j,6,8);}
  c.fillStyle='#8c5f86';c.beginPath();c.moveTo(0,1000);for(let x=0;x<=1080;x+=40)c.lineTo(x,960+H1(x)*40);c.lineTo(1080,1200);c.lineTo(0,1200);c.fill();
  c.filter='none';});}

function dpRoom(c,t){
  // стена тёмная тёплая
  c.fillStyle=LG(c,0,0,0,1200,[[0,'#1d1316'],[1,'#2c1c1c']]);c.fillRect(-200,-200,1480,1500);
  // окно с городом
  c.save();RR(c,90,200,900,960,6);c.clip();c.drawImage(dpCity(),0,0);
  c.fillStyle=LG(c,0,200,0,1160,[[0,'rgba(20,10,30,.15)'],[1,'rgba(20,10,30,0)']]);c.fillRect(90,200,900,960);c.restore();
  c.fillStyle='#120b0e';for(const x of [90,390,690,976])c.fillRect(x-7,200,14,960);c.fillRect(83,193,914,16);c.fillRect(83,1150,914,20);
  // пылинки в луче окна
  dyDust(c,t,26,'#ffd7a8',5,.7);}

// ---------- шеф: плоско, крупно, одинаково весь ролик ----------
const SK='#e3a982',SKS='#bf7f5c',SKD='#a7694c',SUIT='#232a3d',SUITD='#181d2b',RIM='#ffc3a8';
function dpChief(c,t,o){const bl=o.blink,cx=540;
  // плечи и пиджак
  c.fillStyle=SUIT;c.beginPath();c.moveTo(cx-280,1200);c.lineTo(cx-268,905);c.quadraticCurveTo(cx-258,815,cx-160,800);c.lineTo(cx+160,800);c.quadraticCurveTo(cx+258,815,cx+268,905);c.lineTo(cx+280,1200);c.closePath();c.fill();
  // тень на правой половине пиджака
  c.fillStyle=SUITD;c.beginPath();c.moveTo(cx+40,800);c.lineTo(cx+160,800);c.quadraticCurveTo(cx+258,815,cx+268,905);c.lineTo(cx+280,1200);c.lineTo(cx+60,1200);c.closePath();c.fill();
  // контровой свет окна по плечам
  c.strokeStyle=RIM;c.globalAlpha=.75;c.lineWidth=5;c.beginPath();c.moveTo(cx-270,930);c.quadraticCurveTo(cx-260,818,cx-160,803);c.stroke();
  c.beginPath();c.moveTo(cx+270,930);c.quadraticCurveTo(cx+260,818,cx+160,803);c.stroke();c.globalAlpha=1;
  // рубашка, галстук, лацканы
  c.fillStyle='#f1ece6';c.beginPath();c.moveTo(cx-62,795);c.lineTo(cx+62,795);c.lineTo(cx+8,1010);c.lineTo(cx-8,1010);c.closePath();c.fill();
  c.fillStyle='#d6cec6';c.beginPath();c.moveTo(cx,800);c.lineTo(cx+62,795);c.lineTo(cx+8,1010);c.closePath();c.fill();
  c.fillStyle='#a8302d';c.beginPath();c.moveTo(cx-20,820);c.lineTo(cx+20,820);c.lineTo(cx+30,1000);c.lineTo(cx,1040);c.lineTo(cx-30,1000);c.closePath();c.fill();
  c.fillStyle='#86221f';c.beginPath();c.moveTo(cx,820);c.lineTo(cx+20,820);c.lineTo(cx+30,1000);c.lineTo(cx,1040);c.closePath();c.fill();
  c.fillStyle='#c53b36';c.beginPath();c.moveTo(cx-22,800);c.lineTo(cx+22,800);c.lineTo(cx+16,826);c.lineTo(cx-16,826);c.closePath();c.fill();
  c.fillStyle='#2e3650';c.beginPath();c.moveTo(cx-70,795);c.lineTo(cx-150,815);c.lineTo(cx-60,1060);c.lineTo(cx-14,1040);c.closePath();c.fill();
  c.fillStyle='#1c2233';c.beginPath();c.moveTo(cx+70,795);c.lineTo(cx+150,815);c.lineTo(cx+60,1060);c.lineTo(cx+14,1040);c.closePath();c.fill();
  // шея
  c.fillStyle=SKS;c.beginPath();c.moveTo(cx-52,720);c.lineTo(cx+52,720);c.lineTo(cx+60,800);c.lineTo(cx-60,800);c.closePath();c.fill();
  c.fillStyle=SKD;c.fillRect(cx-52,722,104,22);
  // голова
  const hy=600+Math.sin(t*1.3)*2;c.save();c.translate(0,hy-575);
  // уши
  for(const s of [-1,1]){c.fillStyle=s<0?SK:SKS;c.beginPath();c.ellipse(cx+s*122,585,22,36,0,0,TAU);c.fill();c.fillStyle=SKD;c.beginPath();c.ellipse(cx+s*124,588,9,18,0,0,TAU);c.fill();}
  c.fillStyle=SK;c.beginPath();c.ellipse(cx,565,122,150,0,0,TAU);c.fill();
  // тень на правой половине лица (лампа слева)
  c.save();c.beginPath();c.ellipse(cx,565,122,150,0,0,TAU);c.clip();c.fillStyle=SKS;c.beginPath();c.moveTo(cx+18,380);c.bezierCurveTo(cx+40,520,cx+10,620,cx+44,740);c.lineTo(cx+200,740);c.lineTo(cx+200,380);c.closePath();c.fill();
  // блик лысины
  c.fillStyle='rgba(255,236,214,.55)';c.beginPath();c.ellipse(cx-38,450,42,20,-.35,0,TAU);c.fill();
  // контровой свет справа
  c.strokeStyle=RIM;c.lineWidth=6;c.globalAlpha=.8;c.beginPath();c.ellipse(cx,565,119,147,0,-1.2,.9);c.stroke();c.restore();
  // седина по бокам
  c.fillStyle='#8f8b88';for(const s of [-1,1]){c.beginPath();c.moveTo(cx+s*118,500);c.quadraticCurveTo(cx+s*134,560,cx+s*116,630);c.lineTo(cx+s*100,620);c.quadraticCurveTo(cx+s*110,560,cx+s*100,505);c.closePath();c.fill();}
  // морщины на лбу
  c.strokeStyle=SKD;c.lineWidth=3;c.lineCap='round';for(const y of [470,490])c.beginPath(),c.moveTo(cx-48,y),c.quadraticCurveTo(cx,y-8,cx+48,y),c.stroke();
  // брови — нахмурены
  c.fillStyle='#4b4038';for(const s of [-1,1]){c.beginPath();c.moveTo(cx+s*18,532);c.lineTo(cx+s*86,522);c.lineTo(cx+s*86,534);c.lineTo(cx+s*20,546);c.closePath();c.fill();}
  // глаза
  for(const s of [-1,1]){const ex=cx+s*50,ey=566;c.fillStyle='#fbf3ea';c.beginPath();c.ellipse(ex,ey,27,13,0,0,TAU);c.fill();
    c.save();c.beginPath();c.ellipse(ex,ey,27,13,0,0,TAU);c.clip();c.fillStyle='#4a3527';c.beginPath();c.arc(ex+3,ey+1,11,0,TAU);c.fill();c.fillStyle='#120c0a';c.beginPath();c.arc(ex+3,ey+1,5,0,TAU);c.fill();
    c.fillStyle='#fff';c.beginPath();c.arc(ex,ey-3,2.5,0,TAU);c.fill();
    // тяжёлое веко + моргание
    c.fillStyle=s<0?SK:SKS;c.fillRect(ex-30,ey-16,60,lp(9,30,bl));c.restore();
    c.strokeStyle='#3b2a22';c.lineWidth=3;c.beginPath();c.moveTo(ex-28,ey-7+lp(0,16,bl));c.lineTo(ex+28,ey-7+lp(0,16,bl));c.stroke();}
  // очки
  c.strokeStyle='#2a2422';c.lineWidth=4;for(const s of [-1,1]){RR(c,cx+s*50-40,544,80,46,10);c.stroke();}c.beginPath();c.moveTo(cx-10,560);c.lineTo(cx+10,560);c.stroke();
  // нос
  c.fillStyle=SKD;c.beginPath();c.moveTo(cx+6,570);c.lineTo(cx+22,640);c.lineTo(cx-4,648);c.closePath();c.fill();
  c.fillStyle=SKD;c.beginPath();c.ellipse(cx-14,648,8,4,0,0,TAU);c.ellipse(cx+16,648,8,4,0,0,TAU);c.fill();
  // усы и рот — уголки вниз
  c.fillStyle='#7d7570';c.beginPath();c.moveTo(cx-46,676);c.quadraticCurveTo(cx,656,cx+46,676);c.quadraticCurveTo(cx,670,cx-46,676);c.fill();
  c.strokeStyle='#6a3f33';c.lineWidth=4;c.beginPath();c.moveTo(cx-30,692);c.quadraticCurveTo(cx,686,cx+30,692);c.stroke();
  c.strokeStyle=SKD;c.lineWidth=3;c.beginPath();c.moveTo(cx-62,640);c.quadraticCurveTo(cx-56,680,cx-38,700);c.stroke();c.beginPath();c.moveTo(cx+62,640);c.quadraticCurveTo(cx+56,680,cx+38,700);c.stroke();
  c.restore();}

// руки — просто, как у них: рукав, манжета, ладонь-варежка
function dpArm(c,s,hx,hy){const sx=540+s*250;
  c.fillStyle=s<0?SUIT:SUITD;c.beginPath();c.moveTo(sx-s*10,930);c.quadraticCurveTo(sx+s*20,1100,hx+s*40,hy-10);c.lineTo(hx-s*50,hy+20);c.quadraticCurveTo(sx-s*90,1080,sx-s*90,940);c.closePath();c.fill();
  c.fillStyle='#f1ece6';c.beginPath();c.ellipse(hx,hy+4,48,22,s*.25,0,TAU);c.fill();
  c.fillStyle=s<0?SK:SKS;RR(c,hx-46,hy-4,92,58,24);c.fill();
  c.fillStyle=SKD;c.beginPath();c.ellipse(hx-s*40,hy+18,16,24,s*.4,0,TAU);c.fill();
  c.strokeStyle=SKD;c.lineWidth=2;for(let i=1;i<4;i++){c.beginPath();c.moveTo(hx-46+i*23,hy+30);c.lineTo(hx-46+i*23,hy+52);c.stroke();}}

// ---------- стол, лампа, договор ----------
function dpDesk(c,t){
  c.fillStyle=LG(c,0,1180,0,1920,[[0,'#3a2219'],[.4,'#5a3424'],[1,'#7a4a33']]);c.beginPath();c.moveTo(-200,1180);c.lineTo(1280,1180);c.lineTo(1280,2000);c.lineTo(-200,2000);c.closePath();c.fill();
  c.fillStyle='#24140f';c.fillRect(-200,1172,1480,14);
  c.strokeStyle='rgba(30,14,8,.35)';c.lineWidth=3;for(let i=0;i<9;i++){const y=1230+i*i*9;c.beginPath();c.moveTo(-200,y);c.bezierCurveTo(300,y+8,700,y-10,1280,y+4);c.stroke();}
  // свет лампы на столе
  const fl=.94+.06*Math.sin(t*9)*Math.sin(t*3.1);
  c.save();c.beginPath();c.rect(-200,1186,1480,900);c.clip();c.globalCompositeOperation='screen';c.fillStyle=RG(c,230,1290,0,520,[[0,`rgba(255,220,150,${.55*fl})`],[.5,`rgba(255,170,90,${.18*fl})`],[1,'rgba(255,150,80,0)']]);c.fillRect(-200,1100,1100,800);c.restore();}

function dpLamp(c,t){const x=225,b=1300;
  c.fillStyle='rgba(10,5,3,.45)';c.beginPath();c.ellipse(x+30,b+10,130,26,0,0,TAU);c.fill();
  c.fillStyle='#b8893c';c.beginPath();c.ellipse(x,b,92,22,0,0,TAU);c.fill();c.fillStyle='#8a6226';c.fillRect(x-92,b-14,184,14);c.fillStyle='#d6aa55';c.beginPath();c.ellipse(x,b-14,92,20,0,0,TAU);c.fill();
  c.fillStyle='#c9993f';c.fillRect(x-9,b-210,18,200);c.fillStyle='#e6c071';c.fillRect(x-9,b-210,6,200);
  // свечение под абажуром
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,b-200,0,260,[[0,'rgba(255,230,160,.85)'],[.4,'rgba(255,190,110,.25)'],[1,'rgba(255,170,90,0)']]);c.fillRect(x-300,b-460,600,500);c.restore();
  c.fillStyle='#1f6b4a';c.beginPath();c.moveTo(x-150,b-200);c.lineTo(x+150,b-200);c.quadraticCurveTo(x+130,b-268,x,b-276);c.quadraticCurveTo(x-130,b-268,x-150,b-200);c.closePath();c.fill();
  c.fillStyle='#2d9466';c.beginPath();c.moveTo(x-150,b-200);c.lineTo(x-10,b-200);c.lineTo(x-14,b-274);c.quadraticCurveTo(x-130,b-266,x-150,b-200);c.closePath();c.fill();
  c.fillStyle='#ffe8b0';c.beginPath();c.ellipse(x,b-200,150,12,0,0,TAU);c.fill();}

function dpPaperTex(){return cache('dp1paper',600,820,(c,w,h)=>{
  c.fillStyle='#f6f1e7';c.fillRect(0,0,w,h);c.fillStyle='#e8e0d0';c.fillRect(w-26,0,26,h);
  tx(c,'ДОГОВОР',w/2,100,{f:'O',w:700,s:62,c:'#2a2422',ls:6});tx(c,'КРЕДИТНЫЙ · № 4417',w/2,148,{f:'J',w:600,s:22,c:'#6b625a',ls:2});
  c.fillStyle='#b8ada0';for(let i=0;i<11;i++){const y=210+i*36;c.fillRect(60,y,(i%4==3?300:480),8);}
  tx(c,'«РАЙ МИЛЛИОНЕРОВ»',w/2,640,{f:'O',w:600,s:30,c:'#8a2f2a',ls:2});
  c.strokeStyle='#2a2422';c.lineWidth=3;c.beginPath();c.moveTo(70,760);c.lineTo(330,760);c.stroke();tx(c,'ПОДПИСЬ',200,795,{f:'J',w:600,s:20,c:'#6b625a',ls:3});
  c.strokeStyle='#c4302a';c.lineWidth=6;c.beginPath();c.moveTo(80,705);c.lineTo(120,745);c.moveTo(120,705);c.lineTo(80,745);c.stroke();});}

// договор на столе: k=0 — под рукой шефа, k=1 — у нас перед носом
function dpPaper(c,k,t){const e=eo5(k);
  const x=lp(560,560,e),y=lp(1235,1640,e),s=lp(.42,.9,e),sq=lp(.42,.62,e),r=lp(-.06,.04,e);
  c.save();c.translate(x+10,y+16);c.rotate(r);c.scale(s,s*sq);c.fillStyle='rgba(15,6,3,.45)';RR(c,-300,-410,600,820,10);c.fill();c.restore();
  c.save();c.translate(x,y);c.rotate(r);c.scale(s,s*sq);c.drawImage(dpPaperTex(),-300,-410);
  // свет лампы по листу
  c.fillStyle=LG(c,-300,0,300,0,[[0,'rgba(255,220,160,.22)'],[1,'rgba(40,20,10,.18)']]);c.fillRect(-300,-410,600,820);c.restore();
  // ручка рядом, едет вместе с листом
  c.save();c.translate(x+lp(150,330,e),y+lp(10,40,e));c.rotate(-.5+lp(0,.15,e));c.scale(s,s);
  c.fillStyle='rgba(15,6,3,.4)';RR(c,-150,8,300,20,10);c.fill();c.fillStyle='#16161a';RR(c,-150,-10,300,22,11);c.fill();
  c.fillStyle='#d4a948';c.fillRect(70,-10,14,22);c.fillRect(-150,-4,40,4);c.fillStyle='#3a3a44';RR(c,-146,-7,200,6,3);c.fill();c.restore();}

const DPW=[{t:'ДОГОВОР',a:.25},{t:'НА',a:1.55},{t:'ПОДПИСЬ',a:1.75,acc:1}];
CLIP.draw=(c,t)=>{
  const z=lp(1,1.07,ss(0,3.5,t));c.save();c.translate(540,880);c.scale(z,z);c.translate(-540,-880);
  dpRoom(c,t);
  const bl=Math.max(ss(1.0,1.06,t)*(1-ss(1.1,1.18,t)),0);
  dpChief(c,t,{blink:bl});
  dpDesk(c,t);dpLamp(c,t);
  const k=ss(1.65,2.55,t);
  dpPaper(c,k,t);
  // правая рука толкает лист, левая лежит
  dpArm(c,-1,420,1210);dpArm(c,1,lp(650,700,eo(k)),lp(1205,1250,eo(k)));
  c.restore();
  dyFin(c,t,['','','',0]);
  dyHud(c,t,'КАБИНЕТ ШЕФА · ВЕЧЕР','2012','02 / 07 · СДЕЛКА',.31,'00:00:'+String(21+Math.floor(t)).padStart(2,'0'));
  const ws=t<1.55?DPW.slice(0,1):DPW.slice(1);dySub(c,ws.map(w=>({t:w.t,on:t>=w.a,acc:w.acc})),{y:1360,s:104});
  grain(c,0,.045);};
