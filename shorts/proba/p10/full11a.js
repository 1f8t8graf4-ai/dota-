"use strict";
/* «Духless» v11 — полный ролик в стиле главы 01 v3 + места как у Династии (01.12, ночь; Андрей: «сделай фулл ролик в этом стиле,
   учитывая мои доёбы»). Часть A: люди (плоско, крупно, одинаковые весь ролик), телефон как iOS, цифры, HUD и субтитры главы 01.
   Правила: предметы плоские, но детальные; один свет на сцену; без 3D-листов, без иконок-людей, без обводки «наклейкой». */

/* ================= люди ================= */
const G1P={
  max:   {sk:'#e2ae8c',ss:'#bd8467',sd:'#9c6650',hair:'slick',hc:'#2a211d',hs:'#17110f',stub:.55,brow:'#2a211d',suit:'#2b303b',suitS:'#1c2028',shirt:'#eef0f2',tie:null,eye:'#5b4636'},
  chief: {sk:'#e3a982',ss:'#bf7f5c',sd:'#a7694c',hair:'baldside',hc:'#8f8b88',brow:'#4b4038',glasses:1,mous:'#7d7570',wr:1,suit:'#232a3d',suitS:'#181d2b',shirt:'#f1ece6',tie:'#a8302d',tieS:'#86221f',eye:'#4a3527'},
  misha: {sk:'#dca786',ss:'#b47a5e',sd:'#93604a',hair:'bald',stub:.8,brow:'#3a2c24',fw:1.12,suit:null,shirt:'#f3f1ee',shirtS:'#cfcac4',chain:1,eye:'#3d2e24'},
  vadim: {sk:'#e8b896',ss:'#c48d70',sd:'#a3735a',hair:'blond',hc:'#d8b26a',hs:'#a9843f',brow:'#9a7a44',suit:'#1f2a44',suitS:'#151d31',shirt:'#9fb9d9',tie:null,eye:'#3f6a8a'},
  yulia: {sk:'#f0c6a8',ss:'#d39c80',sd:'#b78065',hair:'long',hc:'#1f1a1d',hs:'#120e10',brow:'#1f1a1d',fem:1,beanie:'#c8242c',coat:'#2f3b33',coatS:'#222a25',eye:'#3b2f2a',lips:'#c45a5a'},
  lyosha:{sk:'#f2d2bf',ss:'#d6ad98',sd:'#ba8e7c',hair:'bald',kid:1,fw:.9,brow:'#c9a594',pj:1,eye:'#5a4a40',circ:1},
  clown: {sk:'#e2ae8c',ss:'#bd8467',sd:'#9c6650',hair:'clown',hc:'#ff6a1a',hs:'#c9420a',brow:'#2a211d',clown:1,eye:'#5b4636'},
};
// голова анфас: (0,0) — центр головы, rx 122 · ry 150 при s=1. o: blink, look[-1..1], brow(-1 злой … +1 грустный), mouth{open,smile}, rim
function g1headF(c,P,o={}){const fw=P.fw||1,rx=122*fw*(P.kid?.94:1),ry=150*(P.kid?.94:1),bl=o.blink||0,lk=o.look||0,br=o.brow||0,M=o.mouth||{},rim=o.rim||'#ffc3a8';
  if(P.hair==='long'){c.fillStyle=P.hs;c.beginPath();c.moveTo(-rx-24,-40);c.quadraticCurveTo(-rx-40,220,-rx+10,300);c.lineTo(rx-10,300);c.quadraticCurveTo(rx+40,220,rx+24,-40);c.closePath();c.fill();}
  for(const s of [-1,1]){c.fillStyle=s<0?P.sk:P.ss;c.beginPath();c.ellipse(s*(rx-2),15,20,34,0,0,TAU);c.fill();c.fillStyle=P.sd;c.beginPath();c.ellipse(s*(rx),18,8,17,0,0,TAU);c.fill();}
  c.fillStyle=P.sk;c.beginPath();c.ellipse(0,0,rx,ry,0,0,TAU);c.fill();
  c.save();c.beginPath();c.ellipse(0,0,rx,ry,0,0,TAU);c.clip();
  c.fillStyle=P.ss;c.beginPath();c.moveTo(18,-190);c.bezierCurveTo(40,-50,8,60,44,180);c.lineTo(220,180);c.lineTo(220,-190);c.closePath();c.fill();
  if(P.stub){c.fillStyle=rgba(P.hs||'#2a211d',.16*P.stub);c.beginPath();c.moveTo(-rx,30);c.quadraticCurveTo(-rx*.8,150,0,ry);c.quadraticCurveTo(rx*.8,150,rx,30);c.quadraticCurveTo(rx*.4,110,0,100);c.quadraticCurveTo(-rx*.4,110,-rx,30);c.fill();}
  if(P.circ){c.fillStyle='rgba(120,80,110,.22)';for(const s of [-1,1]){c.beginPath();c.ellipse(s*48,22,28,12,0,0,TAU);c.fill();}}
  if(P.hair==='bald'||P.hair==='baldside'){c.fillStyle='rgba(255,236,214,.5)';c.beginPath();c.ellipse(-36,-112,40,18,-.35,0,TAU);c.fill();}
  c.strokeStyle=rim;c.lineWidth=6;c.globalAlpha=.7;c.beginPath();c.ellipse(0,0,rx-3,ry-3,0,-1.2,.9);c.stroke();c.restore();
  // волосы
  const H=P.hair;c.fillStyle=P.hc||'#222';
  if(H==='baldside'){for(const s of [-1,1]){c.beginPath();c.moveTo(s*(rx-4),-65);c.quadraticCurveTo(s*(rx+12),-5,s*(rx-6),55);c.lineTo(s*(rx-22),45);c.quadraticCurveTo(s*(rx-12),-5,s*(rx-22),-60);c.closePath();c.fill();}}
  else if(H==='slick'){c.beginPath();c.moveTo(-rx-4,-10);c.quadraticCurveTo(-rx-10,-150,-20,-ry-14);c.quadraticCurveTo(rx+10,-ry,rx+4,-20);c.lineTo(rx-8,-40);c.quadraticCurveTo(rx-40,-100,40,-110);c.quadraticCurveTo(-30,-112,-60,-96);c.quadraticCurveTo(-rx+8,-80,-rx+6,-10);c.closePath();c.fill();
    c.fillStyle=P.hs;c.beginPath();c.moveTo(-60,-96);c.quadraticCurveTo(10,-140,rx-8,-40);c.lineTo(rx-12,-52);c.quadraticCurveTo(10,-128,-60,-96);c.fill();
    c.strokeStyle=rgba('#ffffff',.18);c.lineWidth=3;c.beginPath();c.moveTo(-40,-128);c.quadraticCurveTo(20,-150,80,-128);c.stroke();}
  else if(H==='blond'){c.beginPath();c.moveTo(-rx-2,-20);c.quadraticCurveTo(-rx-6,-160,0,-ry-18);c.quadraticCurveTo(rx+6,-160,rx+2,-20);c.lineTo(rx-10,-50);c.quadraticCurveTo(rx-30,-96,30,-92);c.lineTo(-10,-70);c.lineTo(-30,-96);c.quadraticCurveTo(-rx+20,-96,-rx+8,-20);c.closePath();c.fill();
    c.fillStyle=P.hs;c.beginPath();c.moveTo(30,-92);c.quadraticCurveTo(rx-30,-96,rx-10,-50);c.lineTo(rx-4,-80);c.quadraticCurveTo(rx-30,-130,30,-92);c.fill();}
  else if(H==='long'){c.beginPath();c.moveTo(-rx-14,40);c.quadraticCurveTo(-rx-14,-170,0,-ry-12);c.quadraticCurveTo(rx+14,-170,rx+14,40);c.lineTo(rx-6,30);c.quadraticCurveTo(rx-10,-60,40,-70);c.lineTo(-90,-60);c.quadraticCurveTo(-rx+4,-40,-rx+2,40);c.closePath();c.fill();
    c.fillStyle=P.hs;c.beginPath();c.moveTo(-94,-62);c.lineTo(46,-72);c.lineTo(40,-50);c.lineTo(-100,-40);c.closePath();c.fill();}
  else if(H==='clown'){for(let i=0;i<9;i++){const a=Math.PI*(1.05+i*.11),r=rx*1.05;c.beginPath();c.arc(Math.cos(a)*r,Math.sin(a)*r*.95-10,46,0,TAU);c.fill();}c.fillStyle=P.hs;for(let i=0;i<9;i+=2){const a=Math.PI*(1.05+i*.11),r=rx*1.05;c.beginPath();c.arc(Math.cos(a)*r+8,Math.sin(a)*r*.95-2,22,0,TAU);c.fill();}}
  if(P.beanie){c.fillStyle=P.beanie;c.beginPath();c.moveTo(-rx-16,-60);c.quadraticCurveTo(-rx,-ry-70,0,-ry-62);c.quadraticCurveTo(rx,-ry-70,rx+16,-60);c.closePath();c.fill();
    c.fillStyle=mixc(P.beanie,'#000000',.25);RR(c,-rx-20,-80,2*rx+40,36,14);c.fill();c.fillStyle=rgba('#000000',.12);for(let x=-rx;x<rx;x+=18)c.fillRect(x,-ry-40,6,90);}
  // грим клоуна
  if(P.clown){c.fillStyle='#fff6ee';c.beginPath();c.ellipse(-48,-6,40,52,0,0,TAU);c.ellipse(48,-6,40,52,0,0,TAU);c.ellipse(0,96,70,40,0,0,TAU);c.fill();}
  // брови
  c.fillStyle=P.brow;for(const s of [-1,1]){const a=br*.2*s;c.save();c.translate(s*52,-42);c.rotate(a+s*(P.fem?-.04:0));c.beginPath();c.moveTo(-34,P.fem?2:-4);c.quadraticCurveTo(0,P.fem?-12:-10,34,P.fem?0:-6);c.lineTo(34,P.fem?6:6);c.quadraticCurveTo(0,P.fem?-4:2,-34,P.fem?8:8);c.closePath();c.fill();c.restore();}
  // глаза
  for(const s of [-1,1]){const ex=s*50,ey=-10,w=P.kid?30:27,h=P.fem||P.kid?15:13;c.fillStyle='#fbf3ea';c.beginPath();c.ellipse(ex,ey,w,h,0,0,TAU);c.fill();
    c.save();c.beginPath();c.ellipse(ex,ey,w,h,0,0,TAU);c.clip();c.fillStyle=P.eye;c.beginPath();c.arc(ex+lk*9,ey+1,P.kid?13:11,0,TAU);c.fill();c.fillStyle='#120c0a';c.beginPath();c.arc(ex+lk*9,ey+1,5,0,TAU);c.fill();
    c.fillStyle='#fff';c.beginPath();c.arc(ex+lk*9-3,ey-3,2.6,0,TAU);c.fill();c.fillStyle=s<0?P.sk:P.ss;c.fillRect(ex-w-3,ey-h-3,2*w+6,lp(P.fem?4:7,2*h+4,bl));c.restore();
    c.strokeStyle='#2c1f19';c.lineWidth=P.fem?4:3;c.beginPath();c.moveTo(ex-w,ey-h*.5+lp(0,h*1.4,bl));c.quadraticCurveTo(ex,ey-h-2+lp(0,h*1.6,bl),ex+w,ey-h*.5+lp(0,h*1.4,bl));c.stroke();
    if(P.fem){c.beginPath();c.moveTo(ex+s*w*.8,ey-h*.6);c.lineTo(ex+s*(w+8),ey-h*1.1);c.stroke();}}
  if(P.glasses){c.strokeStyle='#2a2422';c.lineWidth=4;for(const s of [-1,1]){RR(c,s*50-40,-32,80,46,10);c.stroke();}c.beginPath();c.moveTo(-10,-16);c.lineTo(10,-16);c.stroke();}
  if(P.wr){c.strokeStyle=P.sd;c.lineWidth=3;c.lineCap='round';for(const y of [-92,-74]){c.beginPath();c.moveTo(-46,y);c.quadraticCurveTo(0,y-8,46,y);c.stroke();}}
  // нос
  if(P.clown){if(!o.nonose){c.fillStyle='#e01e1e';c.beginPath();c.arc(0,52,26,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.arc(-9,43,7,0,TAU);c.fill();}else{c.fillStyle=P.sd;c.beginPath();c.moveTo(6,-4);c.lineTo(20,62);c.lineTo(-4,70);c.closePath();c.fill();}}
  else{c.fillStyle=P.sd;c.beginPath();c.moveTo(6,-4);c.lineTo(20,62);c.lineTo(-4,70);c.closePath();c.fill();c.beginPath();c.ellipse(-12,70,7,4,0,0,TAU);c.ellipse(14,70,7,4,0,0,TAU);c.fill();}
  if(P.mous){c.fillStyle=P.mous;c.beginPath();c.moveTo(-46,98);c.quadraticCurveTo(0,78,46,98);c.quadraticCurveTo(0,92,-46,98);c.fill();}
  // рот
  const op=M.open||0,sm=M.smile||0,my=P.mous?114:106,mw=P.kid?24:30;
  if(op>.08){c.fillStyle='#4a1d1d';c.beginPath();c.ellipse(0,my+6*op,mw*(.8+.3*op),6+26*op,0,0,TAU);c.fill();c.save();c.beginPath();c.ellipse(0,my+6*op,mw*(.8+.3*op),6+26*op,0,0,TAU);c.clip();c.fillStyle='#f4efe8';c.fillRect(-40,my-30*op-4,80,12+6*op);c.fillStyle='#b8505a';c.beginPath();c.ellipse(0,my+26*op,22,12*op,0,0,TAU);c.fill();c.restore();}
  else{c.strokeStyle=P.lips||'#6a3f33';c.lineWidth=P.lips?6:4;c.lineCap='round';c.beginPath();c.moveTo(-mw,my-sm*8);c.quadraticCurveTo(0,my+sm*14,mw,my-sm*8);c.stroke();}
  if(P.clown&&op<=.08){c.strokeStyle='#e01e1e';c.lineWidth=8;c.beginPath();c.moveTo(-50,my-10);c.quadraticCurveTo(0,my+26,50,my-10);c.stroke();}
}
// голова в профиль, смотрит вправо (d=1) или влево (d=-1); (0,0) — центр черепа
function g1headS(c,P,o={}){const d=o.d||1,M=o.mouth||{},op=M.open||0,bl=o.blink||0,br=o.brow||0,rim=o.rim||'#ffc3a8';c.save();c.scale(d,1);
  if(P.hair==='long'){c.fillStyle=P.hs;c.beginPath();c.moveTo(-40,-130);c.quadraticCurveTo(-170,-40,-130,260);c.lineTo(-10,260);c.quadraticCurveTo(-60,60,10,-60);c.closePath();c.fill();}
  // шея
  c.fillStyle=P.ss;c.beginPath();c.moveTo(-40,90);c.lineTo(40,110);c.lineTo(46,230);c.lineTo(-60,230);c.closePath();c.fill();
  // череп + лицо
  c.fillStyle=P.sk;c.beginPath();c.moveTo(-100,-60);c.quadraticCurveTo(-110,-150,0,-155);c.quadraticCurveTo(95,-150,100,-50);c.lineTo(104,-18);c.quadraticCurveTo(108,-6,102,4);
  c.lineTo(132,52);c.quadraticCurveTo(136,64,120,66);c.lineTo(108,70);c.quadraticCurveTo(114,82,108,90);c.lineTo(110,92+op*18);c.quadraticCurveTo(116,106+op*18,104,116+op*18);c.quadraticCurveTo(96,140+op*18,70,138+op*16);
  c.quadraticCurveTo(10,132,-30,96);c.quadraticCurveTo(-80,70,-100,0);c.closePath();c.fill();
  if(op>.08){c.fillStyle='#4a1d1d';c.beginPath();c.moveTo(108,92);c.lineTo(80,96);c.lineTo(108,92+op*18);c.closePath();c.fill();}
  // тень на челюсти и скуле
  c.fillStyle=P.ss;c.beginPath();c.moveTo(-100,0);c.quadraticCurveTo(-80,70,-30,96);c.quadraticCurveTo(10,132,70,138);c.quadraticCurveTo(20,110,-10,70);c.quadraticCurveTo(-50,40,-60,-10);c.closePath();c.fill();
  if(P.stub){c.fillStyle=rgba(P.hs||'#2a211d',.18*P.stub);c.beginPath();c.moveTo(-40,40);c.quadraticCurveTo(-30,96,30,126);c.lineTo(104,116);c.lineTo(104,96);c.quadraticCurveTo(40,90,0,60);c.closePath();c.fill();}
  c.strokeStyle=rim;c.lineWidth=6;c.globalAlpha=.7;c.beginPath();c.moveTo(-6,-152);c.quadraticCurveTo(-108,-150,-102,-30);c.stroke();c.globalAlpha=1;
  // ухо
  c.fillStyle=P.ss;c.beginPath();c.ellipse(-26,12,20,32,.1,0,TAU);c.fill();c.fillStyle=P.sd;c.beginPath();c.ellipse(-24,14,9,17,.1,0,TAU);c.fill();
  // глаз и бровь
  c.fillStyle='#fbf3ea';c.beginPath();c.moveTo(60,-12);c.quadraticCurveTo(76,-24,90,-12);c.quadraticCurveTo(76,-2,60,-12);c.fill();
  c.fillStyle=P.eye;c.beginPath();c.arc(80,-12,7,0,TAU);c.fill();c.fillStyle=P.sk;c.fillRect(56,-28,38,lp(4,20,bl));c.strokeStyle='#2c1f19';c.lineWidth=3;c.beginPath();c.moveTo(58,-14+lp(0,6,bl));c.quadraticCurveTo(76,-26+lp(0,14,bl),92,-12);c.stroke();
  c.fillStyle=P.brow;c.save();c.translate(76,-44);c.rotate(br*-.2);RR(c,-26,-5,50,P.fem?7:11,5);c.fill();c.restore();
  if(P.glasses){c.strokeStyle='#2a2422';c.lineWidth=4;RR(c,54,-34,46,40,8);c.stroke();c.beginPath();c.moveTo(54,-18);c.lineTo(-18,-6);c.stroke();}
  if(P.mous){c.fillStyle=P.mous;c.beginPath();c.moveTo(118,74);c.quadraticCurveTo(96,88,82,82);c.lineTo(100,72);c.closePath();c.fill();}
  if(P.lips){c.fillStyle=P.lips;c.beginPath();c.ellipse(108,96+op*6,6,8,0,0,TAU);c.fill();}
  // волосы
  c.fillStyle=P.hc||'#222';const H=P.hair;
  if(H==='slick'){c.beginPath();c.moveTo(-104,10);c.quadraticCurveTo(-118,-150,10,-162);c.quadraticCurveTo(100,-160,108,-70);c.quadraticCurveTo(60,-110,0,-104);c.quadraticCurveTo(-50,-100,-60,-40);c.quadraticCurveTo(-70,-10,-60,10);c.closePath();c.fill();}
  else if(H==='blond'){c.beginPath();c.moveTo(-104,0);c.quadraticCurveTo(-118,-150,0,-168);c.quadraticCurveTo(110,-160,104,-70);c.quadraticCurveTo(70,-96,20,-100);c.quadraticCurveTo(-50,-100,-60,-30);c.closePath();c.fill();}
  else if(H==='long'){c.beginPath();c.moveTo(-112,30);c.quadraticCurveTo(-120,-160,10,-164);c.quadraticCurveTo(108,-160,108,-50);c.lineTo(84,-58);c.quadraticCurveTo(40,-110,-40,-80);c.quadraticCurveTo(-60,-20,-40,40);c.closePath();c.fill();}
  else if(H==='baldside'){c.beginPath();c.moveTo(-100,-50);c.quadraticCurveTo(-110,10,-70,50);c.lineTo(-40,40);c.quadraticCurveTo(-60,0,-50,-50);c.closePath();c.fill();}
  else if(H==='clown'){for(let i=0;i<6;i++){c.beginPath();c.arc(-90+i*18,-150+i*i*2,44,0,TAU);c.fill();}}
  if(P.beanie){c.fillStyle=P.beanie;c.beginPath();c.moveTo(-118,-40);c.quadraticCurveTo(-120,-210,10,-206);c.quadraticCurveTo(110,-200,112,-74);c.closePath();c.fill();c.fillStyle=mixc(P.beanie,'#000000',.25);c.save();c.rotate(.12);RR(c,-124,-86,240,34,12);c.fill();c.restore();}
  if(P.clown){c.fillStyle='#e01e1e';c.beginPath();c.arc(128,54,22,0,TAU);c.fill();}
  c.restore();}
// туловище по пояс (под головой, (0,0) — центр головы); o.arm — поднятая ладонь {x,y}
function g1torso(c,P,o={}){const rim=o.rim||'#ffc3a8',w=(P.kid?190:270)*(P.fw?Math.min(1.12,P.fw):1);
  const col=P.pj?'#dfe6ee':P.coat||P.suit||P.shirt,colS=P.pj?'#b8c4d2':P.coatS||P.suitS||P.shirtS||'#cfcac4';
  c.fillStyle=P.ss;c.beginPath();c.moveTo(-50,120);c.lineTo(50,120);c.lineTo(58,220);c.lineTo(-58,220);c.closePath();c.fill();
  c.fillStyle=col;c.beginPath();c.moveTo(-w,640);c.lineTo(-w+10,330);c.quadraticCurveTo(-w+20,235,-w+110,222);c.lineTo(w-110,222);c.quadraticCurveTo(w-20,235,w-10,330);c.lineTo(w,640);c.closePath();c.fill();
  c.fillStyle=colS;c.beginPath();c.moveTo(40,222);c.lineTo(w-110,222);c.quadraticCurveTo(w-20,235,w-10,330);c.lineTo(w,640);c.lineTo(60,640);c.closePath();c.fill();
  if(P.pj){c.fillStyle='rgba(80,110,160,.35)';for(let x=-w;x<w;x+=34)c.fillRect(x,240,12,400);}
  if(P.clown){const dots=['#ffd23f','#3aa0ff','#ff4a4a','#4ad06a'];for(let i=0;i<14;i++){c.fillStyle=dots[i%4];c.beginPath();c.arc(-w+40+H1(i*3.3)*(2*w-80),300+H1(i*7.1)*320,18,0,TAU);c.fill();}
    c.fillStyle='#fff';for(let i=-4;i<=4;i++){c.beginPath();c.ellipse(i*38,226,30,22,0,0,TAU);c.fill();}}
  c.strokeStyle=rim;c.globalAlpha=.75;c.lineWidth=5;c.beginPath();c.moveTo(-w+8,350);c.quadraticCurveTo(-w+18,238,-w+110,225);c.stroke();c.beginPath();c.moveTo(w-8,350);c.quadraticCurveTo(w-18,238,w-110,225);c.stroke();c.globalAlpha=1;
  if(P.suit){c.fillStyle=P.shirt;c.beginPath();c.moveTo(-60,218);c.lineTo(60,218);c.lineTo(8,430);c.lineTo(-8,430);c.closePath();c.fill();
    if(P.tie){c.fillStyle=P.tie;c.beginPath();c.moveTo(-20,244);c.lineTo(20,244);c.lineTo(30,424);c.lineTo(0,462);c.lineTo(-30,424);c.closePath();c.fill();c.fillStyle=P.tieS;c.beginPath();c.moveTo(0,244);c.lineTo(20,244);c.lineTo(30,424);c.lineTo(0,462);c.closePath();c.fill();
      c.fillStyle=rgba('#ffffff',.18);for(let y=262;y<440;y+=26){c.save();c.beginPath();c.moveTo(-26,y);c.lineTo(26,y-14);c.lineTo(26,y-6);c.lineTo(-26,y+8);c.closePath();c.fill();c.restore();}
      c.fillStyle=mixc(P.tie,'#ffffff',.12);c.beginPath();c.moveTo(-22,222);c.lineTo(22,222);c.lineTo(16,248);c.lineTo(-16,248);c.closePath();c.fill();}
    else{c.fillStyle=mixc(P.shirt,'#000000',.12);c.beginPath();c.moveTo(-60,218);c.lineTo(0,300);c.lineTo(-18,224);c.closePath();c.fill();c.fillStyle=P.ss;c.beginPath();c.moveTo(-26,218);c.lineTo(26,218);c.lineTo(0,268);c.closePath();c.fill();}
    c.fillStyle=mixc(P.suit,'#ffffff',.08);c.beginPath();c.moveTo(-68,218);c.lineTo(-150,238);c.lineTo(-58,480);c.lineTo(-14,452);c.closePath();c.fill();
    c.fillStyle=P.suitS;c.beginPath();c.moveTo(68,218);c.lineTo(150,238);c.lineTo(58,480);c.lineTo(14,452);c.closePath();c.fill();
    c.fillStyle=rgba('#ffffff',.85);c.beginPath();c.moveTo(-118,300);c.lineTo(-88,296);c.lineTo(-92,316);c.closePath();c.fill();
    for(const y of [520,590]){c.fillStyle='#0d1018';c.beginPath();c.arc(-6,y,7,0,TAU);c.fill();}}
  else if(P.coat){c.fillStyle=mixc(P.coat,'#000000',.2);c.beginPath();c.moveTo(-90,222);c.quadraticCurveTo(0,300,90,222);c.lineTo(110,250);c.quadraticCurveTo(0,330,-110,250);c.closePath();c.fill();
    c.fillStyle='#d9d4c4';c.beginPath();c.moveTo(-50,218);c.quadraticCurveTo(0,252,50,218);c.lineTo(40,240);c.quadraticCurveTo(0,268,-40,240);c.closePath();c.fill();
    c.fillStyle=mixc(P.coat,'#000000',.35);c.fillRect(-3,300,6,340);for(const y of [340,420,500])c.fillRect(-14,y,28,8);}
  else if(!P.pj&&!P.clown){c.fillStyle=P.ss;c.beginPath();c.moveTo(-34,218);c.lineTo(34,218);c.lineTo(0,300);c.closePath();c.fill();
    c.fillStyle=P.shirtS||'#cfcac4';c.beginPath();c.moveTo(-34,218);c.lineTo(-90,226);c.lineTo(-40,290);c.lineTo(0,300);c.closePath();c.fill();c.beginPath();c.moveTo(34,218);c.lineTo(90,226);c.lineTo(40,290);c.lineTo(0,300);c.closePath();c.fill();
    c.fillStyle=rgba('#000000',.12);for(const y of [340,420,500,580]){c.beginPath();c.arc(0,y,5,0,TAU);c.fill();}
    if(P.chain){c.strokeStyle='#d8b14a';c.lineWidth=5;c.beginPath();c.moveTo(-30,224);c.quadraticCurveTo(0,290,30,224);c.stroke();}}
  if(o.arm)g1palm(c,P,o.arm.x,o.arm.y,o.arm.side||1,o.arm.a||0,col,colS);}
// ладонь-варежка с рукавом (как у Династии): рука снизу кадра, ладонь вверх
function g1palm(c,P,x,y,s,a,col,colS){c.save();c.translate(x,y);c.rotate(a);
  c.fillStyle=s>0?colS:col;c.beginPath();c.moveTo(-50,500);c.lineTo(-44,70);c.lineTo(44,70);c.lineTo(52,500);c.closePath();c.fill();
  c.fillStyle='#f1ece6';RR(c,-50,40,100,40,12);c.fill();
  c.fillStyle=P.sk;RR(c,-46,-74,92,124,30);c.fill();c.fillStyle=P.ss;RR(c,s*10,-74,36,124,22);c.fill();
  c.fillStyle=P.sk;c.beginPath();c.ellipse(-s*50,-4,18,34,s*.5,0,TAU);c.fill();
  c.strokeStyle=P.sd;c.lineWidth=2.5;for(let i=1;i<4;i++){c.beginPath();c.moveTo(-46+i*23,-74);c.lineTo(-46+i*23,-40);c.stroke();}c.restore();}
// человек по пояс анфас: x,y — центр головы
function g1bust(c,who,x,y,s,o={}){const P=G1P[who];c.save();c.translate(x,y);c.scale(s,s);g1torso(c,P,o);g1headF(c,P,o);c.restore();}
// по пояс в профиль
function g1side(c,who,x,y,s,o={}){const P=G1P[who],d=o.d||1;c.save();c.translate(x,y);c.scale(s,s);
  const w=P.kid?160:220,col=P.pj?'#dfe6ee':P.fur?'#f3eee6':P.coat||P.suit||P.shirt||'#dddddd',colS=P.pj?'#b8c4d2':P.fur?'#d9d1c4':P.coatS||P.suitS||P.shirtS||'#bbbbbb';
  c.save();c.scale(d,1);c.fillStyle=colS;c.beginPath();c.moveTo(-w,640);c.lineTo(-w+20,320);c.quadraticCurveTo(-w+40,220,-40,210);c.lineTo(70,215);c.quadraticCurveTo(130,230,140,330);c.lineTo(150,640);c.closePath();c.fill();
  c.fillStyle=col;c.beginPath();c.moveTo(-60,640);c.lineTo(-50,300);c.quadraticCurveTo(-30,226,40,214);c.quadraticCurveTo(120,230,136,330);c.lineTo(150,640);c.closePath();c.fill();
  if(P.suit){c.fillStyle=P.shirt;c.beginPath();c.moveTo(56,212);c.lineTo(92,224);c.lineTo(70,330);c.closePath();c.fill();if(P.tie){c.fillStyle=P.tie;c.beginPath();c.moveTo(78,232);c.lineTo(96,236);c.lineTo(88,360);c.closePath();c.fill();}}
  if(P.beanie||P.coat){c.fillStyle=mixc(col,'#000000',.25);c.beginPath();c.moveTo(-20,214);c.quadraticCurveTo(60,250,120,230);c.lineTo(126,256);c.quadraticCurveTo(50,280,-24,240);c.closePath();c.fill();}
  c.strokeStyle=o.rim||'#ffc3a8';c.globalAlpha=.6;c.lineWidth=5;c.beginPath();c.moveTo(-w+22,330);c.quadraticCurveTo(-w+44,226,-40,212);c.stroke();c.globalAlpha=1;c.restore();
  g1headS(c,P,o);c.restore();}
// во весь рост: x — центр, y — пол, h — рост. o: view 'back'|'side'|'front', d, walk (фаза 0..1), bend (0..1), arm ('down'|'phone')
function g1full(c,who,x,y,h,o={}){const P=G1P[who],v=o.view||'back',d=o.d||1,s=h/1000,wk=o.walk,bend=o.bend||0;c.save();c.translate(x,y);c.scale(s,s);
  const col=P.pj?'#dfe6ee':P.clown?'#f2f2f2':P.fur?'#f3eee6':P.coat||P.suit||P.shirt,colS=P.pj?'#b8c4d2':P.clown?'#d8d8d8':P.fur?'#d9d1c4':P.coatS||P.suitS||P.shirtS||'#bbbbbb',leg=P.clown?'#3aa0ff':P.coat?'#1d1f24':P.suit?P.suitS:P.pj?'#c8d2de':P.fur?'#1a1a1e':'#2a2c33',shoe=P.clown?'#e01e1e':'#111215';
  if(o.shadow!==false){c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.ellipse(0,0,v==='side'?180:130,22,0,0,TAU);c.fill();}
  const sw=wk==null?0:Math.sin(wk*TAU),lift=wk==null?0:Math.abs(Math.cos(wk*TAU));
  const legF=(side,ph)=>{const a=(v==='side'?.42:.08)*ph*side,hip=[side*(v==='side'?0:40),-470];c.save();c.translate(hip[0],hip[1]+(wk==null?0:-6*lift));c.rotate(-a*d);
    c.fillStyle=leg;RR(c,-34,0,68,450,28);c.fill();if(side>0&&v==='side'){c.fillStyle='rgba(0,0,0,.25)';RR(c,-34,0,68,450,28);c.fill();}
    c.fillStyle=shoe;if(v==='side'){RR(c,-30,428,P.clown?190:110,46,20);}else{RR(c,-42,432,84,44,18);}c.fill();c.restore();};
  legF(1,sw);legF(-1,-sw);
  c.save();c.translate(0,-470);c.rotate(bend*1.1*d);
  // туловище
  c.fillStyle=col;c.beginPath();c.moveTo(-120,0);c.lineTo(-130,-300);c.quadraticCurveTo(-128,-380,-60,-390);c.lineTo(60,-390);c.quadraticCurveTo(128,-380,130,-300);c.lineTo(120,0);c.closePath();c.fill();
  c.fillStyle=colS;c.beginPath();c.moveTo(20,-390);c.lineTo(60,-390);c.quadraticCurveTo(128,-380,130,-300);c.lineTo(120,0);c.lineTo(30,0);c.closePath();c.fill();
  if(P.clown){const dots=['#ffd23f','#3aa0ff','#ff4a4a','#4ad06a'];for(let i=0;i<10;i++){c.fillStyle=dots[i%4];c.beginPath();c.arc(-100+H1(i*3.3)*200,-340+H1(i*7.1)*320,14,0,TAU);c.fill();}c.fillStyle='#fff';for(let i=-3;i<=3;i++){c.beginPath();c.ellipse(i*34,-392,26,18,0,0,TAU);c.fill();}}
  if(v==='front'&&P.suit){c.fillStyle=P.shirt;c.beginPath();c.moveTo(-40,-392);c.lineTo(40,-392);c.lineTo(0,-260);c.closePath();c.fill();if(P.tie){c.fillStyle=P.tie;c.beginPath();c.moveTo(-12,-380);c.lineTo(12,-380);c.lineTo(16,-250);c.lineTo(0,-232);c.lineTo(-16,-250);c.closePath();c.fill();}}
  c.strokeStyle=o.rim||'#ffc3a8';c.globalAlpha=.55;c.lineWidth=6;c.beginPath();c.moveTo(-128,-260);c.quadraticCurveTo(-126,-380,-60,-388);c.stroke();c.globalAlpha=1;
  // руки
  const armF=(side,ph)=>{const hang=bend*1.1*d,a=(o.arm==='phone'&&side>0)?-2.1*d:(v==='side'?-.35*ph*side:.06*side)-hang*.9;c.save();c.translate(side*(v==='side'?10:120),-360);c.rotate(a);
    c.fillStyle=side>0?colS:col;RR(c,-30,0,60,360,28);c.fill();if(side>0&&v==='side'){c.fillStyle='rgba(0,0,0,.18)';RR(c,-30,0,60,360,28);c.fill();}c.fillStyle=P.sk;RR(c,-26,340,52,74,24);c.fill();c.restore();};
  armF(-1,-sw);armF(1,sw);
  // голова
  c.save();c.translate(0,-520);c.scale(.82,.82);
  if(v==='back'){c.fillStyle=P.ss;RR(c,-46,60,92,90,20);c.fill();c.fillStyle=P.ss;c.beginPath();c.ellipse(0,0,120,146,0,0,TAU);c.fill();
    c.fillStyle=P.hc||P.ss;if(P.hair!=='bald')c.beginPath(),c.ellipse(0,-14,124,140,0,Math.PI*.98,Math.PI*2.02),c.lineTo(110,60),c.quadraticCurveTo(0,96,-110,60),c.closePath(),c.fill();
    if(P.hair==='long'){c.fillStyle=P.hc;c.beginPath();c.moveTo(-120,-20);c.quadraticCurveTo(-140,200,-90,260);c.lineTo(90,260);c.quadraticCurveTo(140,200,120,-20);c.closePath();c.fill();}
    if(P.beanie){c.fillStyle=P.beanie;c.beginPath();c.ellipse(0,-60,128,110,0,Math.PI,TAU);c.fill();c.fillStyle=mixc(P.beanie,'#000000',.25);c.fillRect(-130,-70,260,32);}
    if(P.clown){c.fillStyle=P.hc;for(let i=0;i<8;i++){c.beginPath();c.arc(-110+i*31,-60-Math.sin(i/7*Math.PI)*70,46,0,TAU);c.fill();}}
    c.strokeStyle=o.rim||'#ffc3a8';c.globalAlpha=.6;c.lineWidth=7;c.beginPath();c.ellipse(0,0,118,144,0,-2.6,-1.2);c.stroke();c.globalAlpha=1;}
  else if(v==='side')g1headS(c,P,{d,mouth:o.mouth,rim:o.rim});
  else g1headF(c,P,{rim:o.rim,mouth:o.mouth,look:o.look,blink:o.blink});
  c.restore();c.restore();c.restore();}

/* ================= телефон как iOS ================= */
// md: 'call' исходящий/идёт, 'in' входящий, 'off' абонент недоступен. Экран 1:2.1 на весь кадр
function g1phone(c,t,o){const k=o.k??1,sc=o.sc||1,y=o.dy||0;c.save();c.translate(540,960+y+(1-E.outC(k))*900);c.scale(sc,sc);
  const w=760,h=1580;c.fillStyle='rgba(0,0,0,.55)';RR(c,-w/2+18,-h/2+30,w,h,96);c.fill();
  c.fillStyle='#1a1b1f';RR(c,-w/2-16,-h/2-16,w+32,h+32,110);c.fill();c.fillStyle='#3a3c42';RR(c,-w/2-10,-h/2-10,w+20,h+20,106);c.fill();
  c.save();RR(c,-w/2,-h/2,w,h,96);c.clip();
  const th={red:['#3a0d10','#120405'],grey:['#2c3138','#101215'],blue:['#14243c','#070b12'],warm:['#5a3220','#1a0e08']}[o.th||'grey'];
  c.fillStyle=LG(c,0,-h/2,0,h/2,[[0,th[0]],[1,th[1]]]);c.fillRect(-w/2,-h/2,w,h);
  c.fillStyle=RG(c,0,-300,0,700,[[0,'rgba(255,255,255,.08)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-w/2,-h/2,w,h);
  // статус-бар и остров
  font(c,{f:'M',w:700,s:30});c.fillStyle='#fff';c.textAlign='left';c.fillText(o.clock||'05:52',-w/2+70,-h/2+64);
  c.fillStyle='#000';RR(c,-118,-h/2+28,236,64,32);c.fill();
  c.fillStyle='#fff';for(let i=0;i<4;i++)c.fillRect(w/2-200+i*14,-h/2+64-8-i*5,9,8+i*5);RR(c,w/2-128,-h/2+44,52,24,6);c.fill();c.fillStyle='#fff';c.fillRect(w/2-74,-h/2+50,4,12);
  // имя и состояние
  const off=o.md==='off';
  c.fillStyle=o.avc||'#5d6470';c.beginPath();c.arc(0,-h/2+310,96,0,TAU);c.fill();tx(c,o.av||'?',0,-h/2+340,{f:'M',w:600,s:84,c:'#fff'});
  tx(c,o.name,0,-h/2+500,{f:'M',w:600,s:76,c:'#fff'});
  tx(c,off?'Абонент недоступен':o.sub||'',0,-h/2+566,{f:'M',w:500,s:36,c:off?'#ff6b60':'rgba(235,235,245,.62)'});
  if(o.timer&&!off)tx(c,o.timer,0,-h/2+620,{f:'M',w:500,s:34,c:'rgba(235,235,245,.62)'});
  if(o.md==='in'){// входящий: «Напомнить · Сообщение», слайдер/кнопки
    for(const [x,lab,ic] of [[-210,'Напомнить','⏰'],[210,'Сообщение','✉']]){c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.arc(x,h/2-460,52,0,TAU);c.fill();tx(c,lab,x,h/2-380,{f:'M',w:500,s:26,c:'#fff'});}
    for(const [x,cc,rot] of [[-210,'#ff3b30',2.35],[210,'#34c759',0]]){const pul=1+.05*Math.sin(t*6);c.fillStyle=cc;c.beginPath();c.arc(x,h/2-230,86*(x>0?pul:1),0,TAU);c.fill();g1handset(c,x,h/2-230,1.1,rot);}
    tx(c,'Отклонить',-210,h/2-110,{f:'M',w:500,s:28,c:'#fff'});tx(c,'Принять',210,h/2-110,{f:'M',w:500,s:28,c:'#fff'});}
  else{// идёт вызов: 6 кнопок + красная
    const B=[['звук выкл.','mic'],['клавиши','pad'],['динамик','spk'],['добавить','add'],['FaceTime','cam'],['контакты','ppl']];
    B.forEach(([lab,ic],i)=>{const x=(i%3-1)*220,yy=h/2-640+Math.floor(i/3)*230,on=ic==='spk'&&o.spk;c.fillStyle=on?'#fff':'rgba(255,255,255,.18)';c.beginPath();c.arc(x,yy,78,0,TAU);c.fill();
      g1ico(c,ic,x,yy,on?'#111':'#fff');tx(c,lab,x,yy+120,{f:'M',w:500,s:25,c:'#fff'});});
    c.fillStyle='#ff3b30';c.beginPath();c.arc(0,h/2-170,84,0,TAU);c.fill();g1handset(c,0,h/2-170,1.1,2.35);
    if(o.wave){// громкость крика — полоса над кнопками
      const n=34;for(let i=0;i<n;i++){const a=o.wave*(.3+.7*Math.abs(Math.sin(t*14+i*.7)*Math.sin(t*5.3+i*1.3)))*(1-Math.abs(i/(n-1)-.5)*1.2);const hh=8+180*a,x=-w/2+80+i*(w-160)/(n-1);
        c.fillStyle=o.wave>.5?'#ff4a3d':'rgba(255,255,255,.6)';RR(c,x-6,-h/2+760-hh/2,12,hh,6);c.fill();}}}
  // домашняя полоска
  c.fillStyle='rgba(255,255,255,.75)';RR(c,-110,h/2-34,220,10,5);c.fill();
  c.restore();
  // блик стекла
  c.save();RR(c,-w/2,-h/2,w,h,96);c.clip();c.fillStyle=LG(c,-w/2,-h/2,w/2,h/2,[[0,'rgba(255,255,255,.07)'],[.35,'rgba(255,255,255,0)']]);c.fillRect(-w/2,-h/2,w,h);c.restore();
  c.restore();}
function g1handset(c,x,y,s,r){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.fillStyle='#fff';c.beginPath();c.moveTo(-30,-14);c.quadraticCurveTo(0,-26,30,-14);c.lineTo(34,0);c.lineTo(20,4);c.lineTo(16,-6);c.quadraticCurveTo(0,-10,-16,-6);c.lineTo(-20,4);c.lineTo(-34,0);c.closePath();c.fill();c.restore();}
function g1ico(c,k,x,y,col){c.save();c.translate(x,y);c.fillStyle=col;c.strokeStyle=col;c.lineWidth=5;c.lineCap='round';
  if(k==='mic'){RR(c,-12,-30,24,40,12);c.fill();c.beginPath();c.arc(0,0,22,.1,Math.PI-.1);c.stroke();c.fillRect(-2,22,4,12);c.beginPath();c.moveTo(-26,-30);c.lineTo(26,30);c.stroke();}
  else if(k==='pad'){for(let i=0;i<12;i++){if(i===9||i===11)continue;c.beginPath();c.arc((i%3-1)*18,-27+Math.floor(i/3)*18,6,0,TAU);c.fill();}}
  else if(k==='spk'){c.beginPath();c.moveTo(-26,-10);c.lineTo(-12,-10);c.lineTo(4,-24);c.lineTo(4,24);c.lineTo(-12,10);c.lineTo(-26,10);c.closePath();c.fill();c.beginPath();c.arc(6,0,14,-.8,.8);c.stroke();c.beginPath();c.arc(6,0,26,-.8,.8);c.stroke();}
  else if(k==='add'){c.beginPath();c.moveTo(-22,0);c.lineTo(22,0);c.moveTo(0,-22);c.lineTo(0,22);c.stroke();}
  else if(k==='cam'){RR(c,-28,-16,38,32,8);c.fill();c.beginPath();c.moveTo(12,-6);c.lineTo(28,-16);c.lineTo(28,16);c.lineTo(12,6);c.closePath();c.fill();}
  else if(k==='ppl'){c.beginPath();c.arc(0,-10,11,0,TAU);c.fill();c.beginPath();c.arc(0,22,22,Math.PI,TAU);c.fill();}
  c.restore();}

/* ================= крупные цифры и слова (плоско, без «золотого WordArt») ================= */
function g1num(c,s,y,o={}){const k=E.outB(cl(o.k??1)),a=cl((o.k??1)*3);if(a<=0)return;c.save();c.globalAlpha=a*(o.a??1);c.translate(o.x??540,y);c.scale(lp(o.from??1.25,1,k),lp(o.from??1.25,1,k));
  font(c,{f:'T',w:900,s:o.s||200});const w=c.measureText(s).width,sc=Math.min(1,(o.max||960)/w);c.scale(sc,sc);c.textAlign='center';c.textBaseline='middle';
  c.lineJoin='round';c.lineWidth=(o.s||200)*.14;c.strokeStyle='rgba(6,8,12,.95)';c.strokeText(s,0,0);c.fillStyle=o.col||'#ffffff';c.fillText(s,0,0);
  if(o.cap){c.letterSpacing='8px';font(c,{f:'M',w:800,s:o.cs||40,ls:8});c.lineWidth=10;c.strokeText(o.cap,0,(o.s||200)*.62);c.fillStyle=o.cc||'#c9d0d8';c.fillText(o.cap,0,(o.s||200)*.62);}
  c.restore();}

/* ================= HUD и субтитры — как в главе 01 v3 ================= */
const G1CH=[[0,'01 / 05 · ДНО'],[13.73,'02 / 05 · ВСЕ ХОТЯТ'],[39.93,'03 / 05 · ЮЛЯ'],[76.64,'04 / 05 · РАСПЛАТА'],[100.89,'05 / 05 · ПОМОЙКА']];
function g1hud(c,t,loc){if(!loc)return;c.save();reset(c);c.fillStyle=LG(c,0,0,0,220,[[0,'rgba(4,6,10,.6)'],[1,'rgba(4,6,10,0)']]);c.fillRect(0,0,W,220);c.fillStyle=LG(c,0,1680,0,H,[[0,'rgba(4,6,10,0)'],[1,'rgba(4,6,10,.65)']]);c.fillRect(0,1680,W,240);
  c.fillStyle='#ff3b30';c.beginPath();c.arc(62,92,8,0,TAU);c.fill();
  txt(c,loc,82,93,{font:'700 30px Man',fill:'rgba(255,255,255,.92)',align:'left',ls:2,shadow:'rgba(0,0,0,.6)',sb:10});
  txt(c,'2012',1018,93,{font:'700 30px Man',fill:'rgba(255,255,255,.75)',align:'right',ls:3,shadow:'rgba(0,0,0,.6)',sb:10});
  let ch=0;while(ch+1<G1CH.length&&t>=G1CH[ch+1][0])ch++;const y=1810,x0=60,x1=1020,T=SCEN10.T;
  c.fillStyle='rgba(255,255,255,.18)';c.fillRect(x0,y,x1-x0,3);c.fillStyle='#ffd23f';c.fillRect(x0,y,(x1-x0)*cl(t/T),3);
  for(const [a] of G1CH){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(x0+(x1-x0)*a/T-1,y-6,2,15);}
  txt(c,G1CH[ch][1],x0,y-30,{font:'700 24px Man',fill:'rgba(255,255,255,.8)',align:'left',ls:3});c.restore();}
function g1sub(c,t){for(let ri=0;ri<F10R.length;ri++){const L=F10R[ri],nx=F10R[ri+1],end=Math.min(L.b+.35,nx?nx.a-.03:1e9);if(t<L.a-.05||t>end)continue;
  let ci=L.ch.findIndex(ch=>t<L.w[ch[ch.length-1]].b+.05);if(ci<0)ci=L.ch.length-1;const ids=L.ch[ci];
  if(L.clip){F10quote(c,ids.map(j=>({t:L.w[j].t,on:t>=L.w[j].a})));return;}
  const ws=ids.map(j=>({s:L.w[j].t.toUpperCase(),on:t>=L.w[j].a-.02,key:L.w[j].acc}));const st=L.w[ids[0]].a,sc=1+.06*Math.exp(-Math.max(0,t-st)*20);
  c.save();reset(c);c.font='900 84px Mont';const sp=22,lines=[];let line=[],lw=0;for(const w of ws){const ww=c.measureText(w.s).width;if(line.length&&lw+sp+ww>920){lines.push([line,lw]);line=[];lw=0;}line.push(Object.assign(w,{ww}));lw+=(line.length>1?sp:0)+ww;}lines.push([line,lw]);
  const y0=(G1SUBY||1400)-(lines.length-1)*48;c.translate(540,y0);c.scale(sc,sc);
  lines.forEach(([Ln,w],li)=>{let x=-w/2;for(const o of Ln){txt(c,o.s,x+o.ww/2,li*96,{font:'900 84px Mont',fill:o.on?(o.key?'#ffd23f':'#ffffff'):'rgba(205,210,218,.7)',sw:14,stroke:'rgba(6,8,12,.95)'});x+=o.ww+sp;}});c.restore();return;}}
let G1SUBY=1400;
// финиш кадра: виньетка, мягкий свет, зерно
function g1fin(c,i,o={}){reset(c);c.fillStyle=RG(c,540,900,500,1250,[[0,'rgba(0,0,0,0)'],[1,`rgba(0,0,0,${o.v??.55})`]]);c.fillRect(0,0,W,H);
  c.fillStyle=LG(c,0,0,0,H,[[0,'rgba(5,5,8,.55)'],[.12,'rgba(5,5,8,0)'],[.84,'rgba(5,5,8,0)'],[1,'rgba(5,5,8,.6)']]);c.fillRect(0,0,W,H);}
// пылинки в свете
function g1dust(c,t,n,col,seed,a=1,area){dyDust(c,t,n,col,seed,a);}
