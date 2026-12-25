// Проба людей «как Алиби» (11.12; Андрей: «пробуй… лица nightB от 28.11 и какие ты ещё предлагал»).
// Та же сцена, что вип nightB в главе 01 v3 (Миша говорит, Вадим поднимает стакан), но люди — плоские «иконки», как в ролике
// «Алиби» (@ruybenshtern): лицо — овал одного тона + одна тень-пятно, глаза — маленькие миндали с точкой, брови-чёрточки,
// нос — короткая тень, рот — линия; без чёрного контура. Свет и глубина — от места: тёплый конус, размытая бутылка спереди, боке.
//   кадр:   node render.mjs alb - <папка> shots 1,4.5
//   ролик:  N=186 NW=4 node render.mjs alb - out.mp4   (0–3,1 с Миша, 3,1–6,2 с Вадим)
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const ac=(v,a,b)=>v<a?a:v>b?b:v,aio=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,arp=(t,a,b)=>ac((t-a)/(b-a),0,1),alp=(a,b,k)=>a+(b-a)*k;
const MI={skin:'#c99573',skinSh:'#a2715a',skinDk:'#7d5143',shirt:'#e9e4dc',shirtSh:'#b9b2aa',jk:null,hair:null,bald:1,stub:'#5a4038',brow:'#3a2a24'};
const VA={skin:'#d8a988',skinSh:'#b07f68',skinDk:'#86594a',shirt:'#8aa4c4',shirtSh:'#647e9e',jk:'#232838',jkSh:'#171b27',hair:'#c9a66a',hairSh:'#9c7d4a',tie:'#2c3247',brow:'#8a6a40'};

function ael(c,x,y,rx,ry,col,a){c.beginPath();c.ellipse(x,y,rx,ry,a||0,0,TAU);c.fillStyle=col;c.fill();}
function apath(c,pts,col){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++){const p=pts[i];if(p.length===4)c.quadraticCurveTo(p[0],p[1],p[2],p[3]);else c.lineTo(p[0],p[1]);}c.closePath();c.fillStyle=col;c.fill();}

// человек по грудь, начало координат — подбородок; R — полуширина головы
// o: talk 0..1 (рот), blink, look (-1..1), smile, lean, armUp (0..1 — рука с жестом / стаканом)
function aPerson(c,P,o,R){
  const lean=o.lean||0;
  c.save();c.rotate(lean*.05);
  // плечи и корпус
  const sw=R*2.9;
  if(P.jk){
    apath(c,[[-sw,R*3.6],[-sw*.98,R*1.55,-sw*.55,R*1.0],[-R*.55,R*.6],[R*.55,R*.6],[sw*.55,R*1.0,sw*.98,R*1.55],[sw,R*3.6]],P.jk);
    // тень на пиджаке от света слева
    apath(c,[[sw*.15,R*3.6],[sw*.2,R*1.2],[sw*.55,R*1.0,sw*.98,R*1.55],[sw,R*3.6]],P.jkSh);
    // рубашка и галстук в вырезе
    apath(c,[[-R*.55,R*.6],[R*.55,R*.6],[R*.1,R*2.3],[-R*.1,R*2.3]],P.shirt);
    apath(c,[[-R*.16,R*.75],[R*.16,R*.75],[R*.22,R*2.0],[0,R*2.25],[-R*.22,R*2.0]],P.tie);
    // лацканы
    apath(c,[[-R*.55,R*.6],[-R*.05,R*2.3],[-R*.9,R*1.4]],P.jkSh);apath(c,[[R*.55,R*.6],[R*.05,R*2.3],[R*.9,R*1.4]],'#0f121b');
  }else{
    apath(c,[[-sw,R*3.6],[-sw*.98,R*1.55,-sw*.55,R*1.0],[-R*.6,R*.55],[R*.6,R*.55],[sw*.55,R*1.0,sw*.98,R*1.55],[sw,R*3.6]],P.shirt);
    apath(c,[[sw*.1,R*3.6],[sw*.18,R*1.2],[sw*.55,R*1.0,sw*.98,R*1.55],[sw,R*3.6]],P.shirtSh);
    // расстёгнутый ворот — кожа
    apath(c,[[-R*.48,R*.55],[R*.48,R*.55],[0,R*1.45]],P.skin);apath(c,[[R*.05,R*.55],[R*.48,R*.55],[0,R*1.45]],P.skinSh);
    c.strokeStyle=P.shirtSh;c.lineWidth=R*.05;c.beginPath();c.moveTo(-R*.5,R*.52);c.lineTo(-R*.05,R*1.5);c.moveTo(R*.5,R*.52);c.lineTo(R*.05,R*1.5);c.stroke();
  }
  // шея
  apath(c,[[-R*.42,-R*.1],[R*.42,-R*.1],[R*.46,R*.62],[-R*.46,R*.62]],P.skin);
  apath(c,[[-R*.42,R*.05],[R*.42,R*.05],[R*.44,R*.35],[-R*.44,R*.35]],P.skinSh);
  // голова: овал, тень-пятно справа
  const hy=-R*1.18,hry=R*1.28;
  ael(c,-R*1.0,hy+R*.05,R*.2,R*.3,P.skinSh);ael(c,R*1.0,hy+R*.05,R*.2,R*.3,P.skinDk);
  ael(c,0,hy,R,hry,P.skin);
  c.save();c.beginPath();c.ellipse(0,hy,R,hry,0,0,TAU);c.clip();
  apath(c,[[R*.28,hy-hry],[R*.4,hy-R*.3,R*.1,hy+R*.2],[R*.32,hy+hry],[R*1.2,hy+hry],[R*1.2,hy-hry]],P.skinSh);
  if(P.stub){c.globalAlpha=.32;apath(c,[[-R,hy+R*.25],[-R*.4,hy+R*.55,0,hy+R*.5],[R*.4,hy+R*.55,R,hy+R*.25],[R,hy+hry],[-R,hy+hry]],P.stub);c.globalAlpha=1;}
  if(P.bald){c.globalAlpha=.22;ael(c,-R*.3,hy-R*.85,R*.42,R*.16,'#fff2e2',-.2);c.globalAlpha=1;}
  c.restore();
  // волосы (Вадим — светлый зачёс)
  if(P.hair){apath(c,[[-R*1.04,hy-R*.1],[-R*1.1,hy-hry*1.08,R*.1,hy-hry*1.12],[R*1.1,hy-hry*.95,R*1.04,hy-R*.15],[R*.85,hy-R*.6],[R*.1,hy-R*.95,-R*.6,hy-R*.62],[-R*.85,hy-R*.2]],P.hair);
    apath(c,[[R*.3,hy-hry*1.08],[R*1.1,hy-hry*.95,R*1.04,hy-R*.15],[R*.85,hy-R*.6],[R*.5,hy-R*.9]],P.hairSh);}
  // черты
  const lk=(o.look||0)*R*.06,ey=hy-R*.02,ex=R*.38,eo=o.blink?.05:1,sm=o.smile||0;
  for(const k of [-1,1]){
    const bx=k*ex;
    c.fillStyle=P.brow;c.save();c.translate(bx,ey-R*.32-(k<0?0:R*.02)+sm*R*.04);c.rotate(k*-.08);c.fillRect(-R*.2,-R*.04,R*.4,R*.08);c.restore();
    if(eo<.5){c.strokeStyle=P.skinDk;c.lineWidth=R*.04;c.beginPath();c.moveTo(bx-R*.15,ey);c.lineTo(bx+R*.15,ey);c.stroke();continue;}
    c.save();c.beginPath();c.ellipse(bx,ey,R*.17,R*.1*(1-sm*.3),0,0,TAU);c.fillStyle='#ece4da';c.fill();c.clip();
    ael(c,bx+lk,ey+R*.01,R*.075,R*.075,'#2a1f1c');c.restore();
    // верхнее веко — короткая тень
    c.fillStyle=P.skinSh;c.fillRect(bx-R*.18,ey-R*.13,R*.36,R*.045);
  }
  // нос — тень и кончик
  apath(c,[[R*.02,ey+R*.05],[R*.12,ey+R*.38],[-R*.06,ey+R*.44],[-R*.12,ey+R*.4]],P.skinSh);
  // рот
  const my=hy+R*.66,mo=(o.talk||0)*R*.12;
  if(mo>.01){ael(c,R*.02,my,R*.2,mo,'#4a2622');ael(c,R*.02,my-mo*.6,R*.16,mo*.3,'#e9e0d6');}
  else{c.strokeStyle=P.skinDk;c.lineWidth=R*.05;c.lineCap='round';c.beginPath();c.moveTo(-R*.2,my-sm*R*.04);c.quadraticCurveTo(R*.02,my+sm*R*.08,R*.24,my-sm*R*.06);c.stroke();}
  c.restore();
}
// рука-«варежка» с рукавом: от плеча к кисти; up 0..1
function aArm(c,P,R,side,up,glass){
  const sx=side*R*2.3,sy=R*1.6,ex=side*R*2.1,ey=R*3.3,hx=alp(side*R*1.0,side*R*.8,up),hy=alp(R*3.5,R*1.1,up);
  c.lineCap='round';c.lineJoin='round';
  c.strokeStyle=P.jk||P.shirt;c.lineWidth=R*.95;c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(ex,ey,hx,hy+R*.2);c.stroke();
  c.strokeStyle=P.jk?P.jkSh:P.shirtSh;c.lineWidth=R*.35;c.beginPath();c.moveTo(sx+side*R*.15,sy+R*.2);c.quadraticCurveTo(ex+side*R*.2,ey,hx+side*R*.15,hy+R*.25);c.stroke();
  ael(c,hx,hy,R*.36,R*.42,P.skin);ael(c,hx+side*R*.12,hy+R*.06,R*.2,R*.3,P.skinSh);
  if(glass){const gx=hx-side*R*.1,gy=hy-R*.25,gw=R*.38,gh=R*.62;
    c.fillStyle='rgba(150,95,40,.85)';c.fillRect(gx-gw,gy-gh*.2,gw*2,gh*.8);
    c.fillStyle='rgba(210,230,245,.35)';c.fillRect(gx-gw,gy-gh,gw*2,gh*1.6);c.fillStyle='rgba(255,255,255,.7)';c.fillRect(gx-gw*.75,gy-gh*.9,gw*.18,gh*1.3);
    ael(c,hx,hy+R*.08,R*.3,R*.22,P.skin);}
}
// сцена: тёмный бар, стёганая стена, тёплый конус, круглая лампа, стеклянный стол
let ABG=null;
function aBack(){if(ABG)return ABG;const g=mk(1200,2100),c=g.getContext('2d');
  c.fillStyle='#1b1d26';c.fillRect(0,0,1200,2100);
  for(let y=-60;y<1500;y+=120)for(let x=-60;x<1300;x+=120){const xx=x+((y/120)%2?60:0);c.fillStyle='#262a37';c.beginPath();c.ellipse(xx,y,52,52,Math.PI/4,0,TAU);c.fill();c.fillStyle='#2e3342';c.beginPath();c.ellipse(xx-12,y-12,26,26,0,0,TAU);c.fill();}
  c.fillStyle='rgba(255,215,150,.9)';c.beginPath();c.arc(600,520,110,0,TAU);c.fill();
  c.fillStyle=rg(c,600,520,100,600,520,420,[[0,'rgba(255,200,130,.45)'],[1,'rgba(255,200,130,0)']]);c.fillRect(0,0,1200,1200);
  c.fillStyle=lg(c,0,0,0,2100,[[0,'rgba(10,10,16,.0)'],[.55,'rgba(10,10,16,.15)'],[1,'rgba(10,10,16,.7)']]);c.fillRect(0,0,1200,2100);
  c.filter='blur(14px)';c.drawImage(g,0,0);c.filter='none';
  ABG=g;return g;}
let ABOT=null;
function aBottle(){if(ABOT)return ABOT;const g=mk(420,1100),c=g.getContext('2d');c.filter='blur(16px)';
  c.fillStyle='#1d3a2a';c.beginPath();c.moveTo(150,1100);c.lineTo(150,420);c.quadraticCurveTo(150,330,190,300);c.lineTo(190,120);c.lineTo(250,120);c.lineTo(250,300);c.quadraticCurveTo(290,330,290,420);c.lineTo(290,1100);c.fill();
  c.fillStyle='rgba(255,220,160,.55)';c.fillRect(170,430,22,500);c.fillStyle='#c9b27a';c.fillRect(150,600,140,180);c.filter='none';ABOT=g;return g;}
function aTable(c,y){c.fillStyle='#22313b';c.fillRect(-100,y,1300,900);c.fillStyle=lg(c,0,y,0,y+260,[[0,'rgba(200,225,245,.35)'],[1,'rgba(200,225,245,0)']]);c.fillRect(-100,y,1300,260);
  c.fillStyle='#8fa3b4';c.fillRect(-100,y-8,1300,10);}
function aBokeh(c,t){const R=rng(11);for(let i=0;i<14;i++){const x=R()*1080,y=200+R()*900,r=18+R()*40;c.fillStyle=`rgba(255,${190+R()*50|0},140,${.06+.06*Math.sin(t*1.5+i)})`;c.beginPath();c.arc(x+Math.sin(t*.3+i)*8,y,r,0,TAU);c.fill();}}
function aSub(c,a,b){c.font='900 76px Rub';c.textAlign='center';c.lineJoin='round';c.lineWidth=12;c.strokeStyle='rgba(8,8,12,.85)';
  c.strokeText(a,540,1360);c.fillStyle='#fff';c.fillText(a,540,1360);if(b){c.strokeText(b,540,1450);c.fillStyle='#ffb447';c.fillText(b,540,1450);}}
function talkAt(t,ranges){for(const [a,b] of ranges)if(t>a&&t<b)return .5+.5*Math.sin((t-a)*22)*Math.sin((t-a)*7);return 0;}
function aHud(c,t,txt){c.font='700 26px Unb';c.textAlign='left';c.fillStyle='#ff5a4f';c.beginPath();c.arc(40,58,7,0,TAU);c.fill();c.fillStyle='rgba(255,255,255,.85)';c.fillText(txt,58,67);c.textAlign='right';c.fillText('2012',1040,67);}

CLIP.draw=function(c,t){
  const shot=t<3.1?0:1,u=shot?arp(t,3.1,6.2):arp(t,0,3.1),z=1+.07*aio(u);
  c.fillStyle='#111';c.fillRect(0,0,1080,1920);
  // общий кадр сцены: два человека за столом; камера целится в говорящего
  const fx=shot?alp(720,740,u):alp(400,380,u);
  c.save();c.translate(540,960);c.scale(z*1.08,z*1.08);c.translate(-fx,-860);
  c.drawImage(aBack(),-60+(fx-540)*.25,-80);
  aBokeh(c,t);
  // Миша слева
  const mt=talkAt(t,[[.25,1.4],[1.6,2.9]]),mGest=shot?0:aio(arp(t,1.0,1.5))*(1-aio(arp(t,2.4,2.9)));
  const drawM=()=>{c.save();c.translate(330,930);aArm(c,MI,150,-1,0);aPerson(c,MI,{talk:mt,blink:Math.abs(t-2.2)<.07,look:.6,lean:.2+Math.sin(t*2)*.1},150);aArm(c,MI,150,1,mGest*.75);c.restore();};
  // Вадим справа, поднимает стакан
  const vUp=shot?aio(arp(t,3.9,4.8)):0,vt=talkAt(t,[[5.0,5.9]]);
  const drawV=()=>{c.save();c.translate(790,960);aArm(c,VA,140,-1,0);aPerson(c,VA,{talk:vt,blink:Math.abs(t-4.1)<.07||Math.abs(t-1.3)<.07,look:shot?-.4:-.8,smile:shot?.6*aio(arp(t,4.6,5.2)):.2,lean:-.15},140);aArm(c,VA,140,1,vUp,true);c.restore();};
  // кто не в фокусе — размыт
  const blurOther=(fn,b)=>{if(b<.5){fn();return;}const g=mk(1080,1920),x=g.getContext('2d');x.setTransform(c.getTransform());fn.call(null,x);};
  // рисуем фокусного резко, второго — с размытием через отдельный слой
  const L=mk(1080,1920),lx=L.getContext('2d');lx.setTransform(c.getTransform());
  const oc=c;
  if(shot===0){{const cc=lx;const save=c;c=cc;drawV();c=save;} }
  else{{const cc=lx;const save=c;c=cc;drawM();c=save;}}
  c.save();c.setTransform(1,0,0,1,0,0);c.filter='blur(7px)';c.globalAlpha=.9;c.drawImage(L,0,0);c.filter='none';c.globalAlpha=1;c.restore();
  if(shot===0)drawM();else drawV();
  aTable(c,1420);
  c.restore();
  // передний план — размытая бутылка, едет медленнее камеры
  c.drawImage(aBottle(),shot?-140+u*30:800-u*30,1020);
  // виньетка
  c.fillStyle=rg(c,540,900,300,540,960,1250,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.6)']]);c.fillRect(0,0,1080,1920);
  aHud(c,t,shot?'23:58 · КЛУБ, ВИП':'23:40 · КЛУБ, ВИП');
  if(shot===0)aSub(c,t<1.5?'ДРУГ МИША ХОЧЕТ':'ДО ОТКРЫТИЯ ЕГО',t<1.5?'':'КЛУБА');else aSub(c,t<4.6?'ЛУЧШИЙ ДРУГ':'ХОЧЕТ ТОГО ЖЕ',t<4.6?'ВАДИМ':'');
};
