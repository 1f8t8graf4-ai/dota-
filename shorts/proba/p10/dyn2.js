"use strict";
/* «Духless» — проба людей «как Династия» (02.12; Андрей: «чел в начале урод, то шея есть, то нет», «ещё нос», «сильный цвет»;
   + разбор Gemini). Два варианта одной и той же модели:
   A — мой: лицо как у Династии (объём мягкой тенью, большие глаза с веком и бликом, длинный нос тенью, шея и тень под челюстью),
       голова крупно, сильный цвет сцены и свет сзади.
   B — с правками Gemini: голова мельче и в нижней половине кадра, сверху воздух; глаза без белков (прищур, как predstav);
       кадр почти в один цвет.
   Одна модель на крупный план и на рост: крупный план — тот же человек целиком, просто камера ближе (шея и пропорции не прыгают).
   Кадры: node render.mjs dyn2 A|B <папка> shots 1,3,5,7   (0–2 Миша · 2–4 шеф · 4–6 Вадим · 6–8 все трое)  */
CLIP.init=async()=>{};
const DV=()=>Q.get('style')==='B'?'B':'A';

// ---------- люди ----------
const DP2={
  misha:{sk:'#e2aa86',sd:'#b9795a',bl:'#e8877a',fw:1.1,hair:'bald',hc:'#3a2a22',stub:.32,brow:'#33251e',eye:'#3f2c22',
    jk:'#1c1b22',jk2:'#2c2b36',sh:'#f1eee9',open:1,chain:1,pants:'#18171d',shoe:'#0d0c10'},
  chief:{sk:'#e4ad88',sd:'#bd7f5f',bl:'#e58a78',fw:1.04,hair:'baldside',hc:'#9a948f',brow:'#5a4c42',eye:'#4a3527',glasses:1,mous:'#8d857f',old:1,
    jk:'#232c44',jk2:'#33405f',sh:'#f2eee8',tie:'#b3312c',pants:'#1d2438',shoe:'#151110'},
  vadim:{sk:'#eebd9c',sd:'#c78d6e',bl:'#ee9488',fw:.98,hair:'curl',hc:'#e0b464',hs:'#b8883a',brow:'#a67c3e',eye:'#3f78a6',
    jk:'#1d2a47',jk2:'#2b3d66',sh:'#a9c3e3',open:1,pants:'#182239',shoe:'#1a120d'},
};

// лицо: единица — полширины лица (100). (0,0) — центр лица. Лоб y −118, подбородок y 132.
function d2FacePath(c,fw){const w=100*fw;c.beginPath();c.moveTo(0,-122);
  c.bezierCurveTo(w*.62,-124,w,-92,w,-30);c.bezierCurveTo(w*1.01,30,w*.92,70,w*.62,104);c.bezierCurveTo(w*.42,126,w*.2,134,0,134);
  c.bezierCurveTo(-w*.2,134,-w*.42,126,-w*.62,104);c.bezierCurveTo(-w*.92,70,-w*1.01,30,-w,-30);c.bezierCurveTo(-w,-92,-w*.62,-124,0,-122);c.closePath();}

function d2Eye(c,P,o,s,ex,ey){const v=o.v,bl=o.blink||0,lk=o.look||0,lid=o.lid??.22,W=v==='A'?30:30,Hh=v==='A'?15:9;
  const al=(cc)=>{cc.beginPath();cc.moveTo(ex-W,ey+2);cc.quadraticCurveTo(ex-4,ey-Hh*1.55,ex+W,ey-1);cc.quadraticCurveTo(ex+2,ey+Hh*1.15,ex-W,ey+2);cc.closePath();};
  c.save();
  if(v==='A'){
    // тень глазницы
    c.fillStyle=rgba(P.sd,.35);c.beginPath();c.ellipse(ex,ey-6,W+10,Hh+12,0,0,TAU);c.fill();
    al(c);c.fillStyle='#f6f0e8';c.fill();c.save();al(c);c.clip();
    const ix=ex+lk*10,iy=ey+1;c.fillStyle=P.eye;c.beginPath();c.arc(ix,iy,13.5,0,TAU);c.fill();
    c.fillStyle=rgba('#000000',.25);c.beginPath();c.arc(ix,iy-5,13.5,Math.PI,TAU);c.fill();
    c.fillStyle='#120c0a';c.beginPath();c.arc(ix,iy,6.2,0,TAU);c.fill();
    c.fillStyle='#ffffff';c.beginPath();c.arc(ix-4,iy-5,3.4,0,TAU);c.fill();c.beginPath();c.arc(ix+5,iy+4,1.5,0,TAU);c.fill();
    // верхнее веко прикрывает глаз + моргание
    c.fillStyle=P.sk;c.fillRect(ex-W-4,ey-Hh*2.2,W*2+8,lp(Hh*2.2*lid+Hh*.9*lid,Hh*3.4,bl));
    c.restore();
    // линия века, ресницы у внешнего угла
    const ly=lp(0,Hh*1.2,bl);c.strokeStyle='#1f1612';c.lineCap='round';c.lineWidth=5.5;c.beginPath();c.moveTo(ex-W,ey+2+ly*.3);c.quadraticCurveTo(ex-4,ey-Hh*1.55+ly*1.6,ex+W,ey-1+ly*.3);c.stroke();
    c.lineWidth=3.5;c.beginPath();c.moveTo(ex+s*(W-4),ey-2+ly*.4);c.lineTo(ex+s*(W+6),ey-7+ly*.4);c.stroke();
    c.strokeStyle=rgba(P.sd,.9);c.lineWidth=2;c.beginPath();c.moveTo(ex-W+6,ey+5);c.quadraticCurveTo(ex,ey+Hh*1.2,ex+W-4,ey+3);c.stroke();
  }else{
    // B: без белков — спокойный прищур: тёмная щель, тяжёлое веко, маленький блик
    c.fillStyle=rgba(P.sd,.4);c.beginPath();c.ellipse(ex,ey-4,W+8,13,0,0,TAU);c.fill();
    al(c);c.fillStyle='#2a1d18';c.fill();c.save();al(c);c.clip();c.fillStyle=mixc(P.eye,'#000000',.35);c.beginPath();c.arc(ex+lk*8,ey+4,11,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.arc(ex+lk*8-3,ey,2.2,0,TAU);c.fill();
    c.fillStyle=P.sk;c.fillRect(ex-W-4,ey-20,W*2+8,lp(13,24,bl));c.restore();
    c.strokeStyle='#1b1310';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(ex-W,ey+2);c.quadraticCurveTo(ex-4,ey-Hh*.9+lp(0,10,bl),ex+W,ey);c.stroke();
    c.strokeStyle=rgba(P.sd,.9);c.lineWidth=3;c.beginPath();c.moveTo(ex-W+2,ey-14);c.quadraticCurveTo(ex,ey-22,ex+W-2,ey-15);c.stroke();
  }
  c.restore();}

function d2Head(c,P,o){const v=o.v,fw=P.fw,w=100*fw,lk=o.look||0,br=o.brow||0,M=o.mouth||{},fx=(o.yaw||0)*16,rim=o.rim,rs=o.rimSide||-1,key=o.key||1;
  // уши
  for(const s of [-1,1]){c.fillStyle=s===key?P.sk:P.sd;c.beginPath();c.ellipse(s*(w-4),6,17,30,s*.1,0,TAU);c.fill();
    c.fillStyle=rgba(P.sd,.9);c.beginPath();c.ellipse(s*(w-2),9,7,16,s*.1,0,TAU);c.fill();}
  // волосы сзади (кудри Вадима — объём за головой)
  if(P.hair==='curl'){c.fillStyle=P.hs;c.beginPath();c.ellipse(0,-70,w*1.08,92,0,0,TAU);c.fill();}
  // лицо
  d2FacePath(c,fw);c.fillStyle=LG(c,0,-120,0,134,[[0,mixc(P.sk,'#ffffff',.08)],[.6,P.sk],[1,mixc(P.sk,P.sd,.35)]]);c.fill();
  c.save();d2FacePath(c,fw);c.clip();
  // мягкая тень со стороны, противоположной свету (не пополам!)
  c.fillStyle=LG(c,-key*w,0,key*w*.15,0,[[0,rgba(P.sd,v==='A'?.85:.75)],[.45,rgba(P.sd,.25)],[1,rgba(P.sd,0)]]);c.fillRect(-w-10,-130,w*2+20,270);
  // румянец
  for(const s of [-1,1]){c.fillStyle=RG(c,fx+s*58,48,0,40,[[0,rgba(P.bl,.42)],[1,rgba(P.bl,0)]]);c.fillRect(fx+s*58-42,6,84,84);}
  // щетина
  if(P.stub){c.fillStyle=LG(c,0,60,0,134,[[0,rgba(P.hc,0)],[.55,rgba(P.hc,P.stub*.6)],[1,rgba(P.hc,P.stub)]]);c.beginPath();c.moveTo(-w,40);c.quadraticCurveTo(-w*.7,120,0,136);c.quadraticCurveTo(w*.7,120,w,40);c.lineTo(w,140);c.lineTo(-w,140);c.closePath();c.fill();
    c.fillStyle=P.sk;c.beginPath();c.ellipse(fx,100,30,16,0,0,TAU);c.fill();}
  // лысина и седина шефа, лысина Миши
  if(P.hair==='bald'||P.hair==='baldside'){c.fillStyle=RG(c,-key*30,-92,0,70,[[0,'rgba(255,240,220,.45)'],[1,'rgba(255,240,220,0)']]);c.fillRect(-w,-130,w*2,120);}
  // контровой свет по краю
  if(rim){c.save();c.globalCompositeOperation='screen';c.strokeStyle=rim;c.lineWidth=8;c.globalAlpha=.7;c.beginPath();c.rect(rs<0?-w-20:w*.35,-130,w*.65+20,270);c.clip();d2FacePath(c,fw);c.stroke();c.restore();}
  c.restore();
  // волосы
  if(P.hair==='baldside'){c.fillStyle=P.hc;for(const s of [-1,1]){c.beginPath();c.moveTo(s*(w-2),-70);c.quadraticCurveTo(s*(w+16),-10,s*(w-6),40);c.lineTo(s*(w-20),30);c.quadraticCurveTo(s*(w-6),-12,s*(w-22),-62);c.closePath();c.fill();}}
  if(P.hair==='curl'){c.fillStyle=P.hc;c.beginPath();c.moveTo(-w-6,-20);c.bezierCurveTo(-w-14,-120,-50,-170,10,-168);c.bezierCurveTo(80,-168,w+18,-120,w+6,-24);
    c.quadraticCurveTo(w-10,-70,w-30,-84);c.quadraticCurveTo(30,-60,-30,-92);c.quadraticCurveTo(-w+10,-80,-w-6,-20);c.closePath();c.fill();
    c.strokeStyle=mixc(P.hc,P.hs,.45);c.lineWidth=4;c.lineCap='round';
    for(const [x,y,r,a] of [[-60,-128,18,0],[-20,-146,20,.6],[26,-140,19,1.2],[66,-118,17,2],[-82,-92,14,-.5],[90,-82,13,2.6],[0,-112,16,.3]]){c.beginPath();c.arc(x,y,r,a,a+2.2);c.stroke();}
    if(rim){c.save();c.globalCompositeOperation='screen';c.strokeStyle=rim;c.globalAlpha=.7;c.lineWidth=8;c.beginPath();c.arc(-10,-60,w*1.05,Math.PI*1.05,Math.PI*1.45);c.stroke();c.restore();}}
  // брови
  for(const s of [-1,1]){const bx=fx+s*48,by=-42+(s*br*0)-(br<0?0:0);const ang=br*s*.22;c.save();c.translate(bx,by);c.rotate(ang);
    c.fillStyle=P.brow;c.beginPath();c.moveTo(-s*30,6);c.quadraticCurveTo(-s*4,-12,s*34,-4);c.lineTo(s*32,4);c.quadraticCurveTo(-s*4,-2,-s*30,14);c.closePath();c.fill();c.restore();}
  // глаза
  for(const s of [-1,1])d2Eye(c,P,o,s,fx+s*46,-6);
  // нос — длинный, тенью сбоку от переносицы, мягкое низ, без треугольника
  const nx=fx+key*-4;c.fillStyle=rgba(P.sd,.75);c.beginPath();c.moveTo(nx-key*-2,-26);c.quadraticCurveTo(nx-key*12,20,nx-key*16,52);
  c.quadraticCurveTo(nx-key*4,64,nx+key*14,58);c.quadraticCurveTo(nx-key*2,54,nx-key*6,46);c.quadraticCurveTo(nx-key*4,12,nx+key*4,-26);c.closePath();c.fill();
  c.fillStyle=rgba(P.sd,.9);c.beginPath();c.ellipse(nx,64,20,6,0,0,TAU);c.fill();
  c.fillStyle='rgba(255,240,226,.45)';c.beginPath();c.ellipse(nx+key*6,50,6,5,0,0,TAU);c.fill();
  // усы шефа
  if(P.mous){c.fillStyle=P.mous;c.beginPath();c.moveTo(fx-44,88);c.quadraticCurveTo(fx,68,fx+44,88);c.quadraticCurveTo(fx,82,fx-44,88);c.fill();}
  // рот: верхняя губа тёмной линией, нижняя — светлее с бликом
  const sm=M.smile||0,op=M.open||0,my=96;
  c.fillStyle=mixc(P.sd,'#7a2f2a',.35);c.beginPath();c.moveTo(fx-26,my+sm*-4);c.quadraticCurveTo(fx,my-6+sm*4,fx+26,my+sm*-4);c.quadraticCurveTo(fx,my+4+op*16,fx-26,my+sm*-4);c.fill();
  c.fillStyle=mixc(P.sk,P.sd,.55);c.beginPath();c.moveTo(fx-18,my+4+op*10);c.quadraticCurveTo(fx,my+18+op*14,fx+18,my+4+op*10);c.quadraticCurveTo(fx,my+8+op*10,fx-18,my+4+op*10);c.fill();
  // морщины шефа
  if(P.old){c.strokeStyle=rgba(P.sd,.8);c.lineWidth=3;c.lineCap='round';for(const y of [-82,-70]){c.beginPath();c.moveTo(fx-40,y);c.quadraticCurveTo(fx,y-7,fx+40,y);c.stroke();}
    for(const s of [-1,1]){c.beginPath();c.moveTo(fx+s*40,52);c.quadraticCurveTo(fx+s*46,82,fx+s*34,104);c.stroke();}}
  // очки
  if(P.glasses){c.strokeStyle='#2a2320';c.lineWidth=5;for(const s of [-1,1]){RR(c,fx+s*46-38,-28,76,46,12);c.stroke();}c.beginPath();c.moveTo(fx-8,-10);c.lineTo(fx+8,-10);c.stroke();
    c.fillStyle='rgba(255,255,255,.18)';for(const s of [-1,1]){c.beginPath();c.moveTo(fx+s*46-30,-24);c.lineTo(fx+s*46-14,-24);c.lineTo(fx+s*46-30,8);c.closePath();c.fill();}}
}

// тело: тот же масштаб, что у головы. (0,0) — центр лица. pose: {arms:'down'|'pocket'|'glass', gl}
function d2Body(c,P,o,full){const v=o.v,key=o.key||1,rim=o.rim,rs=o.rimSide||-1,pose=o.pose||{};
  const SH=P.fw>1.05?224:210;
  // шея — цилиндр, тень от головы сверху
  c.fillStyle=LG(c,-44,0,44,0,[[0,key<0?P.sk:P.sd],[1,key<0?P.sd:P.sk]]);const NW=P.nw||56;c.beginPath();c.moveTo(-NW,100);c.lineTo(NW,100);c.lineTo(NW+6,196);c.lineTo(-NW-6,196);c.closePath();c.fill();
  c.save();c.clip();c.fillStyle=LG(c,0,100,0,170,[[0,rgba(P.sd,1)],[.5,rgba(P.sd,.7)],[1,rgba(P.sd,0)]]);c.fillRect(-70,100,140,90);c.restore();
  const jk=P.jk,jk2=P.jk2;
  // руки (за корпусом) — плечо, рукав, кисть
  const arm=(s)=>{const sx=s*(SH-52),sy=300;let ex=s*(SH+8),ey=560,wx=s*(SH-10),wy=820,hx=wx,hy=wy+40;
    if(pose.arms==='pocket'){ex=s*(SH+22);ey=520;wx=s*(SH-60);wy=700;hx=wx;hy=wy+20;}
    if(pose.arms==='glass'&&s===pose.gl){ex=s*(SH+30);ey=520;wx=s*(SH-40);wy=380;hx=wx;hy=wy-10;}
    c.strokeStyle=s===key?jk2:jk;c.lineCap='round';c.lineJoin='round';c.lineWidth=88;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(ex,ey,wx,wy);c.stroke();
    // манжета и кисть
    if(pose.arms==='pocket'&&!(pose.arms==='glass'&&s===pose.gl)){c.fillStyle=rgba('#000000',.25);c.beginPath();c.ellipse(wx,wy+10,40,16,0,0,TAU);c.fill();return;}
    c.fillStyle=P.sh;c.beginPath();c.ellipse(wx,wy,38,18,0,0,TAU);c.fill();
    c.fillStyle=s===key?P.sk:P.sd;c.beginPath();c.ellipse(hx,hy,32,44,s*.15,0,TAU);c.fill();
    c.fillStyle=rgba(P.sd,.9);c.beginPath();c.ellipse(hx+s*-20,hy-4,12,26,s*.3,0,TAU);c.fill();
    if(pose.arms==='glass'&&s===pose.gl){// стакан виски в руке
      c.save();c.translate(hx,hy-50);c.fillStyle='rgba(235,240,245,.35)';RR(c,-34,-58,68,92,8);c.fill();c.fillStyle='#d98b2b';RR(c,-30,-10,60,40,6);c.fill();
      c.fillStyle='rgba(255,220,150,.7)';c.fillRect(-28,-10,56,6);c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=3;RR(c,-34,-58,68,92,8);c.stroke();
      c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-24,-50,8,70);c.restore();
      c.fillStyle=s===key?P.sk:P.sd;c.beginPath();c.ellipse(hx,hy+4,34,24,0,0,TAU);c.fill();}};
  arm(-1);arm(1);
  // ноги (только в рост)
  if(full){for(const s of [-1,1]){c.fillStyle=s===key?mixc(P.pants,'#ffffff',.06):P.pants;c.beginPath();c.moveTo(s*8,780);c.lineTo(s*150,780);c.lineTo(s*124,1520);c.lineTo(s*40,1520);c.closePath();c.fill();
      c.fillStyle=P.shoe;c.beginPath();c.moveTo(s*30,1512);c.lineTo(s*134,1512);c.quadraticCurveTo(s*178,1530,s*176,1572);c.lineTo(s*26,1572);c.closePath();c.fill();
      c.fillStyle='rgba(255,255,255,.18)';c.fillRect(s>0?60:-130,1520,70,8);}}
  // корпус пиджака: плечи круглые (не трапеция), талия уже
  c.fillStyle=LG(c,0,180,0,860,[[0,jk2],[1,jk]]);c.beginPath();c.moveTo(-60,176);
  c.bezierCurveTo(-130,180,-SH+6,200,-SH,300);c.lineTo(-SH+40,600);c.quadraticCurveTo(-170,720,-164,820);c.lineTo(164,820);c.quadraticCurveTo(170,720,SH-40,600);c.lineTo(SH,300);c.bezierCurveTo(SH-6,200,130,180,60,176);c.closePath();c.fill();
  // мягкая тень со стороны без света
  c.save();c.clip();c.fillStyle=LG(c,-key*SH,0,0,0,[[0,'rgba(0,0,0,.42)'],[1,'rgba(0,0,0,0)']]);c.fillRect(-SH-20,180,SH*2+40,700);
  if(rim){c.globalCompositeOperation='screen';c.strokeStyle=rim;c.globalAlpha=.75;c.lineWidth=14;c.beginPath();c.moveTo(rs*60,176);c.bezierCurveTo(rs*130,180,rs*(SH-6),200,rs*SH,300);c.lineTo(rs*(SH-40),600);c.stroke();}
  c.restore();
  // рубашка
  c.fillStyle=P.sh;c.beginPath();c.moveTo(-62,180);c.lineTo(62,180);c.lineTo(P.open?30:14,P.open?420:600);c.lineTo(P.open?-30:-14,P.open?420:600);c.closePath();c.fill();
  c.fillStyle=rgba('#000000',.12);c.beginPath();c.moveTo(0,200);c.lineTo(62,192);c.lineTo(P.open?30:14,P.open?420:600);c.closePath();c.fill();
  if(P.open){c.fillStyle=LG(c,0,192,0,330,[[0,P.sd],[1,P.sk]]);c.beginPath();c.moveTo(-40,180);c.lineTo(40,180);c.lineTo(0,320);c.closePath();c.fill();
    c.fillStyle=P.sh;for(const s of [-1,1]){c.beginPath();c.moveTo(s*34,172);c.lineTo(s*78,188);c.lineTo(s*36,280);c.lineTo(s*8,230);c.closePath();c.fill();}}
  else{for(const s of [-1,1]){c.fillStyle=P.sh;c.beginPath();c.moveTo(s*8,192);c.lineTo(s*66,190);c.lineTo(s*44,250);c.closePath();c.fill();}
    if(P.tie){c.fillStyle=P.tie;c.beginPath();c.moveTo(-18,214);c.lineTo(18,214);c.lineTo(30,560);c.lineTo(0,600);c.lineTo(-30,560);c.closePath();c.fill();
      c.fillStyle=mixc(P.tie,'#000000',.25);c.beginPath();c.moveTo(0,214);c.lineTo(18,214);c.lineTo(30,560);c.lineTo(0,600);c.closePath();c.fill();
      c.fillStyle=mixc(P.tie,'#ffffff',.12);c.beginPath();c.moveTo(-22,194);c.lineTo(22,194);c.lineTo(16,222);c.lineTo(-16,222);c.closePath();c.fill();}}
  if(P.chain){c.strokeStyle='#e9c35a';c.lineWidth=5;c.beginPath();c.moveTo(-40,214);c.quadraticCurveTo(0,300,40,214);c.stroke();c.fillStyle='#f7dc8a';c.beginPath();c.arc(0,262,6,0,TAU);c.fill();}
  // лацканы
  for(const s of [-1,1]){c.fillStyle=s===key?mixc(jk2,'#ffffff',.08):mixc(jk,'#000000',.15);c.beginPath();c.moveTo(s*62,178);c.lineTo(s*124,196);c.lineTo(s*(P.open?96:84),P.open?380:460);c.lineTo(s*(P.open?32:16),P.open?440:610);c.closePath();c.fill();}
  // пуговица
  c.fillStyle=rgba('#000000',.5);c.beginPath();c.arc(0,P.open?470:640,7,0,TAU);c.fill();
}

// человек целиком: x,yFace — центр лица на экране, s — масштаб (1 = лицо шириной 200 px)
function d2Person(c,who,x,y,s,o,full){const P=DP2[who];c.save();c.translate(x,y);c.scale(s,s);
  if(full){c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(0,1575,220,30,0,0,TAU);c.fill();}
  d2Body(c,P,o,full);d2Head(c,P,o);c.restore();}

// ---------- сцены: сильный цвет и свет сзади ----------
function d2Beams(c,x,y,col,n,a,t){c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const an=-Math.PI/2+(i-(n-1)/2)*.22+Math.sin(t*.4+i)*.03;
  c.fillStyle=LG(c,x,y,x+Math.cos(an)*1400,y+Math.sin(an)*1400,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(an-.05)*1600,y+Math.sin(an-.05)*1600);c.lineTo(x+Math.cos(an+.05)*1600,y+Math.sin(an+.05)*1600);c.closePath();c.fill();}c.restore();}
function d2Bokeh(c,t,cols,n,seed,yMax){c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const x=H1(seed+i*3.7)*1080+Math.sin(t*.3+i)*12,y=H1(seed+i*5.3)*yMax,r=14+H1(seed+i*1.9)*48,col=cols[i%cols.length];
  c.fillStyle=RG(c,x,y,0,r,[[0,rgba(col,.55)],[.7,rgba(col,.25)],[1,rgba(col,0)]]);c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.restore();}
function d2Glow(c,x,y,r,col,a){c.save();c.globalCompositeOperation='screen';c.fillStyle=RG(c,x,y,0,r,[[0,rgba(col,a)],[.4,rgba(col,a*.45)],[1,rgba(col,0)]]);c.fillRect(x-r,y-r,r*2,r*2);c.restore();}

function d2Club(c,t){c.fillStyle=LG(c,0,0,0,1920,[[0,'#12051c'],[.5,'#3a0b45'],[1,'#14051c']]);c.fillRect(0,0,1080,1920);
  // неоновые полосы за спиной, размыты
  c.save();c.filter='blur(10px)';c.lineCap='round';
  for(const [x0,y0,x1,y1,col,w] of [[80,260,1000,180,'#ff3fa4',16],[140,420,940,520,'#7a5cff',12],[60,900,1020,860,'#ff3fa4',10],[300,120,300,1100,'#2fd2ff',8],[820,160,820,1200,'#ff3fa4',8]]){c.strokeStyle=col;c.globalAlpha=.85;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();}
  c.restore();d2Glow(c,540,620,760,'#ff3fa4',.55);d2Beams(c,540,40,'#ff7fd0',5,.16,t);d2Bokeh(c,t,['#ff3fa4','#7a5cff','#2fd2ff'],22,3,1300);}
function d2Office(c,t){c.fillStyle=LG(c,0,0,0,1920,[[0,'#2a0f12'],[1,'#120708']]);c.fillRect(0,0,1080,1920);
  // окно: закат, город размыт
  c.save();RR(c,40,180,1000,1200,8);c.clip();c.fillStyle=LG(c,0,180,0,1380,[[0,'#5a1f5e'],[.38,'#d2486a'],[.62,'#ff8a4a'],[.8,'#ffc062'],[1,'#ffd88a']]);c.fillRect(40,180,1000,1200);
  d2Glow(c,600,1050,620,'#fff0c0',.8);c.filter='blur(6px)';c.fillStyle='#7a2c48';for(let i=0;i<14;i++){const x=40+i*76,h=180+H1(i+4)*420;c.fillRect(x,1380-h,60,h);}
  c.fillStyle='rgba(255,230,180,.55)';for(let i=0;i<14;i++)for(let j=0;j<9;j++)if(H2(i,j)>.6)c.fillRect(60+i*76,1080+j*30,8,10);c.filter='none';c.restore();
  c.fillStyle='#160809';for(const x of [40,370,700,1030])c.fillRect(x-10,170,20,1220);c.fillRect(30,170,1020,22);
  d2Beams(c,620,1100,'#ffc77a',4,.12,t);d2Bokeh(c,t,['#ffb062','#ff7a5a'],12,9,1400);}
function d2Bar(c,t){c.fillStyle=LG(c,0,0,0,1920,[[0,'#031722'],[.55,'#06303f'],[1,'#02101a']]);c.fillRect(0,0,1080,1920);
  // полки с бутылками размыты, янтарный свет
  c.save();c.filter='blur(9px)';for(let r=0;r<3;r++){const y=300+r*260;c.fillStyle='#0c2a33';c.fillRect(0,y+150,1080,16);
    for(let i=0;i<16;i++){const x=20+i*68+H1(i+r)*20,h=90+H1(i*3+r)*70,col=['#d98b2b','#2fbf8a','#c7442f','#f2d58a','#3aa0d6'][(i+r)%5];c.fillStyle=col;c.globalAlpha=.75;RR(c,x,y+150-h,34,h,8);c.fill();c.fillRect(x+12,y+150-h-30,10,34);}}c.restore();c.globalAlpha=1;
  d2Glow(c,250,700,520,'#ffb24a',.45);d2Glow(c,860,560,560,'#3fd2ff',.4);d2Bokeh(c,t,['#ffb24a','#3fd2ff'],18,17,1400);}
function d2Roof(c,t){c.fillStyle=LG(c,0,0,0,1920,[[0,'#26104a'],[.3,'#7a2a6a'],[.52,'#e0566a'],[.66,'#ff9a4a'],[.75,'#ffd27a'],[1,'#ffd27a']]);c.fillRect(0,0,1080,1920);
  d2Glow(c,540,1260,700,'#fff2c8',.9);c.fillStyle='#fff6dc';c.beginPath();c.arc(540,1260,120,0,TAU);c.fill();
  // Москва-Сити силуэтом
  const T=[[90,700,120],[220,520,100],[330,860,90],[430,380,130],[600,300,150],[760,560,110],[880,420,120],[1000,760,100]];
  for(const [x,h,w] of T){c.fillStyle=LG(c,0,1440-h,0,1440,[[0,'#5a2a5a'],[1,'#3a1a40']]);c.beginPath();c.moveTo(x-w/2,1440);c.lineTo(x-w/2,1440-h+30);c.lineTo(x,1440-h-(H1(x)>.5?60:0));c.lineTo(x+w/2,1440-h+30);c.lineTo(x+w/2,1440);c.closePath();c.fill();
    c.fillStyle='rgba(255,210,150,.35)';for(let j=1440-h+60;j<1430;j+=34)c.fillRect(x-w/2+10,j,w-20,4);}
  // крыша
  c.fillStyle=LG(c,0,1440,0,1920,[[0,'#2b1426'],[1,'#120810']]);c.fillRect(0,1440,1080,480);c.fillStyle='rgba(255,180,120,.5)';c.fillRect(0,1440,1080,6);
  // птицы
  c.strokeStyle='#2a1022';c.lineWidth=4;for(let i=0;i<5;i++){const x=(200+i*170+t*30)%1100,y=420+H1(i)*200,f=Math.sin(t*8+i)*8;c.beginPath();c.moveTo(x-16,y-f);c.quadraticCurveTo(x-6,y-6,x,y);c.quadraticCurveTo(x+6,y-6,x+16,y-f);c.stroke();}
  d2Beams(c,540,1260,'#ffd9a0',7,.13,t);}

// B: кадр почти в один цвет — тонируем всё в цвет сцены, кроме акцента
function d2Mono(c,col,a){c.save();reset(c);c.globalCompositeOperation='color';c.globalAlpha=a;c.fillStyle=col;c.fillRect(0,0,1080,1920);c.restore();}

const D2S=[
  {who:'misha',bg:d2Club,rim:'#ff5fb6',rs:-1,key:1,word:[['ТРИДЦАТЬ',0],['ДНЕЙ',1]],loc:'ВИП · КЛУБ',ch:'01 / 05 · ДНО',mono:'#c2309a',look:.15,brow:-.6,mouth:{smile:.6}},
  {who:'chief',bg:d2Office,rim:'#ffbe72',rs:1,key:-1,word:[['ПОДПИШИ',1]],loc:'КАБИНЕТ ШЕФА',ch:'02 / 05 · СДЕЛКА',mono:'#e0703a',look:-.1,brow:-1,lid:.4},
  {who:'vadim',bg:d2Bar,rim:'#5fdcff',rs:-1,key:1,word:[['ЗА',0],['ТЕБЯ',1]],loc:'БАР · НОЧЬ',ch:'03 / 05 · ДРУГ',mono:'#2a9ec4',look:.2,brow:.25,mouth:{smile:.9},pose:{arms:'glass',gl:1}},
];
CLIP.draw=(c,t)=>{const v=DV();reset(c);const i=Math.min(3,Math.floor(t/2)),lt=t-i*2;
  const bl=Math.max(0,1-Math.abs(lt-1.4)/.08);
  if(i<3){const S=D2S[i];S.bg(c,t);
    const o={v,rim:S.rim,rimSide:S.rs,key:S.key,look:S.look,brow:S.brow,mouth:S.mouth,lid:S.lid,blink:bl,pose:S.pose};
    const z=lp(1,1.03,lt/2);
    if(v==='A')d2Person(c,S.who,540,860,2.1*z,o,false);else d2Person(c,S.who,540,1200,1.5*z,o,false);
    if(v==='B')d2Mono(c,S.mono,.36);
    dyDust(c,t,22,S.rim,3+i,.6);dyFin(c,t,['','','',0]);
    dyHud(c,t,S.loc,'2012',S.ch,.2+i*.2,'00:0'+i+':'+String(10+Math.floor(t)).padStart(2,'0'));
    dySub(c,S.word.map(([w,a])=>({t:w,on:true,acc:a})),{y:v==='A'?1440:760,s:104});
  }else{d2Roof(c,t);
    const o=(k,extra)=>Object.assign({v,rim:'#ffd9a0',rimSide:-k,key:k,blink:bl,look:0},extra);
    const s=v==='A'?.62:.5,y=v==='A'?720:880;
    d2Person(c,'chief',250,y+20*s,s,o(-1,{brow:-1,lid:.4}),true);
    d2Person(c,'vadim',830,y,s,o(1,{mouth:{smile:.8},pose:{arms:'glass',gl:-1}}),true);
    d2Person(c,'misha',540,y-30*s,s*1.04,o(1,{mouth:{smile:.6},pose:{arms:'pocket'}}),true);
    if(v==='B')d2Mono(c,'#e0663e',.34);
    dyDust(c,t,30,'#ffd9a0',11,.7);dyFin(c,t,['','','',0]);dyHud(c,t,'МОСКВА-СИТИ · ЗАКАТ','2012','01 / 05 · ВСЕ ХОТЯТ',.15,'00:00:42');
    dySub(c,[{t:'ВСЕ',on:true},{t:'ХОТЯТ',on:true,acc:1}],{y:v==='A'?260:520,s:104});}
  grain(c,0,.045);};
