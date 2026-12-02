"use strict";
/* «Духless» — люди v3 (02.12; Андрей на dyn2: «это куклы пиздец»). Почему были куклы: лицо строго в лоб и симметрично,
   голова-яйцо, черты маленькие в центре, бледный свет, человек один посреди кадра.
   Тут голова считается как объём: стопка горизонтальных эллипсов (ширина a(y), глубина c(y)), поворот yaw и наклон —
   контур, нос, глаза, рот, уши проецируются честно; дальняя сторона сжимается, нос выходит за щёку, дальнее ухо прячется.
   Свет — цветной сбоку + кромка сзади, тень занимает свою сторону лица. Кадр — как у Династии: голова не по центру,
   передний план размыт, сзади мир.
   Кадры: node render.mjs dyn3 - <папка> shots 1,3,5,7 (Миша · шеф · Вадим · трое в рост). Грузит dyn2 (фоны, тело). */

const D3={
  misha:{sk:'#d99f7c',sd:'#9e6249',dk:'#7a4636',fw:1.08,jaw:.85,long:1,hair:'buzz',hc:'#2a1f1a',stub:.26,brow:'#2a1f1a',eye:'#3a271d',
    jk:'#18171d',jk2:'#2a2932',sh:'#ece8e2',open:1,chain:1,pants:'#141318',shoe:'#0b0a0d'},
  chief:{sk:'#dda482',sd:'#a46a4f',dk:'#7e4c39',fw:1.12,jaw:1,long:.97,hair:'side',hc:'#a39d97',brow:'#6a5c52',eye:'#3d2b20',glasses:1,mous:'#9a928b',old:1,jowl:1,
    jk:'#202940',jk2:'#313e5e',sh:'#efebe5',tie:'#b02f2a',pants:'#1b2236',shoe:'#130f0d'},
  vadim:{sk:'#e9b593',sd:'#b5785b',dk:'#8a5541',fw:.98,jaw:.7,long:1.01,hair:'curl',hc:'#d9ab5c',hs:'#a77a34',brow:'#9c7238',eye:'#3b73a3',
    jk:'#1c2846',jk2:'#2a3c66',sh:'#a6c0e2',open:1,pants:'#172036',shoe:'#18110c'},
};

// профиль головы по высоте y (−150 макушка … 140 подбородок): полуширина a, полуглубина c, сдвиг вперёд z0
function d3Prof(P,y){const fw=P.fw,L=P.long;y/=L;let a,c,z0=0;
  if(y<-40){const k=(y+40)/112;a=100*fw*Math.sqrt(Math.max(0,1-k*k));c=108*Math.sqrt(Math.max(0,1-k*k));}
  else if(y<40){a=100*fw*(1-((y-10)/180)**2*.25);c=106;}
  else{const k=Math.min(1,(y-40)/100),e=k*k*(3-2*k);a=lp(98*fw,42*fw+P.jaw*30,e)*Math.sqrt(Math.max(0,1-Math.max(0,(k-.8)/.2)**2*.7));c=lp(104,70,e);z0=lp(0,22,e);}
  return [a,c,z0];}
// проекция точки на голове (x,y,z) при повороте yaw (рад) — возвращает [X,Y,глубина]
const d3P=(x,y,z,yw)=>[x*Math.cos(yw)+z*Math.sin(yw),y,-x*Math.sin(yw)+z*Math.cos(yw)];
function d3Pts(P,yw){const L=[],R=[];for(let y=-150*P.long;y<=140*P.long;y+=6){const [a,cc,z0]=d3Prof(P,y);const sh=z0*Math.sin(yw),hw=Math.sqrt((a*Math.cos(yw))**2+(cc*Math.sin(yw))**2);
    L.push([sh-hw,y]);R.push([sh+hw,y]);}return {L,R};}
function d3Outline(c,P,yw){const {L,R}=d3Pts(P,yw);c.beginPath();c.moveTo(L[0][0],L[0][1]);for(const p of R)c.lineTo(p[0],p[1]);for(let i=L.length-1;i>=0;i--)c.lineTo(L[i][0],L[i][1]);c.closePath();return {L,R};}
// точка на поверхности лица: по x (−1..1 доля ширины) и y → 3D
function d3S(P,u,y){const [a,c,z0]=d3Prof(P,y);const x=u*a,z=z0+c*Math.sqrt(Math.max(0,1-u*u));return [x,y,z];}
const d3Q=(P,u,y,yw,dz=0)=>{const [x,yy,z]=d3S(P,u,y);return d3P(x,yy,z+dz,yw);};

function d3Head(c,P,o){const yw=o.yaw||0,ky=o.key||-1,lk=o.look||0,br=o.brow||0,M=o.mouth||{},rim=o.rim,lc=o.lc||'#ffb070',bl=o.blink||0,lid=o.lid??.3;
  const T=(u,y,dz)=>d3Q(P,u,y,yw,dz);
  // уши: видно ближнее, дальнее прячется за голову
  for(const s of [-1,1]){const [a]=d3Prof(P,10);const p=d3P(s*a*.98,10,-12,yw);if(p[2]<-40)continue;const sq=Math.max(.25,Math.abs(Math.cos(yw+s*1.35)));
    c.fillStyle=(s===ky)?P.sk:P.sd;c.beginPath();c.ellipse(p[0]+s*6*sq,p[1],20*sq+4,32,0,0,TAU);c.fill();c.fillStyle=rgba(P.dk,.7);c.beginPath();c.ellipse(p[0]+s*8*sq,p[1]+3,8*sq+2,17,0,0,TAU);c.fill();}
  // кудри сзади
  if(P.hair==='curl'){c.fillStyle=P.hs;c.save();c.translate(0,-10);c.scale(1.12,1.1);d3Outline(c,P,yw);c.restore();c.save();c.beginPath();c.rect(-300,-260,600,230);c.clip();c.translate(0,-10);c.scale(1.12,1.1);d3Outline(c,P,yw);c.fill();c.restore();}
  // лицо
  d3Outline(c,P,yw);c.fillStyle=P.sk;c.fill();
  c.save();d3Outline(c,P,yw);c.clip();
  // тень: сторона от света. Терминатор — по проекции ребра лица (u≈−0.25 со стороны тени), мягко
  const tx=T(-ky*.2,0)[0],ex=T(-ky*1,0)[0];
  c.fillStyle=LG(c,tx,0,ex,0,[[0,rgba(P.sd,0)],[.25,rgba(P.sd,.75)],[1,rgba(P.dk,.9)]]);c.fillRect(-260,-200,520,400);
  // низ лица темнее, лоб светлее
  c.fillStyle=LG(c,0,-150,0,150,[[0,'rgba(255,240,225,.12)'],[.55,'rgba(0,0,0,0)'],[1,rgba(P.dk,.35)]]);c.fillRect(-260,-200,520,400);
  // цветной свет со стороны ключа
  c.save();c.globalCompositeOperation='soft-light';c.fillStyle=LG(c,T(ky,0)[0],0,tx,0,[[0,rgba(lc,.9)],[1,rgba(lc,0)]]);c.fillRect(-260,-200,520,400);c.restore();
  // глазницы и щёки
  for(const s of [-1,1]){const p=T(s*.42,-6);c.fillStyle=rgba(P.dk,.28);c.beginPath();c.ellipse(p[0],p[1]-4,34*Math.abs(Math.cos(yw+s*.45))+6,24,0,0,TAU);c.fill();}
  const cb=T(ky*.55,30);c.fillStyle=RG(c,cb[0],cb[1],0,60,[[0,'rgba(255,170,140,.28)'],[1,'rgba(255,170,140,0)']]);c.fillRect(cb[0]-60,cb[1]-60,120,120);
  // щетина и стрижка
  if(P.stub){c.save();c.filter='blur(5px)';c.globalAlpha=P.stub;c.fillStyle=P.hc;c.beginPath();const pts=[];for(let u=-1;u<=1.001;u+=.1)pts.push(T(u,u*u*40+50));pts.push(T(1,150),T(-1,150));
    c.moveTo(pts[0][0],pts[0][1]);for(const p of pts)c.lineTo(p[0],p[1]);c.closePath();c.fill();c.restore();
  }
  if(P.hair==='buzz'){c.fillStyle=rgba(P.hc,.82);c.beginPath();const H=[];for(let u=-1.05;u<=1.05;u+=.1)H.push(T(Math.max(-1,Math.min(1,u)),-78+Math.abs(u)**3*30));
    c.moveTo(-300,-300);for(const p of H)c.lineTo(p[0],p[1]);c.lineTo(300,-300);c.closePath();c.fill();
    c.fillStyle='rgba(255,230,210,.16)';const h=T(ky*.3,-118);c.beginPath();c.ellipse(h[0],h[1],46,18,-.2,0,TAU);c.fill();}
  if(P.hair==='side'){const h=T(-ky*.2,-115);c.fillStyle=RG(c,T(ky*.35,-112)[0],-112,0,70,[[0,'rgba(255,238,220,.5)'],[1,'rgba(255,238,220,0)']]);c.fillRect(-200,-200,400,140);}
  // кромка сзади
  if(rim){c.globalCompositeOperation='screen';c.strokeStyle=rim;c.lineWidth=10;c.globalAlpha=.8;c.beginPath();c.rect(o.rs<0?-300:T(.6,0)[0],-260,o.rs<0?300+T(-.6,0)[0]:300,520);c.clip();d3Outline(c,P,yw);c.stroke();c.globalCompositeOperation='source-over';c.globalAlpha=1;}
  c.restore();
  // седина шефа по бокам
  if(P.hair==='side'){c.fillStyle=P.hc;for(const s of [-1,1]){const a=T(s*1,-62),b=T(s*1,26),i1=T(s*.93,20),i2=T(s*.94,-58);if(d3P(...d3S(P,s*.9,0),yw)[2]<-30)continue;
      c.beginPath();c.moveTo(a[0]+s*4,a[1]);c.quadraticCurveTo(a[0]+s*16,(a[1]+b[1])/2,b[0]+s*2,b[1]);c.lineTo(i1[0],i1[1]);c.quadraticCurveTo(i1[0]+s*6,-30,i2[0],i2[1]);c.closePath();c.fill();}}
  // кудри Вадима
  if(P.hair==='curl'){c.save();c.beginPath();c.rect(-300,-300,600,300);c.clip();c.fillStyle=P.hc;c.beginPath();const H=[];for(let u=-1;u<=1.001;u+=.1)H.push(T(u,-70+Math.sin(u*3)*10+(1-Math.abs(u))*-8));
    const top=d3Pts(P,yw);c.beginPath();c.moveTo(H[0][0]-14,H[0][1]+30);for(const p of H)c.lineTo(p[0],p[1]);
    for(let i=top.R.length-1;i>=0;i--){const p=top.R[i];if(p[1]<-60)c.lineTo(p[0]+10,p[1]-8);}for(let i=0;i<top.L.length;i++){const p=top.L[i];if(p[1]<-60)c.lineTo(p[0]-10,p[1]-8);}c.closePath();c.fill();
    c.strokeStyle=mixc(P.hc,P.hs,.5);c.lineWidth=4;c.lineCap='round';for(const [u,y,r,a0] of [[-.6,-118,16,0],[-.2,-138,18,.6],[.25,-134,17,1.3],[.6,-112,15,2],[-.8,-88,12,-.5],[0,-104,14,.3]]){const p=T(u,y);c.beginPath();c.arc(p[0],p[1],r,a0,a0+2.2);c.stroke();}
    c.restore();}
  // брови
  for(const s of [-1,1]){const p0=T(s*.18,-44),p1=T(s*.72,-48-(s*br>0?0:0));const ang=br*.18*s;const f=Math.abs(Math.cos(yw+s*.4));
    c.save();c.translate((p0[0]+p1[0])/2,(p0[1]+p1[1])/2);c.rotate(ang);const L2=Math.abs(p1[0]-p0[0])/2+6;
    c.fillStyle=P.brow;c.beginPath();c.moveTo(-L2,(s<0?-1:1)*0+6);c.quadraticCurveTo(0,-10,L2,s<0?4:-2);c.lineTo(L2,s<0?11:6);c.quadraticCurveTo(0,0,-L2,14);c.closePath();c.fill();c.restore();}
  // глаза: миндаль, верхнее веко прикрывает радужку, без кукольных ресниц
  for(const s of [-1,1]){const p=T(s*.42,-8),f=Math.max(.3,Math.abs(Math.cos(yw+s*.45))),W=27*f,Hh=12,ex=p[0],ey=p[1];
    const al=()=>{c.beginPath();c.moveTo(ex-W,ey+2);c.quadraticCurveTo(ex-W*.1,ey-Hh*1.5,ex+W,ey);c.quadraticCurveTo(ex+W*.1,ey+Hh*1.1,ex-W,ey+2);c.closePath();};
    al();c.fillStyle='#efe6dc';c.fill();c.save();al();c.clip();
    const ix=ex+(lk*9+Math.sin(yw)*7)*f,iy=ey+2;c.fillStyle=P.eye;c.beginPath();c.arc(ix,iy,12,0,TAU);c.fill();c.fillStyle='#0f0a08';c.beginPath();c.arc(ix,iy,5.5,0,TAU);c.fill();
    c.fillStyle='rgba(255,255,255,.9)';c.beginPath();c.arc(ix-3,iy-4,2.8,0,TAU);c.fill();
    c.fillStyle=(s===ky)?P.sk:mixc(P.sk,P.sd,.6);c.fillRect(ex-W-4,ey-Hh*2,W*2+8,lp(Hh*2*.5+Hh*1.6*lid,Hh*3.2,bl));
    c.fillStyle='rgba(0,0,0,.18)';c.fillRect(ex-W-4,ey-Hh*2+lp(Hh*2*.5+Hh*1.6*lid,Hh*3.2,bl),W*2+8,5);c.restore();
    const ly=lp(Hh*1.6*lid*.6,Hh*1.4,bl);c.strokeStyle='#1c130f';c.lineWidth=5;c.lineCap='round';c.beginPath();c.moveTo(ex-W,ey+2);c.quadraticCurveTo(ex-W*.1,ey-Hh*1.5+ly,ex+W,ey);c.stroke();
    c.strokeStyle=rgba(P.dk,.55);c.lineWidth=2.5;c.beginPath();c.moveTo(ex-W*.9,ey-Hh*1.9+ly*.5);c.quadraticCurveTo(ex,ey-Hh*2.5+ly*.4,ex+W*.9,ey-Hh*1.8+ly*.5);c.stroke();}
  // нос: переносица, кончик выходит вперёд (при повороте — за линию щеки), тень с дальней стороны
  const nb=T(0,-28,6),nt=T(0,58,34),nl=T(-.2,64,8),nr=T(.2,64,8),sd=-ky;
  const nS=sd<0?nl:nr,nN=sd<0?nr:nl;
  c.fillStyle=rgba(P.dk,.72);c.beginPath();c.moveTo(nb[0],nb[1]);c.quadraticCurveTo(nt[0]+sd*4,(nb[1]+nt[1])/2,nt[0]+sd*2,nt[1]);c.quadraticCurveTo(nt[0]+sd*10,nt[1]+12,nS[0],nS[1]);
  c.quadraticCurveTo((nS[0]+nt[0])/2,nt[1]-8,nb[0]+sd*14,nb[1]+30);c.closePath();c.fill();
  c.fillStyle=rgba(P.dk,.85);c.beginPath();c.moveTo(nl[0],nl[1]);c.quadraticCurveTo(nt[0],nt[1]+16,nr[0],nr[1]);c.quadraticCurveTo(nt[0],nt[1]+8,nl[0],nl[1]);c.fill();
  for(const q of [nl,nr]){c.fillStyle=rgba(P.dk,.9);c.beginPath();c.ellipse(q[0]+(q===nN?0:0),q[1]-2,7,4.5,0,0,TAU);c.fill();}
  c.fillStyle='rgba(255,236,220,.55)';c.beginPath();c.ellipse(nt[0]-sd*6,nt[1]-6,6,7,0,0,TAU);c.fill();
  // носогубки и усы
  if(P.old)for(const s of [-1,1]){const a=T(s*.28,50),b=T(s*.42,104);c.strokeStyle=rgba(P.dk,.6);c.lineWidth=3.5;c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(a[0]+s*12,(a[1]+b[1])/2,b[0],b[1]);c.stroke();}
  if(P.mous){const a=T(-.36,84),b=T(.36,84),m=T(0,74);c.fillStyle=P.mous;c.beginPath();c.moveTo(a[0],a[1]+4);c.quadraticCurveTo(m[0],m[1]-10,b[0],b[1]+4);c.quadraticCurveTo(m[0],m[1]+8,a[0],a[1]+4);c.fill();}
  // рот
  const ml=T(-.3,96),mr=T(.3,96),mc=T(0,96,4),sm=M.smile||0,op=M.open||0;
  c.fillStyle=mixc(P.dk,'#6a2622',.4);c.beginPath();c.moveTo(ml[0],ml[1]-sm*6);c.quadraticCurveTo(mc[0],mc[1]-7+sm*3,mr[0],mr[1]-sm*6+(sm>0?0:0));c.quadraticCurveTo(mc[0],mc[1]+3+op*16,ml[0],ml[1]-sm*6);c.fill();
  c.fillStyle=rgba(P.dk,.28);c.beginPath();c.ellipse(mc[0],mc[1]+16+op*10,20,6,0,0,TAU);c.fill();
  c.fillStyle='rgba(255,220,200,.18)';c.beginPath();c.ellipse(mc[0]-ky*-4,mc[1]+12+op*10,10,3.5,0,0,TAU);c.fill();
  // подбородок, брыли шефа, морщины
  const ch=T(0,128,6);c.fillStyle=rgba(P.dk,.25);c.beginPath();c.ellipse(ch[0],ch[1],30,9,0,0,TAU);c.fill();
  if(P.jowl)for(const s of [-1,1]){const p=T(s*.7,112);c.strokeStyle=rgba(P.dk,.45);c.lineWidth=3;c.beginPath();c.arc(p[0],p[1]-20,24,s<0?1.6:0.3,s<0?2.8:1.6);c.stroke();}
  if(P.old){c.strokeStyle=rgba(P.dk,.5);c.lineWidth=3;for(const y of [-92,-80]){const a=T(-.4,y),b=T(.4,y),m=T(0,y-6);c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(m[0],m[1],b[0],b[1]);c.stroke();}}
  // очки
  if(P.glasses){c.strokeStyle='#241e1b';c.lineWidth=5;for(const s of [-1,1]){const p=T(s*.42,-8),f=Math.max(.35,Math.abs(Math.cos(yw+s*.45)));RR(c,p[0]-38*f,p[1]-24,76*f,46,12*f);c.stroke();
      c.fillStyle='rgba(255,255,255,.14)';c.beginPath();c.moveTo(p[0]-30*f,p[1]-20);c.lineTo(p[0]-12*f,p[1]-20);c.lineTo(p[0]-30*f,p[1]+14);c.closePath();c.fill();}
    const a=T(-.18,-14),b=T(.18,-14);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();}
}

// человек: тело из dyn2 (то же), голова повёрнута; шея под голову
function d3Person(c,who,x,y,s,o,full){const P=D3[who];c.save();c.translate(x,y);c.scale(s,s);
  if(full){c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(0,1575,220,30,0,0,TAU);c.fill();}
  const PB=Object.assign({},P,{nw:66*P.fw});d2Body(c,PB,Object.assign({v:'A'},o),full);
  c.save();c.translate(Math.sin(o.yaw||0)*8,0);c.rotate(o.tilt||0);d3Head(c,P,o);c.restore();c.restore();}

// размытый передний план
let D3B=null;function d3Fore(c,fn,blur){if(!D3B){const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;D3B=cv.getContext('2d');}const b=D3B;b.save();b.setTransform(1,0,0,1,0,0);b.clearRect(0,0,1080,1920);fn(b);b.restore();c.save();reset(c);c.filter=`blur(${blur}px)`;c.drawImage(b.canvas,0,0);c.filter='none';c.restore();}
function d3Glass(g,x,y,s,liq){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='rgba(230,240,250,.22)';RR(g,-90,-160,180,250,16);g.fill();
  g.fillStyle=liq;RR(g,-84,-40,168,120,12);g.fill();g.fillStyle='rgba(255,240,200,.5)';g.fillRect(-84,-40,168,10);
  g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=6;RR(g,-90,-160,180,250,16);g.stroke();g.fillStyle='rgba(255,255,255,.45)';g.fillRect(-64,-140,16,200);g.restore();}
function d3Flute(g,x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='rgba(255,226,140,.6)';g.beginPath();g.moveTo(-40,-240);g.lineTo(40,-240);g.lineTo(26,40);g.lineTo(-26,40);g.closePath();g.fill();
  g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=5;g.stroke();g.fillStyle='rgba(255,255,255,.6)';for(let i=0;i<14;i++)g.fillRect(-20+H1(i)*40,-200+H1(i+9)*220,5,5);
  g.fillStyle='rgba(230,240,250,.5)';g.fillRect(-5,40,10,180);g.beginPath();g.ellipse(0,224,70,14,0,0,TAU);g.fill();g.restore();}

const D3S=[
  {who:'misha',bg:d2Club,x:470,y:900,s:2.15,o:{yaw:.42,tilt:-.04,key:1,lc:'#ff5ab0',rim:'#ff7ac8',rs:-1,look:-.5,brow:-.5,mouth:{smile:.7},lid:.35},
   fore:g=>d3Flute(g,900,1720,1.6),word:[['ТРИДЦАТЬ',0],['ДНЕЙ',1]],loc:'ВИП · КЛУБ',ch:'01 / 05 · ДНО'},
  {who:'chief',bg:d2Office,x:600,y:880,s:2.1,o:{yaw:-.36,tilt:.05,key:1,lc:'#ffa24a',rim:'#ffc27a',rs:-1,look:.6,brow:-1,lid:.55},
   fore:g=>{g.fillStyle='#f3ece0';g.save();g.translate(260,1760);g.rotate(-.12);g.fillRect(-260,-160,520,340);g.fillStyle='#b9ae9e';for(let i=0;i<6;i++)g.fillRect(-200,-110+i*40,i%3==2?220:400,12);g.restore();},
   word:[['ПОДПИШИ',1]],loc:'КАБИНЕТ ШЕФА',ch:'02 / 05 · СДЕЛКА'},
  {who:'vadim',bg:d2Bar,x:560,y:900,s:2.1,o:{yaw:.3,tilt:.06,key:-1,lc:'#ffb24a',rim:'#5fdcff',rs:1,look:-.4,brow:.3,mouth:{smile:1,open:.2},lid:.25},
   fore:g=>d3Glass(g,250,1640,1.9,'rgba(217,139,43,.85)'),word:[['ЗА',0],['ТЕБЯ',1]],loc:'БАР · НОЧЬ',ch:'03 / 05 · ДРУГ'},
];
CLIP.draw=(c,t)=>{reset(c);const i=Math.min(3,Math.floor(t/2)),lt=t-i*2;const bl=Math.max(0,1-Math.abs(lt-1.4)/.08);
  if(i<3){const S=D3S[i];S.bg(c,t);const z=lp(1,1.03,lt/2);
    d3Person(c,S.who,S.x,S.y,S.s*z,Object.assign({blink:bl},S.o),false);
    d3Fore(c,S.fore,14);
    dyDust(c,t,22,S.o.rim,3+i,.6);dyFin(c,t,['','','',0]);
    dyHud(c,t,S.loc,'2012',S.ch,.2+i*.2,'00:0'+i+':'+String(10+Math.floor(t)).padStart(2,'0'));
    dySub(c,S.word.map(([w,a])=>({t:w,on:true,acc:a})),{y:1450,s:104});
  }else{d2Roof(c,t);
    const o=(k,ex)=>Object.assign({rim:'#ffd9a0',rs:-k,key:k,lc:'#ff9a4a',blink:bl},ex);
    d3Person(c,'chief',255,760,.6,o(-1,{yaw:.35,brow:-1,lid:.5,look:.4}),true);
    d3Person(c,'vadim',825,745,.6,o(1,{yaw:-.35,mouth:{smile:.9},look:-.4,pose:{arms:'glass',gl:-1}}),true);
    d3Person(c,'misha',540,710,.64,o(1,{yaw:.1,mouth:{smile:.6},pose:{arms:'pocket'}}),true);
    d3Fore(c,g=>{g.fillStyle='#1a0a14';g.fillRect(0,1760,1080,40);for(let x=20;x<1080;x+=90)g.fillRect(x,1640,16,140);g.fillRect(0,1630,1080,22);},10);
    dyDust(c,t,30,'#ffd9a0',11,.7);dyFin(c,t,['','','',0]);dyHud(c,t,'МОСКВА-СИТИ · ЗАКАТ','2012','01 / 05 · ВСЕ ХОТЯТ',.15,'00:00:42');
    dySub(c,[{t:'ВСЕ',on:true},{t:'ХОТЯТ',on:true,acc:1}],{y:260,s:104});}
  grain(c,0,.045);};
