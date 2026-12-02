"use strict";
/* Проба «Александр 1в1» (02.12; Андрей: «можешь Александра 1в1 перерисовать… тема ролика и приёмы должны быть 1в1, интересно,
   что получится»). Та же тема (Гавгамелы, 331 до н.э.) и те же приёмы, что у Династии, по их первым 30 секундам:
   закат на весь кадр, размытый передний план (копья, головы), боке и пыль, тяжёлая виньетка, их HUD, слова по одному,
   золотые счётчики, лица в лоб крупно (генералы бледнеют), вставка «рука на мече», конь на дыбах с лучами,
   воспоминание кругом, проезд вдоль строя, клин сверху. Текст и рисунок — свои; голоса нет.
   Ролик: N=915 NW=3 node render.mjs alx1 - out.mp4 · кадры: node render.mjs alx1 - <папка> shots 1,3,… */
CLIP.init=async()=>{};


// ---------- закат, равнина, солнце ----------
function axSky(c,t,o={}){const hy=o.hy??900,sx=o.sx??560,a=o.a??1;
  c.fillStyle=LG(c,0,0,0,hy,[[0,'#10163f'],[.32,'#2e2766'],[.55,'#7a3a72'],[.74,'#d4604f'],[.88,'#f59a4f'],[.97,'#ffc970'],[1,'#ffe0a0']]);c.fillRect(-300,-300,1680,hy+300);
  // солнце и свечение
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,hy-6,0,900,[[0,'rgba(255,240,200,.95)'],[.08,'rgba(255,220,150,.75)'],[.3,'rgba(255,150,90,.32)'],[1,'rgba(255,120,80,0)']]);c.fillRect(-300,hy-920,1680,1800);c.restore();
  c.fillStyle='#fff6dc';c.beginPath();c.arc(sx,hy-4,o.sr??70,Math.PI,TAU);c.fill();
  // полосы облаков
  c.fillStyle='rgba(255,170,150,.28)';for(let i=0;i<6;i++){const y=hy-120-i*70-H1(i)*30,x=(H1(i+3)*1300-200+t*(4+i))%1500-200;RR(c,x,y,300+H1(i*7)*400,6+H1(i)*6,4);c.fill();}
  // дальние холмы
  c.fillStyle='#b5617a';c.beginPath();c.moveTo(-300,hy);for(let x=-300;x<=1380;x+=60)c.lineTo(x,hy-12-Math.abs(Math.sin(x*.006+1))*28-H1(Math.floor(x/60))*10);c.lineTo(1380,hy);c.fill();
  // равнина
  c.fillStyle=LG(c,0,hy,0,1920,[[0,'#ffd08a'],[.12,'#eba068'],[.45,'#b56a4a'],[1,'#3a1d22']]);c.fillRect(-300,hy,1680,1400);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,sx,hy+20,0,520,[[0,'rgba(255,230,170,.55)'],[1,'rgba(255,200,140,0)']]);c.fillRect(-300,hy-100,1680,700);c.restore();
  // птицы
  if(o.birds!==0){c.strokeStyle='rgba(40,20,40,.75)';c.lineWidth=3;c.lineCap='round';for(let i=0;i<4;i++){const x=(200+i*230+t*26)%1200-60,y=hy-380-H1(i)*260,f=Math.sin(t*7+i*2)*7;c.beginPath();c.moveTo(x-14,y-f);c.quadraticCurveTo(x-5,y-5,x,y);c.quadraticCurveTo(x+5,y-5,x+14,y-f);c.stroke();}}}

// ---------- передний план с размытием ----------
let AXB=null;function axBlur(c,fn,b){if(!AXB){const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;AXB=cv.getContext('2d');}
  AXB.setTransform(1,0,0,1,0,0);AXB.clearRect(0,0,1080,1920);AXB.setTransform(c.getTransform());fn(AXB);AXB.setTransform(1,0,0,1,0,0);c.save();c.setTransform(1,0,0,1,0,0);c.filter=`blur(${b}px)`;c.drawImage(AXB.canvas,0,0);c.filter='none';c.restore();}
function axSpears(g,xs,top,w){for(const x of xs){g.fillStyle='#1b1016';g.fillRect(x-w/2,top,w,2400);g.fillStyle='#d9dbe8';g.beginPath();g.moveTo(x,top-110);g.lineTo(x+w*1.6,top);g.lineTo(x-w*1.6,top);g.closePath();g.fill();
  g.fillStyle='#8a8fa6';g.beginPath();g.moveTo(x,top-110);g.lineTo(x+w*1.6,top);g.lineTo(x,top);g.closePath();g.fill();}}

// ---------- солдат со спины (наши): шлем-купол, белая туника с красным низом ----------
function axSoldB(c,x,y,s,o={}){c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle='rgba(30,10,10,.25)';c.beginPath();c.ellipse(0,0,46,10,0,0,TAU);c.fill();
  c.fillStyle='#3a2228';c.fillRect(-22,-70,14,70);c.fillRect(8,-70,14,70);
  c.fillStyle='#efe6d8';c.beginPath();c.moveTo(-40,-80);c.quadraticCurveTo(-44,-170,-30,-205);c.lineTo(30,-205);c.quadraticCurveTo(44,-170,40,-80);c.closePath();c.fill();
  c.fillStyle='#c23a32';c.fillRect(-41,-92,82,14);for(let i=-36;i<36;i+=12)c.fillRect(i,-80,6,12);
  c.fillStyle='rgba(120,60,40,.18)';c.fillRect(6,-205,34,125);
  c.fillStyle=o.hc||'#e08a3a';c.beginPath();c.arc(0,-232,36,0,TAU);c.fill();c.fillStyle='rgba(255,230,180,.35)';c.beginPath();c.arc(-10,-244,14,0,TAU);c.fill();
  if(o.spear){c.fillStyle='#2a1a1a';c.fillRect(30,-520,6,450);c.fillStyle='#cfd2e0';c.beginPath();c.moveTo(33,-560);c.lineTo(40,-520);c.lineTo(26,-520);c.closePath();c.fill();}
  c.restore();}
// войско рядами в перспективе (крошечные фигуры с копьями)
function axArmy(c,t,o){const hy=o.hy,rows=o.rows||16,y0=o.y0||hy+18,y1=o.y1||hy+520,col=o.col||'#efe6d8',head=o.head||'#e08a3a';
  for(let r=0;r<rows;r++){const k=r/(rows-1),y=lp(y0,y1,k*k),s=lp(.08,.46,k*k),gap=lp(16,110,k*k),off=(r%2)*gap/2;
    for(let x=-60+off;x<1140;x+=gap){const xx=x+Math.sin(t*1.5+x*.07+r)*1.2*s;
      c.fillStyle=col;c.fillRect(xx-14*s,y-90*s,28*s,90*s);c.fillStyle=head;c.beginPath();c.arc(xx,y-104*s,16*s,0,TAU);c.fill();
      if(o.spear){c.fillStyle='rgba(40,25,30,.85)';c.fillRect(xx+12*s,y-300*s,3*s+.6,220*s);c.fillStyle='#e8e8f2';c.fillRect(xx+11*s,y-318*s,5*s+.8,20*s);}
      if(o.flags&&H2(x,r)>.985){const fy=y-330*s;c.fillStyle='#2a1a1a';c.fillRect(xx,fy,3*s+1,240*s);axFlag(c,xx+2,fy,90*s,t,'#c23a32','#ffcf60');}}}}
function axFlag(c,x,y,w,t,col,star){const h=w*.7;c.fillStyle=col;c.beginPath();c.moveTo(x,y);for(let i=0;i<=8;i++){const u=i/8;c.lineTo(x+u*w,y+Math.sin(t*4+u*5)*w*.06*u);}
  for(let i=8;i>=0;i--){const u=i/8;c.lineTo(x+u*w,y+h+Math.sin(t*4+u*5+.4)*w*.06*u);}c.closePath();c.fill();
  if(star){c.fillStyle=star;c.save();c.translate(x+w*.5,y+h*.5+Math.sin(t*4+2.5)*w*.03);for(let i=0;i<8;i++){c.rotate(Math.PI/4);c.fillRect(-1.5,-h*.32,3,h*.32);}c.restore();}}

// ---------- враги (персы) спереди ----------
function axPersian(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);
  c.fillStyle='rgba(40,10,20,.25)';c.beginPath();c.ellipse(0,0,50,10,0,0,TAU);c.fill();
  c.fillStyle='#e8803a';c.fillRect(-22,-80,16,80);c.fillRect(6,-80,16,80);
  c.fillStyle='#6b3fa3';c.beginPath();c.moveTo(-42,-85);c.lineTo(-36,-205);c.lineTo(36,-205);c.lineTo(42,-85);c.closePath();c.fill();
  c.fillStyle='#ffcf60';c.fillRect(-42,-100,84,8);
  c.fillStyle='#d99a6c';c.beginPath();c.arc(0,-232,30,0,TAU);c.fill();c.fillStyle='#2a1a1a';c.fillRect(-12,-236,6,6);c.fillRect(6,-236,6,6);
  c.fillStyle='#3a2420';c.beginPath();c.arc(0,-215,22,0,Math.PI);c.fill();
  c.fillStyle='#ffcf60';c.beginPath();c.arc(0,-246,33,Math.PI,TAU);c.fill();
  c.fillStyle='#e0a83a';c.beginPath();c.ellipse(-44,-140,36,46,0,0,TAU);c.fill();c.strokeStyle='#a87420';c.lineWidth=5;c.stroke();
  c.fillStyle='#2a1a1a';c.fillRect(38,-470,6,420);c.fillStyle='#d8dae6';c.beginPath();c.moveTo(41,-510);c.lineTo(49,-470);c.lineTo(33,-470);c.closePath();c.fill();
  c.restore();}

// ---------- счётчик золотом ----------
function axCount(c,txt,cap,y,a){if(a<=0)return;c.save();c.globalAlpha=a;font(c,{f:'O',w:700,s:150,ls:2});c.textAlign='center';c.textBaseline='alphabetic';
  c.shadowColor='rgba(255,140,40,.6)';c.shadowBlur=40;c.fillStyle='#ffb84a';c.fillText(txt,540,y);c.shadowBlur=0;c.fillStyle=LG(c,0,y-120,0,y,[[0,'#fff1b8'],[.5,'#ffcf5a'],[1,'#f08a1c']]);c.fillText(txt,540,y);
  if(cap){font(c,{f:'J',w:600,s:20,ls:3});const w=c.measureText(cap).width+28;c.fillStyle='rgba(20,10,10,.6)';c.fillRect(540-w/2,y+18,w,34);c.fillStyle='#ffcf8a';c.fillText(cap,540,y+42);}c.restore();}
function axLabel(c,txt,x,y){c.save();font(c,{f:'J',w:600,s:19,ls:3});c.textAlign='center';const w=c.measureText(txt).width+26;c.fillStyle='rgba(25,12,14,.72)';c.fillRect(x-w/2,y-24,w,34);c.strokeStyle='rgba(255,170,90,.6)';c.lineWidth=1.5;c.strokeRect(x-w/2,y-24,w,34);c.fillStyle='#ffd09a';c.fillText(txt,x,y);c.restore();}

// ---------- колесница с серпами ----------
function axChariot(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);const wr=t*9;
  c.fillStyle='rgba(40,10,20,.3)';c.beginPath();c.ellipse(-40,6,260,18,0,0,TAU);c.fill();
  // кони (2, тёмные) впереди слева
  for(const [dx,cc] of [[-300,'#2a1a22'],[-250,'#3a2430']]){c.save();c.translate(dx,-60);axHorseRun(c,t*2.2+dx*.01,cc,.55);c.restore();}
  c.strokeStyle='#5a3a2a';c.lineWidth=8;c.beginPath();c.moveTo(-60,-110);c.lineTo(-230,-150);c.stroke();
  // кузов
  c.fillStyle='#8a3a2a';c.beginPath();c.moveTo(-70,-180);c.lineTo(60,-180);c.lineTo(70,-90);c.lineTo(-80,-90);c.closePath();c.fill();c.fillStyle='#ffcf60';c.fillRect(-80,-104,150,8);
  // возничий
  c.fillStyle='#6b3fa3';c.fillRect(-20,-300,46,130);c.fillStyle='#d99a6c';c.beginPath();c.arc(4,-322,26,0,TAU);c.fill();c.fillStyle='#ffcf60';c.beginPath();c.arc(4,-334,28,Math.PI,TAU);c.fill();
  c.fillStyle='#3a2420';c.beginPath();c.arc(4,-306,18,0,Math.PI);c.fill();
  c.strokeStyle='#d99a6c';c.lineWidth=14;c.lineCap='round';c.beginPath();c.moveTo(-10,-270);c.lineTo(-90,-250);c.stroke();
  // колесо со спицами и серп
  c.save();c.translate(0,-70);c.fillStyle='#4a2a1a';c.beginPath();c.arc(0,0,72,0,TAU);c.fill();c.fillStyle='#c98a3a';c.beginPath();c.arc(0,0,60,0,TAU);c.fill();c.fillStyle='#4a2a1a';c.beginPath();c.arc(0,0,50,0,TAU);c.fill();
  c.strokeStyle='#c98a3a';c.lineWidth=7;for(let i=0;i<8;i++){const a=wr+i*Math.PI/4;c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(a)*52,Math.sin(a)*52);c.stroke();}
  c.fillStyle='#ffcf60';c.beginPath();c.arc(0,0,12,0,TAU);c.fill();
  c.fillStyle='#e8eaf4';c.beginPath();c.moveTo(10,-4);c.lineTo(150,-26);c.quadraticCurveTo(120,0,150,22);c.lineTo(10,6);c.closePath();c.fill();c.restore();
  c.restore();}
// бегущий конь (сбоку, смотрит влево): тело, шея, голова — толстыми линиями, чтобы форма была цельной
function axHorseRun(c,ph,col,s){c.save();c.scale(s,s);c.strokeStyle=col;c.fillStyle=col;c.lineCap='round';c.lineJoin='round';const b=Math.sin(ph*6)*6;c.translate(0,b*.5);
  c.lineWidth=104;c.beginPath();c.moveTo(-70,-175);c.lineTo(80,-170);c.stroke();
  c.lineWidth=62;c.beginPath();c.moveTo(-80,-200);c.lineTo(-140,-285);c.stroke();
  c.lineWidth=46;c.beginPath();c.moveTo(-142,-292);c.lineTo(-218,-262);c.stroke();c.lineWidth=30;c.beginPath();c.moveTo(-200,-270);c.lineTo(-232,-252);c.stroke();
  c.beginPath();c.moveTo(-130,-316);c.lineTo(-122,-344);c.lineTo(-112,-310);c.closePath();c.fill();
  c.lineWidth=17;for(const [lx,p2] of [[-70,0],[-50,Math.PI],[70,Math.PI*.5],[92,Math.PI*1.5]]){const a=Math.sin(ph*6+p2)*.38,kx=lx+Math.sin(a)*46,ky=-80,fx=kx+Math.sin(a+.35)*34;
    c.beginPath();c.moveTo(lx,-140);c.lineTo(kx,ky);c.lineTo(fx,-2);c.stroke();}
  c.lineWidth=20;c.beginPath();c.moveTo(118,-188);c.quadraticCurveTo(170,-170+b*2,180,-100);c.stroke();
  c.fillStyle='#2a1a22';c.globalAlpha=.6;for(let i=0;i<5;i++){c.beginPath();c.moveTo(-90+i*-12,-226-i*12);c.lineTo(-74+i*-12,-246-i*12);c.lineTo(-66+i*-12,-222-i*12);c.closePath();c.fill();}c.restore();}

// ---------- слон с башней ----------
function axElephant(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(o.flip?-s:s,s);const st=t*3.2,body='#6f7fb8',dk='#56649a';
  c.fillStyle='rgba(30,10,20,.35)';c.beginPath();c.ellipse(0,6,230,22,0,0,TAU);c.fill();
  // ноги
  for(const [lx,ph,cc] of [[-130,0,dk],[70,Math.PI,dk],[-90,Math.PI,body],[110,0,body]]){const lift=Math.max(0,Math.sin(st+ph))*26;c.fillStyle=cc;RR(c,lx-30,-170,60,170-lift,22);c.fill();c.fillStyle='#e8e2d4';RR(c,lx-30,-18-lift,60,14,6);c.fill();}
  // тело
  c.fillStyle=body;c.beginPath();c.ellipse(0,-250,200,120,0,0,TAU);c.fill();
  // голова, хобот, уши, бивень
  c.beginPath();c.ellipse(-200,-280,92,96,0,0,TAU);c.fill();
  c.strokeStyle=body;c.lineWidth=46;c.lineCap='round';const sw=Math.sin(t*2)*.25;c.beginPath();c.moveTo(-260,-260);c.quadraticCurveTo(-320,-160,-300+Math.sin(sw)*40,-60);c.stroke();
  c.fillStyle=dk;c.beginPath();c.ellipse(-150,-280,60,82,.2,0,TAU);c.fill();
  c.fillStyle='#f6f0e2';c.beginPath();c.moveTo(-250,-230);c.quadraticCurveTo(-310,-200,-330,-235);c.quadraticCurveTo(-300,-215,-260,-250);c.closePath();c.fill();
  c.fillStyle='#1a1420';c.beginPath();c.arc(-235,-300,8,0,TAU);c.fill();
  // попона и башня
  c.fillStyle='#c23a32';c.beginPath();c.moveTo(-120,-360);c.lineTo(130,-360);c.lineTo(150,-210);c.lineTo(-140,-210);c.closePath();c.fill();
  c.fillStyle='#ffcf60';c.beginPath();c.moveTo(-140,-210);for(let i=0;i<=14;i++)c.lineTo(-140+i*20.7,-210+(i%2?18:0));c.lineTo(150,-210);c.closePath();c.fill();
  c.fillStyle='#8a3a2a';c.fillRect(-80,-470,160,110);c.fillStyle='#ffcf60';c.fillRect(-80,-470,160,10);for(let i=-80;i<80;i+=32)c.fillRect(i,-490,18,20);
  for(const ax of [-40,30]){c.fillStyle='#6b3fa3';c.fillRect(ax-12,-530,24,60);c.fillStyle='#d99a6c';c.beginPath();c.arc(ax,-545,14,0,TAU);c.fill();c.strokeStyle='#5a3a2a';c.lineWidth=4;c.beginPath();c.arc(ax+14,-520,22,-1.2,1.2);c.stroke();}
  c.restore();}

// ---------- лицо Династии (в лоб): шлем, крупные черты, нос полосой, глаз с веком и стрелкой ----------
function axFace(c,x,y,s,o={}){const sk=o.sk||'#e9a46c',sd=o.sd||'#cf8650',dk=o.dk||'#a8643a',pale=o.pale||0,lk=o.look??-.5;
  const SK=mixc(sk,'#8fa0c4',pale*.8),SD=mixc(sd,'#7484ad',pale*.8),DK=mixc(dk,'#56658e',pale*.8);
  c.save();c.translate(x,y);c.scale(s,s);
  // плечи / одежда
  c.fillStyle=o.cl||'#b8352d';c.beginPath();c.moveTo(-210,420);c.quadraticCurveTo(-200,250,-90,215);c.lineTo(90,215);c.quadraticCurveTo(200,250,210,420);c.lineTo(210,700);c.lineTo(-210,700);c.closePath();c.fill();
  if(o.scale){c.fillStyle='rgba(255,240,220,.35)';for(let r=0;r<5;r++)for(let i=-6;i<=6;i++){const xx=i*34+(r%2)*17,yy=290+r*36;c.beginPath();c.arc(xx,yy,14,0,Math.PI);c.fill();}}
  if(o.cape){c.fillStyle=o.cape;c.beginPath();c.moveTo(-210,420);c.quadraticCurveTo(-190,250,-70,222);c.lineTo(-20,700);c.lineTo(-210,700);c.closePath();c.fill();}
  c.fillStyle='#ffcf60';c.beginPath();c.arc(70,226,12,0,TAU);c.fill();
  // шея
  c.fillStyle=SD;c.fillRect(-58,110,116,120);c.fillStyle=DK;c.globalAlpha=.55;c.fillRect(-58,110,116,40);c.globalAlpha=1;
  // лицо: скруглённый прямоугольник, шире, чем у нас было
  const fw=o.fw||1;c.fillStyle=LG(c,0,-120,0,170,[[0,mixc(SK,'#ffffff',.06)],[1,SD]]);c.beginPath();c.moveTo(-108*fw,-60);c.quadraticCurveTo(-112*fw,90,-70*fw,138);c.quadraticCurveTo(0,176,70*fw,138);c.quadraticCurveTo(112*fw,90,108*fw,-60);c.closePath();c.fill();
  // уши
  for(const sg of [-1,1]){c.fillStyle=SD;c.beginPath();c.ellipse(sg*108*fw,0,16,30,0,0,TAU);c.fill();}
  // румянец
  for(const sg of [-1,1]){c.fillStyle=RG(c,sg*62*fw,42,0,34,[[0,'rgba(240,120,110,.5)'],[1,'rgba(240,120,110,0)']]);c.fillRect(sg*62*fw-36,6,72,72);}
  // борода
  if(o.beard){c.fillStyle=o.beard;c.beginPath();c.moveTo(-104*fw,10);c.quadraticCurveTo(-110*fw,120,-60*fw,160);c.quadraticCurveTo(0,200,60*fw,160);c.quadraticCurveTo(110*fw,120,104*fw,10);c.quadraticCurveTo(70,70,30,64);c.quadraticCurveTo(0,58,-30,64);c.quadraticCurveTo(-70,70,-104*fw,10);c.closePath();c.fill();
    c.fillStyle=mixc(SK,'#6a2a22',.35);c.beginPath();c.ellipse(0,98,26,12,0,0,TAU);c.fill();}
  // нос: полоса тени от бровей вниз, низ шаром, тень под ним
  c.fillStyle=SD;c.beginPath();c.moveTo(-6,-46);c.lineTo(-16,62);c.quadraticCurveTo(0,74,16,64);c.lineTo(6,-46);c.closePath();c.fill();
  c.fillStyle=DK;c.globalAlpha=.6;c.beginPath();c.moveTo(4,-46);c.lineTo(14,60);c.quadraticCurveTo(10,68,0,70);c.lineTo(8,-40);c.closePath();c.fill();c.globalAlpha=1;
  c.fillStyle=DK;c.beginPath();c.ellipse(0,74,18,6,0,0,TAU);c.fill();
  // рот
  if(!o.beard){c.fillStyle=DK;RR(c,-24,100,48,6,3);c.fill();c.fillStyle=mixc(SK,'#e07a70',.35);c.beginPath();c.ellipse(0,112,16,6,0,0,TAU);c.fill();}
  // глаза: белок, большая радужка, тяжёлое веко с чёрной линией и стрелкой
  for(const sg of [-1,1]){const ex=sg*48*fw,ey=-6;c.save();c.beginPath();c.moveTo(ex-30,ey);c.quadraticCurveTo(ex,ey-22,ex+30,ey-2);c.quadraticCurveTo(ex,ey+18,ex-30,ey);c.closePath();c.fillStyle='#fbf6ee';c.fill();c.clip();
    const ix=ex+lk*12,iy=ey+2;c.fillStyle=o.eye||'#3a2418';c.beginPath();c.arc(ix,iy,14,0,TAU);c.fill();c.fillStyle='#0d0805';c.beginPath();c.arc(ix,iy,7,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(ix-4,iy-5,3.5,0,TAU);c.fill();
    const bl=o.blink||0;c.fillStyle=SK;c.fillRect(ex-34,ey-26,68,lp(9,40,bl));c.restore();
    c.strokeStyle='#160d0a';c.lineWidth=6;c.lineCap='round';const ly=lp(-17,-2,o.blink||0);c.beginPath();c.moveTo(ex-31,ey+1);c.quadraticCurveTo(ex,ey+ly-4,ex+31,ey-1);c.stroke();
    c.lineWidth=4;c.beginPath();c.moveTo(ex+sg*28,ey-2);c.lineTo(ex+sg*40,ey-10);c.stroke();
    // бровь
    const br=o.brow||0;c.fillStyle=o.bc||'#2a1a12';c.save();c.translate(ex,ey-38);c.rotate(sg*br*.25);c.beginPath();c.moveTo(-34,8);c.quadraticCurveTo(0,-12,36,2);c.lineTo(36,10);c.quadraticCurveTo(0,-2,-34,16);c.closePath();c.fill();c.restore();}
  // шлем: купол с точками по ободу и завитком
  if(o.helm!==0){const hc=o.hc||'#e8913c';c.fillStyle=hc;c.beginPath();c.moveTo(-124*fw,-36);c.quadraticCurveTo(-130*fw,-200,0,-206);c.quadraticCurveTo(130*fw,-200,124*fw,-36);c.quadraticCurveTo(0,-62,-124*fw,-36);c.closePath();c.fill();
    c.fillStyle=mixc(hc,'#000000',.15);c.beginPath();c.moveTo(-124*fw,-36);c.quadraticCurveTo(0,-62,124*fw,-36);c.lineTo(122*fw,-70);c.quadraticCurveTo(0,-96,-122*fw,-70);c.closePath();c.fill();
    c.fillStyle='#ffe2a8';for(let i=-5;i<=5;i++){c.beginPath();c.arc(i*22*fw,-60-Math.abs(i)*.8+ (i*i)*.25,3.6,0,TAU);c.fill();}
    c.fillStyle='rgba(255,240,200,.35)';c.beginPath();c.ellipse(-46,-150,28,40,-.4,0,TAU);c.fill();
    c.fillStyle=hc;c.beginPath();c.moveTo(-14,-200);c.quadraticCurveTo(-10,-260,30,-270);c.quadraticCurveTo(50,-272,56,-256);c.quadraticCurveTo(30,-262,22,-236);c.lineTo(18,-200);c.closePath();c.fill();}
  if(o.hair){c.fillStyle=o.hair;c.beginPath();c.moveTo(-118,-20);c.quadraticCurveTo(-130,-190,0,-196);c.quadraticCurveTo(130,-190,118,-20);c.quadraticCurveTo(90,-90,0,-92);c.quadraticCurveTo(-90,-90,-118,-20);c.closePath();c.fill();
    c.strokeStyle=mixc(o.hair,'#ffffff',.25);c.lineWidth=5;for(const [hx,hy] of [[-60,-140],[-10,-160],[40,-150],[80,-110],[-90,-90]]){c.beginPath();c.arc(hx,hy,18,0,4);c.stroke();}}
  c.restore();}

// ---------- герой: со спины и на коне ----------
function axHeroBack(c,x,y,s,t){c.save();c.translate(x,y);c.scale(s,s);const w=Math.sin(t*2)*6;
  c.fillStyle='rgba(30,10,10,.3)';c.beginPath();c.ellipse(0,10,120,18,0,0,TAU);c.fill();
  c.fillStyle='#3a2228';c.fillRect(-32,-120,22,120);c.fillStyle='#2a1a1a';c.fillRect(10,-120,22,120);
  c.fillStyle=LG(c,-80,0,80,0,[[0,'#8e1e22'],[.5,'#c8302c'],[1,'#7a161a']]);c.beginPath();c.moveTo(-58,-400);c.quadraticCurveTo(-110,-200,-100+w,-60);c.lineTo(100+w,-60);c.quadraticCurveTo(110,-200,58,-400);c.closePath();c.fill();
  c.strokeStyle='rgba(60,0,0,.35)';c.lineWidth=5;for(const xx of [-40,0,40]){c.beginPath();c.moveTo(xx*.6,-380);c.quadraticCurveTo(xx,-220,xx*1.2+w,-70);c.stroke();}
  c.fillStyle='#e8b04a';c.beginPath();c.arc(0,-450,52,0,TAU);c.fill();c.fillStyle='rgba(255,240,190,.4)';c.beginPath();c.arc(-16,-466,18,0,TAU);c.fill();
  c.fillStyle='#d42a2a';c.beginPath();c.moveTo(-8,-500);c.quadraticCurveTo(-6,-610,6,-620);c.quadraticCurveTo(18,-610,10,-500);c.closePath();c.fill();
  for(const sg of [-1,1]){c.fillStyle='#fbf7ee';c.beginPath();c.moveTo(sg*36,-470);c.quadraticCurveTo(sg*90,-560,sg*70,-600);c.quadraticCurveTo(sg*56,-540,sg*24,-490);c.closePath();c.fill();}
  c.restore();}
// конь на дыбах (смотрит вправо) с всадником; light — цвет кромки
function axHorseRear(c,x,y,s,t,o={}){c.save();c.translate(x,y);c.scale(s,s);const rim=o.rim||'#ffb070',b=Math.sin(t*3)*.05;
  const sil=(col,dx,dy)=>{c.save();c.translate(dx,dy);c.fillStyle=col;c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';
    c.beginPath();c.arc(-60,-175,86,0,TAU);c.fill();
    c.lineWidth=150;c.beginPath();c.moveTo(-50,-190);c.lineTo(80,-335+b*40);c.stroke();
    c.lineWidth=84;c.beginPath();c.moveTo(90,-350+b*40);c.lineTo(150,-478+b*40);c.stroke();
    c.lineWidth=58;c.beginPath();c.moveTo(150,-486+b*40);c.lineTo(222,-446+b*40);c.stroke();c.lineWidth=40;c.beginPath();c.moveTo(210,-452+b*40);c.lineTo(246,-430+b*40);c.stroke();
    c.beginPath();c.moveTo(128,-508+b*40);c.lineTo(132,-552+b*40);c.lineTo(152,-512+b*40);c.closePath();c.fill();
    c.lineWidth=34;c.beginPath();c.moveTo(-100,-130);c.lineTo(-128,-56);c.lineTo(-146,0);c.stroke();c.beginPath();c.moveTo(-30,-120);c.lineTo(-44,-52);c.lineTo(-30,0);c.stroke();
    const lf=Math.sin(t*4)*.15;c.lineWidth=28;c.beginPath();c.moveTo(110,-330+b*40);c.lineTo(188,-312+lf*40);c.lineTo(196,-236);c.stroke();c.beginPath();c.moveTo(80,-300+b*40);c.lineTo(164,-262-lf*40);c.lineTo(168,-188);c.stroke();
    c.lineWidth=30;c.beginPath();c.moveTo(-140,-210);c.quadraticCurveTo(-210,-160,-196,-30);c.stroke();
    for(let i=0;i<5;i++){c.beginPath();c.moveTo(70+i*16,-380-i*24+b*40);c.lineTo(40+i*16,-372-i*24+b*40);c.lineTo(66+i*16,-404-i*24+b*40);c.closePath();c.fill();}c.restore();};
  sil(rim,-7,-7);sil('#161019',0,0);
  c.fillStyle='rgba(255,255,255,.07)';c.beginPath();c.ellipse(20,-280,70,22,-.85,0,TAU);c.fill();
  c.save();c.translate(0,b*40);c.strokeStyle='#d42a2a';c.lineWidth=7;c.beginPath();c.moveTo(160,-470);c.lineTo(236,-438);c.moveTo(200,-458);c.lineTo(120,-380);c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(176,-482,7,0,TAU);c.fill();c.restore();
  if(o.rider!==0){c.save();c.translate(10,-330);
    c.fillStyle='#b8282a';c.beginPath();c.moveTo(-10,-90);c.quadraticCurveTo(-140,-20,-200+Math.sin(t*5)*12,140);c.lineTo(-60,120);c.quadraticCurveTo(-30,0,20,-60);c.closePath();c.fill();
    c.fillStyle='#efe6d8';c.beginPath();c.moveTo(-30,-110);c.lineTo(40,-110);c.lineTo(50,20);c.lineTo(-40,20);c.closePath();c.fill();c.fillStyle='#ffcf60';c.fillRect(-40,-10,90,10);
    c.fillStyle='#e9a46c';c.strokeStyle='#e9a46c';c.lineWidth=18;c.lineCap='round';c.beginPath();c.moveTo(30,-80);c.lineTo(110,-90);c.stroke();
    c.beginPath();c.arc(8,-150,40,0,TAU);c.fill();c.fillStyle='#e8b04a';c.beginPath();c.arc(8,-160,44,Math.PI*.95,TAU+.05);c.fill();
    c.fillStyle='#d42a2a';c.beginPath();c.moveTo(0,-200);c.quadraticCurveTo(10,-280,40,-276);c.quadraticCurveTo(22,-250,14,-200);c.closePath();c.fill();
    c.fillStyle='#fbf7ee';c.beginPath();c.moveTo(-26,-176);c.quadraticCurveTo(-90,-260,-70,-290);c.quadraticCurveTo(-50,-240,-14,-196);c.closePath();c.fill();
    c.fillStyle='#1a1010';c.beginPath();c.arc(24,-150,5,0,TAU);c.fill();
    c.fillStyle='#efe6d8';c.lineWidth=0;c.strokeStyle='#3a2228';c.lineWidth=22;c.beginPath();c.moveTo(0,20);c.lineTo(40,110);c.stroke();c.restore();}
  c.restore();}
function axRays(c,x,y,col,a,t){c.save();c.globalCompositeOperation='screen';for(let i=0;i<14;i++){const an=i/14*TAU+t*.08;c.fillStyle=LG(c,x,y,x+Math.cos(an)*1300,y+Math.sin(an)*1300,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(an-.07)*1500,y+Math.sin(an-.07)*1500);c.lineTo(x+Math.cos(an+.07)*1500,y+Math.sin(an+.07)*1500);c.closePath();c.fill();}c.restore();}

// ---------- рука на мече (вставка) ----------
function axHand(c,t){c.fillStyle=LG(c,0,0,1080,1920,[[0,'#101634'],[1,'#20142a']]);c.fillRect(0,0,1080,1920);
  c.save();c.translate(560,960);c.rotate(-.55);
  c.fillStyle='#1a1216';RR(c,-60,-40,700,100,30);c.fill();c.fillStyle='#ffcf60';c.fillRect(120,-40,20,100);c.fillRect(420,-40,20,100);
  c.fillStyle='#ffcf60';RR(c,-110,-70,40,160,14);c.fill();c.fillStyle='#5a3a2a';RR(c,-330,-30,230,80,30);c.fill();
  c.fillStyle='#ffcf60';c.beginPath();c.arc(-350,10,40,0,TAU);c.fill();c.fillStyle='#d42a2a';c.beginPath();c.arc(-350,10,18,0,TAU);c.fill();
  const g=ss(0,.3,t)*.06;c.save();c.scale(1+g,1+g);c.fillStyle='#e9a46c';RR(c,-310,-100,190,200,50);c.fill();c.fillStyle='#cf8650';for(let i=0;i<3;i++){c.fillRect(-270+i*44,-60,6,130);}
  c.fillStyle='#cf8650';RR(c,-200,-140,80,90,30);c.fill();
  c.fillStyle='#e9a46c';c.beginPath();c.moveTo(-300,-100);c.lineTo(-660,-420);c.lineTo(-540,-520);c.lineTo(-180,-120);c.closePath();c.fill();c.fillStyle='#b8352d';c.beginPath();c.moveTo(-600,-470);c.lineTo(-800,-640);c.lineTo(-700,-760);c.lineTo(-520,-560);c.closePath();c.fill();c.restore();
  c.restore();}

// ---------- арена воспоминания ----------
function axArena(c,t){c.fillStyle=LG(c,0,0,0,1920,[[0,'#3a2418'],[.25,'#f7d9a8'],[.55,'#fbe6c2'],[.6,'#e8b98a'],[1,'#7a4a2e']]);c.fillRect(0,0,1080,1920);
  c.fillStyle='#fff3dc';for(let i=0;i<6;i++){const x=80+i*190;c.fillRect(x,560,60,520);c.fillStyle='#f0d6aa';c.fillRect(x+40,560,20,520);c.fillStyle='#fff3dc';}
  c.fillStyle='#e9c08a';c.fillRect(0,520,1080,50);c.fillStyle='#d8a874';c.fillRect(0,1080,1080,30);
  c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,700,800,0,700,[[0,'rgba(255,240,210,.7)'],[1,'rgba(255,220,180,0)']]);c.fillRect(0,0,1080,1920);c.restore();
  c.fillStyle='#4a2e1e';c.fillRect(0,0,140,1920);c.fillStyle='rgba(30,15,10,.4)';c.fillRect(140,0,24,1920);}

// ---------- клин сверху ----------
function axWedge(c,t,k){c.fillStyle=LG(c,0,0,0,1920,[[0,'#0b1028'],[1,'#151a3a']]);c.fillRect(0,0,1080,1920);
  c.fillStyle='#8a1e24';for(let i=0;i<12;i++)c.fillRect(i*96,560+Math.sin(i)*6,80,14);axLabel(c,'ВРАГ',220,540);
  c.fillStyle='#d9c08a';c.save();c.translate(80,1340);c.rotate(-.08);c.fillRect(0,0,280,90);c.fillStyle='#a8905a';c.fillRect(0,90,280,26);c.restore();
  c.fillStyle='#d9c08a';c.save();c.translate(760,1320);c.rotate(.08);c.fillRect(0,0,300,90);c.fillStyle='#a8905a';c.fillRect(0,90,300,26);c.restore();
  const cube=(x,y,col,top)=>{c.fillStyle=top;c.beginPath();c.moveTo(x,y-14);c.lineTo(x+26,y-24);c.lineTo(x+50,y-14);c.lineTo(x+24,y-4);c.closePath();c.fill();c.fillStyle=col;c.fillRect(x,y-14,24,30);c.fillStyle=mixc(col,'#000000',.25);c.beginPath();c.moveTo(x+24,y-4);c.lineTo(x+50,y-14);c.lineTo(x+50,y+16);c.lineTo(x+24,y+26);c.closePath();c.fill();};
  let n=0;for(let r=1;r<6;r++){for(let i=0;i<=r;i++){n++;const a=ss(n*.05,n*.05+.2,k);if(a<=0)continue;const x=540-r*44+i*88-24,y=1040+r*62+(1-a)*-40;c.globalAlpha=a;cube(x,y,'#f3ead8','#fffaf0');}}c.globalAlpha=1;
  const a=ss(.1,.3,k);c.save();c.globalAlpha=a;c.shadowColor='rgba(255,190,80,.9)';c.shadowBlur=40;cube(516,990,'#ffcf60','#fff0b0');c.restore();
  c.save();c.globalAlpha=a;c.strokeStyle='#ffcf60';c.lineWidth=4;c.setLineDash([12,10]);c.lineDashOffset=-t*40;c.beginPath();c.moveTo(540,960);c.lineTo(540,820);c.stroke();c.setLineDash([]);c.fillStyle='#ffcf60';c.beginPath();c.moveTo(540,790);c.lineTo(560,826);c.lineTo(520,826);c.closePath();c.fill();
  axLabel(c,'ТЫ',620,990);c.restore();}

// ================= монтаж =================
// текст: | — новая строка субтитров, * — ключевое слово
const AXS=[
  {t0:0,   t1:1.6, s:'Представь,|ты ведёшь', d:'hero'},
  {t0:1.6, t1:2.7, s:'за собой *войско.', d:'heroWide'},
  {t0:2.7, t1:4.5, s:'*Сорок тысяч|человек.', d:'army'},
  {t0:4.5, t1:5.1, s:'А перед тобой —', d:'empty'},
  {t0:5.1, t1:7.0, s:'армия,|которой не видно *конца.', d:'enemy'},
  {t0:7.0, t1:8.2, s:'*Сотни тысяч|воинов.', d:'horde'},
  {t0:8.2, t1:10.2,s:'Колесницы|с *лезвиями|на колёсах.', d:'chariot'},
  {t0:10.2,t1:12.3,s:'*Слоны.|Земля дрожит|от их шагов.', d:'elephant'},
  {t0:12.3,t1:13.7,s:'Твои генералы|*бледнеют', d:'gens'},
  {t0:13.7,t1:14.3,s:'и шепчут:', d:'hand'},
  {t0:14.3,t1:15.7,s:'«Отступим.|Это *безумие».', d:'gens2'},
  {t0:15.7,t1:19.0,s:'А ты молча|садишься на коня —|*Буцефала.', d:'rear'},
  {t0:19.0,t1:22.0,s:'В *двенадцать лет|его не укротил никто,|кроме тебя.', d:'flash'},
  {t0:22.0,t1:25.0,s:'Ты проезжаешь|вдоль строя —|и сорок тысяч *замолкают.', d:'ride'},
  {t0:25.0,t1:28.0,s:'Они смотрят|не на врага.|Они смотрят *на тебя.', d:'eyes'},
  {t0:28.0,t1:30.5,s:'Потому что ты всегда|идёшь *первым.', d:'wedge'},
];
// слова со временем
for(const S of AXS){const lines=S.s.split('|').map(l=>l.split(' ').filter(Boolean).map(w=>({t:w.replace('*',''),acc:w.startsWith('*')})));const all=lines.flat(),a=S.t0+.08,b=S.t1-.18;
  all.forEach((w,i)=>{w.at=lp(a,b,i/Math.max(1,all.length))});S.lines=lines;}
function axSubs(c,t,S){let L=S.lines[0];for(const l of S.lines)if(t>=l[0].at-.02)L=l;dySub(c,L.map(w=>({t:w.t,on:t>=w.at,acc:w.acc})),{y:1240,s:98,max:960});}

const HUD={war:['1 ОКТЯБРЯ · ГАВГАМЕЛЫ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ'],flash:['ПЕЛЛА · МАКЕДОНИЯ','344 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ'],tac:['ТАКТИКА · КЛИН ГЕТАЙРОВ','331 ДО Н.Э.','01 / 09 · ГАВГАМЕЛЫ']};
const GEN=[{x:270,y:900,s:1.15,o:{cl:'#5a2a4a',beard:'#7c86a0',hc:'#e8913c',look:-.35,brow:.6}},{x:560,y:760,s:.95,o:{cl:'#2f4fa8',beard:'#3a241c',hc:'#e08a38',look:-.6}},{x:840,y:960,s:1.2,o:{cl:'#2f4fa8',beard:'#2a1a14',hc:'#ec9a44',look:-.2,brow:.3}}];

const AXD={
  hero(c,t,lt){const z=lp(1.18,1.1,lt/1.6);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);axSky(c,t,{hy:930});axHeroBack(c,540,1640,1.4,t);
    axBlur(c,g=>axSpears(g,[60,1000],120,22),6);},
  heroWide(c,t,lt){const z=lp(1,.92,ss(0,1.1,lt));c.translate(540,960);c.scale(z,z);c.translate(-540,-960);axSky(c,t,{hy:900});
    axArmy(c,t,{hy:900,rows:8,y0:930,y1:1080,spear:1});axHeroBack(c,640,1330,.62,t);
    for(const [x,y,s] of [[110,1500,1.0],[300,1620,1.25],[860,1580,1.1],[1020,1700,1.4]])axSoldB(c,x,y,s,{spear:1});
    axBlur(c,g=>{axSpears(g,[40,180,940,1060],-40,18);for(const [x,y,s] of [[200,2050,2.2],[760,2100,2.4]])axSoldB(g,x,y,s);},7);},
  army(c,t,lt){const z=lp(1,1.06,lt/1.8);c.translate(540,800);c.scale(z,z);c.translate(-540,-800);axSky(c,t,{hy:760});axArmy(c,t,{hy:760,rows:22,y0:780,y1:1700,spear:1,flags:1});
    axBlur(c,g=>axSpears(g,[30,1050],-100,20),8);const k=ss(.1,1.5,lt),n=Math.round(40000*k*k*(3-2*k));axCount(c,n.toLocaleString('ru-RU').replace(/ /g,' '),'МАКЕДОНСКОЕ ВОЙСКО',440,ss(0,.15,lt));},
  empty(c,t,lt){c.translate(-lt*120,0);axSky(c,t,{hy:900,sx:700});},
  enemy(c,t,lt){const z=lp(1.04,1.1,lt/1.9);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);axSky(c,t,{hy:820,sx:620});
    axArmy(c,t,{hy:820,rows:10,y0:840,y1:1010,col:'#6b3fa3',head:'#ffcf60',spear:1,flags:1});
    for(const [x,y,s,f] of [[700,700,.9,1],[420,760,.7,1]]){c.fillStyle='#2a1a1a';c.fillRect(x,y,6,320);axFlag(c,x+3,y,120*s,t,'#6b3fa3','#ffcf60');}
    for(let i=0;i<9;i++){const x=40+i*125+(i%2)*30,y=1180+(i%2)*90;axPersian(c,x,y,.85+(i%2)*.12,t);}
    axLabel(c,'«БЕССМЕРТНЫЕ» · ГВАРДИЯ ЦАРЯ',600,520);axBlur(c,g=>axSpears(g,[150,620,1000],-120,22),7);},
  horde(c,t,lt){const z=lp(1.08,1.0,lt/1.2);c.translate(540,900);c.scale(z,z);c.translate(-540,-900);axSky(c,t,{hy:720,sx:520});
    axArmy(c,t,{hy:720,rows:30,y0:735,y1:1750,col:'#6b3fa3',head:'#ffcf60',spear:1,flags:1});
    const k=ss(0,1,lt),n=Math.round(lp(180000,250000,k));axCount(c,'≈ '+n.toLocaleString('ru-RU').replace(/ /g,' '),'ПО АНТИЧНЫМ ИСТОЧНИКАМ',430,ss(0,.12,lt));},
  chariot(c,t,lt){axSky(c,t,{hy:880,sx:640});c.save();c.globalAlpha=.6;axChariot(c,1000-lt*40,950,.35,t);c.restore();
    const x=lp(1250,520,eo(lt/1.4)),s=lp(.9,1.3,lt/2);axChariot(c,x,1180,s,t);if(lt>.6)axLabel(c,'СЕРПЫ НА ОСЯХ',x,820);
    axBlur(c,g=>{for(let i=0;i<5;i++){g.fillStyle='#1a0e14';g.beginPath();g.ellipse(80+i*240,1820,170,120,0,0,TAU);g.fill();}},10);},
  elephant(c,t,lt){const sh=Math.sin(t*40)*ss(.3,.5,lt)*(1-ss(1.2,2,lt))*6;c.translate(sh,sh*.6);axSky(c,t,{hy:880,sx:520});
    axElephant(c,900,950,.35,t+1,{flip:0});axElephant(c,180,960,.3,t+2);axElephant(c,lp(760,560,lt/2.1),1300,1.1,t);
    for(let i=0;i<14;i++){const ph=(t*1.6+H1(i))%1,x=200+H1(i*3)*700,y=1340+H1(i*5)*240-Math.sin(ph*Math.PI)*40*ss(.3,.6,lt);c.fillStyle='#4a2a24';c.beginPath();c.arc(x,y,4+H1(i)*8,0,TAU);c.fill();}
    axBlur(c,g=>{for(let i=0;i<5;i++){g.fillStyle='#1a0e14';g.beginPath();g.ellipse(60+i*250,1840,170,120,0,0,TAU);g.fill();}},10);},
  gens(c,t,lt,p){c.fillStyle=LG(c,0,0,0,1920,[[0,'#151a40'],[.45,'#6a3a6a'],[.7,'#c8604c'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
    axBlur(c,g=>{for(let i=0;i<8;i++){g.fillStyle='#24141c';g.fillRect(i*150+20,0,24,1920);}g.fillStyle='#8a2a30';g.fillRect(700,0,150,1200);},9);
    const pale=p??ss(.5,1.3,lt),z=lp(1,1.05,lt/1.4);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
    for(const g of [GEN[1],GEN[0],GEN[2]])axFace(c,g.x,g.y,g.s,Object.assign({pale,blink:Math.max(0,1-Math.abs(lt-1.1)/.07)},g.o));
    dyDust(c,t,18,'#ffd0a0',5,.7);},
  hand(c,t,lt){axHand(c,lt);},
  gens2(c,t,lt){AXD.gens(c,t,lt+1.4,1);c.save();c.globalCompositeOperation='screen';const r=lp(40,70,ss(0,1.2,lt));c.strokeStyle='rgba(255,170,80,.8)';c.lineWidth=10;c.beginPath();c.arc(220,520,r,0,TAU);c.stroke();c.restore();},
  rear(c,t,lt){c.fillStyle=LG(c,0,0,0,1920,[[0,'#121a48'],[.45,'#3a2a70'],[.7,'#c45a5a'],[.82,'#ffa860'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
    axRays(c,520,1100,'#ffd8a0',.18,t);c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,520,1150,0,700,[[0,'rgba(255,230,180,.9)'],[1,'rgba(255,170,120,0)']]);c.fillRect(0,300,1080,1500);c.restore();
    c.fillStyle='#3a1a24';c.fillRect(0,1500,1080,420);const k=eo(ss(0,1.2,lt)),z=lp(.9,1.05,lt/3.3);c.translate(540,1500);c.scale(z,z);c.translate(-540,-1500);
    axHorseRear(c,480,1520,lp(1.2,1.5,k),t);dyDust(c,t,26,'#ffd8a0',8,.8);},
  flash(c,t,lt){const r=lp(0,1500,eo(ss(0,.5,lt)));if(r<1500){c.save();AXD.rear(c,t,3.3);c.restore();}
    c.save();c.beginPath();c.arc(560,700,r,0,TAU);c.clip();axArena(c,t);axHorseRear(c,620,1250,1.05,t,{rider:0,rim:'#fff0d0'});
    c.save();c.translate(lp(260,330,lt/3),1260);c.scale(.55,.55);axSoldB(c,0,0,1,{hc:'#e8b04a'});c.restore();c.restore();
    if(r<1500){c.strokeStyle='rgba(255,230,190,.7)';c.lineWidth=8;c.beginPath();c.arc(560,700,r,0,TAU);c.stroke();}},
  ride(c,t,lt){axSky(c,t,{hy:880,sx:600});axArmy(c,t,{hy:880,rows:10,y0:900,y1:1180,spear:1});
    c.save();c.translate(lp(200,880,lt/3),1180);axHorseRun(c,t*1.6,'#161019',.55);c.translate(0,-120);c.scale(.5,.5);c.fillStyle='#b8282a';c.beginPath();c.moveTo(0,-60);c.lineTo(160,40+Math.sin(t*9)*12);c.lineTo(20,40);c.closePath();c.fill();c.fillStyle='#efe6d8';c.fillRect(-30,-120,60,120);c.fillStyle='#e8b04a';c.beginPath();c.arc(0,-150,34,0,TAU);c.fill();c.fillStyle='#fbf7ee';c.beginPath();c.moveTo(-20,-170);c.lineTo(-60,-240);c.lineTo(-4,-180);c.closePath();c.fill();c.restore();
    axBlur(c,g=>{axSpears(g,[90,330,760,980],-200,22);for(const [x,y,s] of [[100,1980,2.3],[420,2080,2.6],[780,2000,2.4],[1060,2100,2.6]])axSoldB(g,x,y,s);},8);},
  eyes(c,t,lt){AXD.gens(c,t,0,0);c.fillStyle='rgba(0,0,0,0)';},
  wedge(c,t,lt){axWedge(c,t,ss(0,2,lt));},
};
// «Они смотрят на тебя»: солдаты, на «на тебя» — взгляд в камеру
AXD.eyes=(c,t,lt)=>{c.fillStyle=LG(c,0,0,0,1920,[[0,'#151a40'],[.5,'#7a3a5a'],[.75,'#d2704a'],[1,'#3a1a22']]);c.fillRect(0,0,1080,1920);
  axBlur(c,g=>{for(let i=0;i<7;i++){g.fillStyle='#24141c';g.fillRect(i*170+40,0,22,1920);}},9);const look=lt>2.1?lp(-.7,0,ss(2.1,2.5,lt)):-.7;
  const z=lp(1,1.05,lt/3);c.translate(540,960);c.scale(z,z);c.translate(-540,-960);
  for(const [x,y,s,o] of [[780,700,.85,{cl:'#efe6d8',scale:1,beard:'#2a1a14'}],[330,760,.95,{cl:'#b8352d'}],[100,1000,1.3,{cl:'#efe6d8',scale:1,beard:'#3a241c',fw:1.05}],[640,1020,1.25,{cl:'#efe6d8',scale:1}]])axFace(c,x,y,s,Object.assign({look,blink:Math.max(0,1-Math.abs(lt-1.3)/.07)},o));
  dyDust(c,t,16,'#ffd0a0',9,.7);};

CLIP.draw=(c,t)=>{reset(c);let i=0;while(i<AXS.length-1&&t>=AXS[i+1].t0)i++;const S=AXS[i],lt=t-S.t0;
  c.save();AXD[S.d](c,t,lt);c.restore();reset(c);
  dyDust(c,t,30,'#ffd9a0',3,.8);dyFin(c,t,['','','',0]);
  const h=S.d==='flash'?HUD.flash:S.d==='wedge'?HUD.tac:HUD.war;dyHud(c,t,h[0],h[1],h[2],t/300,'00:00:'+String(Math.floor(t)).padStart(2,'0'));
  axSubs(c,t,S);grain(c,0,.045);};
