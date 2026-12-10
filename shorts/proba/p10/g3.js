// Проба «3 гота» (09.12; Андрей: «я тебе кидал про 3 гота в стиле — это ты можешь Юлю сделать?»):
// стиль роликов @manevrit21 — плоская кукла-вырезка во весь рост: тонкий тёмный контур, плоские цвета,
// крупные глаза с ресницами, румянец, руки и ноги на шарнирах, крупный план — та же кукла, камера ближе.
//   ролик 6,5 с:  N=195 node render.mjs g3 - out.mp4
//   лист:         node render.mjs g3 sheet <папка> shots 0
const STY=Q.get('style');
CLIP.fonts=['900 60px Rub','800 60px Unb'];
CLIP.init=async()=>{};
const LN='#2a1c1b';
const cl=(v,a,b)=>v<a?a:v>b?b:v,ez=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,ramp=(t,a,b)=>cl((t-a)/(b-a),0,1);
function rnd(s){let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);}

const YU={kind:'yu',skin:'#f3cfb6',skinSh:'#e0ae95',nose:'#b9735f',hair:'#221818',hairHi:'#47332f',lip:'#c95a66',iris:'#5b3420',
  coat:'#6b7046',coatSh:'#575b37',fur:'#e6d6b4',furSh:'#c7b08a',top:'#1e1d24',topHi:'#c4384b',jeans:'#3d4e6d',jeansSh:'#31405b',shoe:'#f2eee7',sole:'#b8b0a3',
  sh:9.6,lash:1,blush:.36,eye:1.2};
const MX={kind:'mx',skin:'#efcab0',skinSh:'#d9a88f',nose:'#ad6c58',hair:'#2a2220',hairHi:'#4d3f3a',lip:'#b9666a',iris:'#4f6f8c',
  suit:'#3f4656',suitSh:'#333a48',shirt:'#f3f1ec',tie:'#7a1f2b',shoe:'#1c1b1f',sole:'#3a383d',
  sh:11.6,lash:0,blush:0,eye:.95};

// ---------- примитивы (в единицах куклы, рост 100) ----------
function path(c,pts,close){c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)c.lineTo(pts[i][0],pts[i][1]);if(close!==false)c.closePath();}
function fs(c,fill,lw){c.fillStyle=fill;c.fill();if(lw){c.lineWidth=lw;c.strokeStyle=LN;c.stroke();}}
function smooth(c,pts,close){// замкнутая сглаженная кривая через точки (Катмулл–Ром)
  const n=pts.length,P=i=>pts[(i+n)%n];c.beginPath();c.moveTo(P(0)[0],P(0)[1]);
  const m=close===false?n-1:n;
  for(let i=0;i<m;i++){const p0=close===false?pts[Math.max(i-1,0)]:P(i-1),p1=P(i),p2=close===false?pts[Math.min(i+1,n-1)]:P(i+1),p3=close===false?pts[Math.min(i+2,n-1)]:P(i+2);
    c.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1]);}
  if(close!==false)c.closePath();}
function limb(c,pts,ws,fill,lw){// конечность: контур — толстая линия цветом контура, потом заливка
  c.lineCap='round';c.lineJoin='round';
  for(const pass of [0,1]){for(let i=0;i<pts.length-1;i++){c.beginPath();c.moveTo(pts[i][0],pts[i][1]);c.lineTo(pts[i+1][0],pts[i+1][1]);
    c.lineWidth=ws[i]+(pass?0:2*lw);c.strokeStyle=pass?fill:LN;c.stroke();}}}
const dirA=(a,sx)=>[sx*Math.sin(a*DEG),Math.cos(a*DEG)];

// ---------- рука: плечо → локоть → кисть, углы от «вниз», плюс — от тела ----------
function arm(c,P,S,sx,a1,a2,col,lw){
  const sh=[sx*(P.kind==='mx'?11.4:9.4),-73.2+S.br],L1=14,L2=13;
  const d1=dirA(a1,sx),el=[sh[0]+d1[0]*L1,sh[1]+d1[1]*L1],d2=dirA(a1+a2,sx),wr=[el[0]+d2[0]*L2,el[1]+d2[1]*L2];
  limb(c,[sh,el,wr],[P.kind==='mx'?4.6:4.0,P.kind==='mx'?4.0:3.4],col,lw);
  // манжета
  c.save();c.translate(wr[0],wr[1]);c.rotate(Math.atan2(d2[1],d2[0])-Math.PI/2);
  if(P.kind==='mx'){rr(c,-1.9,-1.1,3.8,1.4,.5);fs(c,P.shirt,lw*.8);}
  else{rr(c,-2.0,-1.5,4.0,1.6,.7);fs(c,P.coatSh,lw*.8);}
  // кисть-варежка с большим пальцем (как в референсе — простая)
  c.beginPath();c.moveTo(-1.35,0);c.bezierCurveTo(-1.6,1.6,-1.3,3.6,0,3.9);c.bezierCurveTo(1.3,3.6,1.6,1.6,1.35,0);c.closePath();fs(c,P.skin,lw*.8);
  c.beginPath();const tx=sx>0?1:-1;c.ellipse(1.15*tx*-1,1.0,.55,1.05,tx*-.5,0,TAU);fs(c,P.skin,lw*.7);
  c.restore();
  return {sh,el,wr,dir:d2};
}

// ---------- кукла ----------
function doll(c,x,y,s,P,S){
  S=Object.assign({blink:0,mouth:0,brow:0,smile:0,tongue:0,look:0,sway:0,br:0,armL:[8,4],armR:[8,4],bucket:null,hold:null},S||{});
  c.save();c.translate(x,y);c.scale(s,s);c.lineJoin='round';c.lineCap='round';
  const lw=Math.max(.24,2.7/s),mx=P.kind==='mx';
  const hb=S.br*.6;// голова чуть идёт с дыханием
  // --- волосы сзади ---
  if(!mx){const sw=S.sway;c.save();c.translate(0,hb);
    smooth(c,[[-6.6,-97],[-9.6,-89],[-10.4,-77],[-10.6,-66],[-9.4+sw,-58.5],[-4,-60.4+sw*.4],[0,-61],[4,-60.4-sw*.4],[9.4+sw,-58.5],[10.6,-66],[10.4,-77],[9.6,-89],[6.6,-97],[0,-99.8]]);
    fs(c,P.hair,lw);c.restore();}
  // --- капюшон с мехом / воротник ---
  if(!mx){c.save();c.translate(0,S.br);fur(c,P,lw);c.restore();}
  if(!S.noLegs){
  // --- ноги ---
  const LGc=mx?P.suit:P.jeans,LGs=mx?P.suitSh:P.jeansSh;
  for(const sx of [-1,1]){limb(c,[[sx*3.9,-47],[sx*3.5,-24],[sx*3.3,-3.2]],[mx?7.4:6.6,mx?6.0:5.0],LGc,lw);}
  if(!mx){c.lineWidth=lw*.8;c.strokeStyle=LGs;for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*3.6,-25);c.lineTo(sx*3.3,-23.4);c.stroke();}}
  else{c.lineWidth=lw*.7;c.strokeStyle=LGs;for(const sx of [-1,1]){c.beginPath();c.moveTo(sx*3.7,-44);c.lineTo(sx*3.3,-4);c.stroke();}}
  // --- обувь ---
  for(const sx of [-1,1]){c.save();c.translate(sx*3.6,-1.6);
    c.beginPath();c.moveTo(-3.1,1.4);c.bezierCurveTo(-3.3,-1.6,-1.6,-2.9,0,-2.9);c.bezierCurveTo(1.6,-2.9,3.3,-1.6,3.1,1.4);c.closePath();fs(c,P.shoe,lw);
    c.beginPath();c.moveTo(-3.2,.6);c.lineTo(3.2,.6);c.lineWidth=lw*.8;c.strokeStyle=mx?'#55525a':P.sole;c.stroke();
    if(!mx){c.beginPath();c.moveTo(-1.1,-2.2);c.lineTo(1.1,-2.2);c.moveTo(-1.3,-1.3);c.lineTo(1.3,-1.3);c.lineWidth=lw*.6;c.strokeStyle='#c9c2b6';c.stroke();}
    c.restore();}
  }
  c.save();c.translate(0,S.br);
  // --- шея ---
  rr(c,-2.15,-81.5+hb,4.3,8,1);fs(c,P.skin,lw);
  c.save();rr(c,-2.15,-81.5+hb,4.3,8,1);c.clip();c.beginPath();c.ellipse(0,-80.4+hb,3,1.8,0,0,TAU);c.fillStyle=P.skinSh;c.fill();c.restore();
  // --- корпус ---
  if(mx)suit(c,P,lw);else coat(c,P,lw);
  // --- руки ---
  const aL=arm(c,P,S,-1,S.armL[0],S.armL[1],mx?P.suit:P.coat,lw);
  if(S.bucket)bucket(c,S,aL,lw);
  const aR=arm(c,P,S,1,S.armR[0],S.armR[1],mx?P.suit:P.coat,lw);
  if(S.bucketR){const tb=Object.assign({},S,{bucket:S.bucketR});bucket(c,tb,aR,lw);S.mouth3=tb.mouth3;}
  S.out={aL,aR};
  // --- голова ---
  if(!S.noHead){c.translate(0,hb);head(c,P,S,lw);}
  c.restore();c.restore();
  return S.out;
}

function fur(c,P,lw){// капюшон лежит на плечах: мех полукольцом за шеей
  const pts=[];for(let i=0;i<=22;i++){const a=Math.PI*(1.04-1.08*i/22);pts.push([Math.cos(a)*10.6,-76.2-Math.sin(a)*3.4]);}
  c.beginPath();c.moveTo(-11.2,-71.8);
  for(let i=0;i<pts.length;i++){const p=pts[i],q=pts[Math.min(i+1,pts.length-1)];c.quadraticCurveTo(p[0]+(p[0]-0)*.08,p[1]-1.2,(p[0]+q[0])/2,(p[1]+q[1])/2);}
  c.lineTo(11.2,-71.8);c.quadraticCurveTo(0,-73.4,-11.2,-71.8);c.closePath();fs(c,P.fur,lw);
  c.lineWidth=lw*.7;c.strokeStyle=P.furSh;for(let i=1;i<9;i++){const a=Math.PI*(1-i/9);c.beginPath();c.moveTo(Math.cos(a)*9.2,-75.6-Math.sin(a)*2.4);c.lineTo(Math.cos(a)*10.2,-76.6-Math.sin(a)*2.9);c.stroke();}
}

function coat(c,P,lw){
  // майка в вырезе
  path(c,[[-2.6,-75.6],[2.6,-75.6],[3.6,-40],[-3.6,-40]]);fs(c,P.top,lw);
  c.save();path(c,[[-2.6,-75.6],[2.6,-75.6],[3.6,-40],[-3.6,-40]]);c.clip();
  // принт на майке — красный круг со знаком
  c.beginPath();c.arc(0,-63,2.1,0,TAU);c.fillStyle=P.topHi;c.fill();c.lineWidth=lw*.7;c.strokeStyle='#f1e7d8';c.beginPath();c.moveTo(-1.2,-63);c.lineTo(1.2,-63);c.moveTo(0,-64.2);c.lineTo(0,-61.8);c.stroke();c.restore();
  for(const sx of [-1,1]){
    smooth(c,[[sx*2.2,-76.4],[sx*6,-76.2],[sx*10.4,-74.6],[sx*11.2,-70],[sx*11.4,-60],[sx*12.2,-47],[sx*12.7,-37.6],[sx*8,-36.9],[sx*3.9,-37.2],[sx*3.0,-56],[sx*2.6,-70]]);
    fs(c,P.coat,lw);
    c.save();smooth(c,[[sx*2.2,-76.4],[sx*6,-76.2],[sx*10.4,-74.6],[sx*11.2,-70],[sx*11.4,-60],[sx*12.2,-47],[sx*12.7,-37.6],[sx*8,-36.9],[sx*3.9,-37.2],[sx*3.0,-56],[sx*2.6,-70]]);c.clip();
    // тень у края полы и под мехом
    c.beginPath();c.ellipse(sx*11.6,-55,2.2,22,0,0,TAU);c.fillStyle=P.coatSh;c.fill();
    c.beginPath();c.ellipse(0,-74.2,12,1.8,0,0,TAU);c.fill();c.restore();
    // карман
    path(c,[[sx*5.4,-49.4],[sx*10.2,-49.8],[sx*10.4,-47.6],[sx*5.6,-47.2]]);fs(c,P.coatSh,lw*.8);
    // кулиска на талии
    c.beginPath();c.moveTo(sx*3.1,-56.2);c.lineTo(sx*11.6,-56.8);c.lineWidth=lw*.7;c.strokeStyle=P.coatSh;c.stroke();
    // молния
    c.beginPath();c.moveTo(sx*2.85,-74);c.lineTo(sx*3.85,-38);c.lineWidth=lw*.6;c.strokeStyle='#a6a07a';c.stroke();
  }
  // шнурок кулиски
  c.lineWidth=lw*.7;c.strokeStyle='#e9e1cf';c.beginPath();c.moveTo(-3.3,-56);c.quadraticCurveTo(-4,-52,-3.4,-50);c.moveTo(3.3,-56);c.quadraticCurveTo(4.1,-52.5,3.6,-50.4);c.stroke();
}

function suit(c,P,lw){
  path(c,[[-2.4,-76],[2.4,-76],[2.2,-55],[-2.2,-55]]);fs(c,P.shirt,lw);
  path(c,[[-.75,-74.4],[.75,-74.4],[1.05,-58],[0,-56.4],[-1.05,-58]]);fs(c,P.tie,lw*.8);
  path(c,[[-.9,-76],[.9,-76],[.7,-74.2],[-.7,-74.2]]);fs(c,P.tie,lw*.8);
  for(const sx of [-1,1]){
    smooth(c,[[sx*2.2,-77],[sx*7,-76.6],[sx*12.2,-74.6],[sx*12.8,-69],[sx*12.2,-58],[sx*11.6,-45],[sx*10.8,-41.6],[sx*.2,-41.4],[sx*.4,-56],[sx*2.0,-63],[sx*2.4,-70]]);
    fs(c,P.suit,lw);
    // лацкан
    path(c,[[sx*2.4,-76.6],[sx*4.6,-76.2],[sx*4.2,-71],[sx*5.4,-69.8],[sx*1.8,-60.4],[sx*1.9,-66]]);fs(c,P.suitSh,lw*.8);
    path(c,[[sx*7,-50.4],[sx*10.6,-50.6],[sx*10.6,-49.6],[sx*7,-49.4]]);fs(c,P.suitSh,lw*.6);
  }
  for(const yy of [-53,-46.5]){c.beginPath();c.arc(.9,yy,.42,0,TAU);fs(c,'#1f2230',lw*.5);}
}

function bucket(c,S,a,lw){// ведро с красной краской висит на кисти; rot — наклон (0 — висит)
  const B=S.bucket,hx=a.wr[0]+a.dir[0]*2.6,hy=a.wr[1]+a.dir[1]*2.6;
  c.save();c.translate(hx,hy);c.rotate((B.rot||0)*DEG);
  c.beginPath();c.moveTo(-3.6,4.4);c.quadraticCurveTo(0,-1.6,3.6,4.4);c.lineWidth=lw*1.1;c.strokeStyle='#5e646c';c.stroke();
  path(c,[[-3.8,4.2],[3.8,4.2],[3.1,11.4],[-3.1,11.4]]);fs(c,'#a7b0b8',lw);
  c.save();path(c,[[-3.8,4.2],[3.8,4.2],[3.1,11.4],[-3.1,11.4]]);c.clip();c.fillStyle='#8a939c';c.fillRect(1.6,3,3,10);c.restore();
  if(!B.empty){c.beginPath();c.ellipse(0,4.25,3.6,.75,0,0,TAU);fs(c,'#d42c2e',lw*.7);
    c.beginPath();c.moveTo(-2.4,4.6);c.quadraticCurveTo(-2.7,6.6,-2.2,7.3);c.quadraticCurveTo(-1.8,6.6,-1.9,4.6);c.fillStyle='#d42c2e';c.fill();}
  path(c,[[-3.9,4.2],[3.9,4.2],[3.9,4.9],[-3.9,4.9]]);fs(c,'#c3cad1',lw*.6);
  // точка «рта» ведра в мировых координатах сцены — для полёта краски
  const m=c.getTransform();S.mouth3={x:m.a*0+m.c*4.4+m.e,y:m.b*0+m.d*4.4+m.f};
  c.restore();
}

function head(c,P,S,lw){
  const mx=P.kind==='mx';
  // лицо
  c.beginPath();c.moveTo(0,-97.7);
  c.bezierCurveTo(4.2,-97.7,6.7,-94.2,6.75,-88.4);c.bezierCurveTo(6.8,-84.4,4.7,-80.8,1.9,-79.7);c.quadraticCurveTo(0,-79.1,-1.9,-79.7);
  c.bezierCurveTo(-4.7,-80.8,-6.8,-84.4,-6.75,-88.4);c.bezierCurveTo(-6.7,-94.2,-4.2,-97.7,0,-97.7);c.closePath();
  if(mx){c.save();c.scale(1.05,1);}
  fs(c,P.skin,lw);
  if(mx){// уши
    for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*6.9,-87.6,1.1,1.9,0,0,TAU);fs(c,P.skin,lw*.9);}
    c.beginPath();c.moveTo(0,-97.7);c.bezierCurveTo(4.2,-97.7,6.7,-94.2,6.75,-88.4);c.bezierCurveTo(6.8,-84.4,4.7,-80.8,1.9,-79.7);c.quadraticCurveTo(0,-79.1,-1.9,-79.7);c.bezierCurveTo(-4.7,-80.8,-6.8,-84.4,-6.75,-88.4);c.bezierCurveTo(-6.7,-94.2,-4.2,-97.7,0,-97.7);c.closePath();fs(c,P.skin,lw);
    // лёгкая щетина
    c.save();c.clip();c.beginPath();c.ellipse(0,-80.6,4.6,2.4,0,0,TAU);c.fillStyle='rgba(70,60,66,.08)';c.fill();c.restore();
  }
  // румянец
  if(P.blush){c.fillStyle=`rgba(236,118,120,${P.blush})`;for(const sx of [-1,1]){c.beginPath();c.ellipse(sx*4.35,-84.8,1.35,.72,0,0,TAU);c.fill();}}
  // глаза
  for(const sx of [-1,1])eye(c,P,S,sx,lw);
  // брови
  for(const sx of [-1,1]){const ex=sx*2.85,by=-90.6,bi=S.brow*.75;
    c.beginPath();c.moveTo(ex-sx*1.25,by+bi);c.quadraticCurveTo(ex+sx*.4,by-.95+bi*.2,ex+sx*2.0,by-.2);c.quadraticCurveTo(ex+sx*.4,by-.3+bi*.2,ex-sx*1.25,by+(mx?.85:.6)+bi);c.closePath();c.fillStyle=P.hair;c.fill();}
  // нос
  c.beginPath();c.moveTo(.15,-86.4);c.quadraticCurveTo(.75,-85,.45,-84.55);c.quadraticCurveTo(.1,-84.35,-.35,-84.55);c.lineWidth=lw*.9;c.strokeStyle=P.nose;c.stroke();
  // рот
  mouth(c,P,S,lw);
  if(mx)c.restore();
  // волосы спереди
  if(mx)hairMx(c,P,lw);else hairYu(c,P,S,lw);
}

function eye(c,P,S,sx,lw){
  const ex=sx*2.85,ey=-87.55,k=P.eye,op=1-cl(S.blink,0,1);
  const hf=P.hf===undefined?1:P.hf,hl=P.hl===undefined?1:P.hl,wg=P.wing===undefined?1:P.wing;// hf, hl, wing — для листа «сколько аниме» (hyb.js), по умолчанию как было
  const oc=[ex+sx*1.7*k,ey-.2],ic=[ex-sx*1.45*k,ey+.25],top=ey-1.75*k*op*hf,bot=ey+1.15*k*op*hf;
  if(op<.15){c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,ey+.9,oc[0],oc[1]);c.lineWidth=lw*1.6;c.strokeStyle=LN;c.stroke();
    if(P.lash){c.beginPath();c.moveTo(oc[0],oc[1]);c.lineTo(oc[0]+sx*.7,oc[1]-.55);c.lineWidth=lw*1.2;c.stroke();}return;}
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.quadraticCurveTo(ex,bot,ic[0],ic[1]);c.closePath();c.fillStyle='#fbf7f1';c.fill();
  c.save();c.clip();
  const ix=ex+S.look*.55,iy=ey+.05;
  c.beginPath();c.arc(ix,iy,1.05*k,0,TAU);c.fillStyle=P.iris;c.fill();c.lineWidth=lw*.6;c.strokeStyle='#2c170f';c.stroke();
  c.beginPath();c.arc(ix,iy+.15,.62*k,0,TAU);c.fillStyle='rgba(0,0,0,.18)';c.fill();
  c.beginPath();c.arc(ix,iy,.47*k,0,TAU);c.fillStyle='#120a08';c.fill();
  if(hl>0){c.beginPath();c.arc(ix-.34*k,iy-.36*k,.27*k*(hl>.8?1:.7),0,TAU);c.fillStyle=`rgba(255,255,255,${hl})`;c.fill();}
  if(hl>.8){c.beginPath();c.arc(ix+.3*k,iy+.4*k,.12*k,0,TAU);c.fill();}
  // тень века сверху
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineTo(oc[0],top-1);c.lineTo(ic[0],top-1);c.closePath();c.fillStyle='rgba(120,70,60,.18)';c.translate(0,.35);c.fill();
  c.restore();
  // верхняя линия века — толстая, у Юли со стрелкой и ресницами
  c.beginPath();c.moveTo(ic[0],ic[1]);c.quadraticCurveTo(ex,top,oc[0],oc[1]);c.lineWidth=lw*(P.lash?2.1:1.5);c.strokeStyle=LN;c.stroke();
  if(P.crease){c.beginPath();c.moveTo(ex-sx*.9*k,top-.5);c.quadraticCurveTo(ex,top-1.05,ex+sx*1.3*k,top-.2);c.lineWidth=lw*.55;c.strokeStyle='rgba(120,70,60,.6)';c.stroke();}
  if(P.lash&&wg>0){c.beginPath();c.moveTo(oc[0]-sx*.5,oc[1]-.35);c.quadraticCurveTo(oc[0]+sx*.5*wg,oc[1]-.3*wg,oc[0]+sx*.95*wg,oc[1]-.95*wg);c.quadraticCurveTo(oc[0]+sx*.35,oc[1]+.1,oc[0]-sx*.2,oc[1]+.15);c.closePath();c.fillStyle=LN;c.fill();}
  // нижнее веко — тонко, только снаружи
  c.beginPath();c.moveTo(ex,bot-.05);c.quadraticCurveTo(ex+sx*1.2*k,bot-.15,oc[0]-sx*.1,oc[1]+.1);c.lineWidth=lw*.55;c.strokeStyle='#7a4a3f';c.stroke();
}

function mouth(c,P,S,lw){
  const my=-82.25,o=S.mouth,sm=S.smile;
  if(o<.15){// закрыт
    c.beginPath();c.moveTo(-1.25,my-.1*sm);c.quadraticCurveTo(-.6,my-.55,0,my-.32);c.quadraticCurveTo(.6,my-.55,1.25,my-.1*sm);
    c.quadraticCurveTo(.2,my+.62+.4*sm,-1.25,my-.1*sm);c.closePath();c.fillStyle=P.lip;c.fill();
    c.beginPath();c.moveTo(-1.35,my-.15*sm);c.quadraticCurveTo(0,my+.18+.45*sm,1.35,my-.15*sm);c.lineWidth=lw*.8;c.strokeStyle='#6e2a2e';c.stroke();
    if(S.tongue){c.beginPath();c.ellipse(.2,my+.75,.85,1.0*S.tongue,0,0,TAU);fs(c,'#ec7f8e',lw*.7);c.beginPath();c.moveTo(.2,my+.2);c.lineTo(.2,my+1.1*S.tongue);c.lineWidth=lw*.5;c.strokeStyle='#c8566a';c.stroke();}
    return;}
  const w=1.5+.25*o,h=.55+1.05*o;
  c.beginPath();c.moveTo(-w,my-.1);c.quadraticCurveTo(0,my-.55-.2*sm,w,my-.1);c.quadraticCurveTo(w*.8,my+h,0,my+h);c.quadraticCurveTo(-w*.8,my+h,-w,my-.1);c.closePath();
  fs(c,'#5a1b22',lw*.9);
  c.save();c.clip();
  c.fillStyle='#fbf6ee';c.fillRect(-w,my-.8,2*w,.75+.15*o);// зубы
  c.beginPath();c.ellipse(.15,my+h+.1,w*.7,.75+.35*o+S.tongue*.8,0,0,TAU);c.fillStyle='#e9788a';c.fill();
  c.restore();
  if(S.tongue>.3){c.beginPath();c.ellipse(.25,my+h+.55*S.tongue,.9,1.05*S.tongue,0,0,TAU);fs(c,'#ec7f8e',lw*.7);}
  c.beginPath();c.moveTo(-w*.7,my+h+.05);c.quadraticCurveTo(0,my+h+.45,w*.7,my+h+.05);c.lineWidth=lw*.6;c.strokeStyle=P.lip;c.stroke();
}

function hairYu(c,P,S,lw){
  const sw=S.sway;
  for(const sx of [-1,1]){const t=sx*sw*.6;
    const pts=[[sx*.25,-96.6],[sx*2.6,-95.3],[sx*4.8,-92.6],[sx*6.0,-88.6],[sx*6.25,-84.4],[sx*6.6,-79],[sx*7.6+t,-72],[sx*8.3+t,-66.5],[sx*9.4+sw,-62.4],[sx*10.6+sw,-64.6],[sx*10.7+t,-71],[sx*9.9,-80],[sx*9.0,-89],[sx*7.6,-95.6],[sx*4.4,-99.4],[sx*.4,-100]];
    smooth(c,pts);fs(c,P.hair,lw);
    // пряди — светлые тонкие линии
    c.save();smooth(c,pts);c.clip();c.lineWidth=lw*.75;c.strokeStyle=P.hairHi;
    for(const [a,b] of [[[sx*2.4,-98.6],[sx*7.6,-89]],[[sx*4.8,-99],[sx*8.9,-86]],[[sx*7.6,-84],[sx*9.2+t,-68]],[[sx*8.6,-80],[sx*10+t,-67]]]){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2+sx*1.2,(a[1]+b[1])/2,b[0],b[1]);c.stroke();}
    c.restore();
  }
  // пробор
  c.beginPath();c.moveTo(0,-99.9);c.lineTo(.1,-96.7);c.lineWidth=lw*.8;c.strokeStyle='#0f0a0a';c.stroke();
}
function hairMx(c,P,lw){
  const pts=[[-7.15,-87],[-7.3,-92],[-6.2,-96.8],[-3,-99.6],[1.5,-100.2],[5.6,-98.8],[7.4,-95],[7.3,-90.2],[7.1,-87],[6.4,-91.8],[4.7,-94.6],[1.4,-95.2],[-1.6,-94.4],[-3.6,-95.2],[-5.6,-93.6],[-6.5,-90.6]];
  smooth(c,pts);fs(c,P.hair,lw);
  c.save();smooth(c,pts);c.clip();c.lineWidth=lw*.75;c.strokeStyle=P.hairHi;
  for(const [a,b] of [[[-4.6,-98.6],[4.6,-96.4]],[[-5.8,-96.2],[1,-96]],[[-1,-99.6],[6.6,-94.6]]]){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo((a[0]+b[0])/2,(a[1]+b[1])/2-.9,b[0],b[1]);c.stroke();}
  c.restore();
}

// ---------- фон: улица у бутика ночью, тонкие «рисованные» линии ----------
function wl(c,x0,y0,x1,y1,seed,amp){// чуть кривая линия «от руки»
  amp=amp===undefined?1.6:amp;const n=Math.max(2,Math.round(Math.hypot(x1-x0,y1-y0)/40));c.beginPath();
  for(let i=0;i<=n;i++){const k=i/n,j=(i===0||i===n)?0:(rnd(seed+i)-.5)*amp*2;c[i?'lineTo':'moveTo'](x0+(x1-x0)*k+(y1-y0===0?0:j),y0+(y1-y0)*k+(x1-x0===0?0:j));}c.stroke();}
let BG=null;
function bgStreet(){if(BG)return BG;BG=mk(1180,2000);const c=BG.getContext('2d');c.translate(50,40);
  c.lineCap='round';c.lineJoin='round';
  // небо и стена
  c.fillStyle=lg(c,0,0,0,700,[[0,'#151a30'],[1,'#26223a']]);c.fillRect(-50,-40,1180,700);
  c.fillStyle='#3d2f3d';c.fillRect(-50,150,1180,1300);
  c.strokeStyle='#2a1f2a';c.lineWidth=3;wl(c,-50,150,1130,150,3,1.2);
  // окна верхних этажей
  for(let r=0;r<2;r++)for(let k=0;k<5;k++){const x=40+k*205,y=230+r*250,lit=rnd(k*7+r*3)>.35;
    c.fillStyle=lit?'#f3c96b':'#262436';rr(c,x,y,120,170,6);c.fill();c.lineWidth=4;c.strokeStyle='#22182a';c.stroke();
    if(lit){c.fillStyle='rgba(255,236,170,.55)';c.fillRect(x+10,y+10,46,150);}
    c.strokeStyle='#22182a';c.lineWidth=3;wl(c,x+60,y,x+60,y+170,k+r*11,1);wl(c,x,y+70,x+120,y+70,k+r*13,1);
    c.fillStyle='#57455a';c.fillRect(x-14,y+170,148,16);c.strokeRect(x-14,y+170,148,16);}
  // вывеска
  c.fillStyle='#1a1420';rr(c,470,680,560,104,14);c.fill();c.lineWidth=5;c.strokeStyle='#c69a45';c.stroke();
  txt(c,'МЕХА · ЛЮКС',750,734,{font:'900 64px Rub',fill:'#f0c460',ls:6,shadow:'rgba(255,190,90,.8)',sb:22});
  // витрина
  c.fillStyle='#b88a3f';rr(c,470,800,560,640,10);c.fill();c.lineWidth=5;c.strokeStyle='#5a3d1b';c.stroke();
  c.fillStyle=lg(c,0,820,0,1420,[[0,'#f6dfb2'],[1,'#d9a96a']]);c.fillRect(492,822,516,598);c.lineWidth=4;c.strokeStyle='#5a3d1b';c.strokeRect(492,822,516,598);
  // подиум
  c.fillStyle='#7d2430';c.fillRect(492,1330,516,90);c.strokeStyle='#4c121b';c.lineWidth=4;wl(c,492,1330,1008,1330,41,1);
  // манекен в шубе
  const mx=750;c.fillStyle='#ece5da';c.beginPath();c.ellipse(mx,905,34,42,0,0,TAU);c.fill();c.lineWidth=4;c.strokeStyle='#3a2a24';c.stroke();
  c.fillStyle='#ece5da';c.fillRect(mx-12,944,24,26);c.strokeRect(mx-12,944,24,26);
  // шуба — пушистый край
  const coat=[[mx-70,968],[mx+70,968],[mx+112,1080],[mx+128,1280],[mx-128,1280],[mx-112,1080]];
  c.beginPath();c.moveTo(coat[0][0],coat[0][1]);for(let i=1;i<=coat.length;i++){const a=coat[i-1],b=coat[i%coat.length],n=Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/26);
    for(let j=1;j<=n;j++){const x=a[0]+(b[0]-a[0])*j/n,y=a[1]+(b[1]-a[1])*j/n,xm=a[0]+(b[0]-a[0])*(j-.5)/n,ym=a[1]+(b[1]-a[1])*(j-.5)/n,nx=(b[1]-a[1]),ny=-(b[0]-a[0]),L=Math.hypot(nx,ny);
      c.quadraticCurveTo(xm-nx/L*-9,ym-ny/L*-9,x,y);}}c.closePath();
  c.fillStyle='#d9c3a0';c.fill();c.lineWidth=4;c.strokeStyle='#5c4632';c.stroke();
  c.fillStyle='#c4a982';for(let i=0;i<26;i++){const x=mx-100+rnd(i)*200,y=1000+rnd(i+50)*260;c.beginPath();c.ellipse(x,y,14,6,rnd(i+9)*3,0,TAU);c.fill();}
  c.strokeStyle='#5c4632';c.lineWidth=3;wl(c,mx,980,mx,1275,77,2);
  // ценник
  c.fillStyle='#fff8ea';rr(c,mx+70,1185,96,52,6);c.fill();c.strokeStyle='#3a2a24';c.lineWidth=3;c.stroke();
  txt(c,'2 400 000',mx+118,1212,{font:'800 19px Rub',fill:'#a3222c'});
  // блики на стекле
  c.fillStyle='rgba(255,255,255,.22)';c.beginPath();c.moveTo(520,822);c.lineTo(600,822);c.lineTo(500,1000);c.lineTo(492,1000);c.closePath();c.fill();
  c.beginPath();c.moveTo(930,822);c.lineTo(960,822);c.lineTo(800,1130);c.lineTo(785,1130);c.closePath();c.fill();
  // фонарь слева
  c.fillStyle='#1f1c26';c.fillRect(96,520,18,960);c.strokeStyle='#0e0c12';c.lineWidth=3;c.strokeRect(96,520,18,960);
  c.beginPath();c.moveTo(105,520);c.quadraticCurveTo(105,470,170,470);c.lineWidth=12;c.strokeStyle='#1f1c26';c.stroke();
  c.fillStyle='#ffe39a';c.beginPath();c.moveTo(150,470);c.lineTo(196,470);c.lineTo(188,500);c.lineTo(158,500);c.closePath();c.fill();c.lineWidth=3;c.strokeStyle='#0e0c12';c.stroke();
  c.fillStyle=rg(c,173,510,0,173,510,260,[[0,'rgba(255,220,140,.35)'],[1,'rgba(255,220,140,0)']]);c.fillRect(-50,250,500,600);
  // тротуар (вид спереди, плитка как пол в референсе)
  c.fillStyle='#4b4c5a';c.fillRect(-50,1440,1180,560);
  c.strokeStyle='#3a3a47';c.lineWidth=3;for(let r=0;r<7;r++){const y=1440+r*r*12+r*40;wl(c,-50,y,1130,y,90+r,1);}
  for(let k=-6;k<=6;k++){c.beginPath();c.moveTo(540+k*70,1440);c.lineTo(540+k*210,2000);c.stroke();}
  c.fillStyle='rgba(255,210,140,.13)';c.beginPath();c.moveTo(470,1440);c.lineTo(1030,1440);c.lineTo(1180,1700);c.lineTo(400,1700);c.closePath();c.fill();
  c.fillStyle='#2e2c36';c.fillRect(-50,1440,1180,10);
  return BG;}
const SPL=[[-60,-20,46],[22,-70,38],[70,30,34],[-20,60,30],[-90,70,24],[90,-60,22],[0,0,52]];
function splat(c,x,y,r,seed,grow,drip){// клякса краски с подтёками
  c.save();c.translate(x,y);c.fillStyle='#d32a2d';c.strokeStyle='#5c0d12';c.lineWidth=3;
  const n=12;c.beginPath();for(let i=0;i<=n;i++){const a=i/n*TAU,rr2=r*grow*(.72+rnd(seed+i)*.45);const px=Math.cos(a)*rr2,py=Math.sin(a)*rr2;if(i)c.lineTo(px,py);else c.moveTo(px,py);}c.closePath();c.fill();c.stroke();
  for(let i=0;i<3;i++){const dx=(rnd(seed+i*3)-.5)*r*1.2,len=drip*(20+rnd(seed+i*5)*40);if(len<2)continue;
    c.beginPath();c.moveTo(dx-4,r*.4);c.lineTo(dx-4,r*.4+len);c.arc(dx,r*.4+len,4,Math.PI,0,true);c.lineTo(dx+4,r*.4);c.closePath();c.fill();c.stroke();}
  c.fillStyle='rgba(255,255,255,.45)';c.beginPath();c.ellipse(-r*.3*grow,-r*.3*grow,r*.18*grow,r*.1*grow,-.6,0,TAU);c.fill();
  c.restore();}

let SNOW=null;function snow(c,t,a){if(!SNOW){SNOW=[];for(let i=0;i<70;i++)SNOW.push([rnd(i*3+1)*1080,rnd(i*5+2)*1920,1.5+rnd(i)*3.5,30+rnd(i*9)*50]);}
  c.fillStyle=`rgba(255,255,255,${.75*a})`;for(const s of SNOW){const y=(s[1]+t*s[3]*2)%1980-30,x=s[0]+Math.sin(t*1.3+s[1])*14;c.beginPath();c.arc(x,y,s[2],0,TAU);c.fill();}}

// ---------- ролик ----------
function talk(t,a,b,sp){if(t<a||t>b)return 0;const v=Math.abs(Math.sin(t*sp*1.0))*.6+Math.abs(Math.sin(t*sp*1.7+1))*.6;return cl(v,0,1.6)>.55?(v>1?2:1):0;}
function blinkAt(t,ts){let b=0;for(const x of ts){const d=Math.abs(t-x);if(d<.09)b=Math.max(b,1-d/.09);}return b;}
function tag(c,s1,s2,x,y,a,k){if(a<=0)return;c.save();c.globalAlpha=a;c.translate(x,y);c.scale(k,k);c.rotate(-.05);
  txt(c,s1,0,0,{font:'900 96px Rub',fill:'#7cf27a',sw:16,stroke:'#16301a',ls:4});
  txt(c,s2,0,78,{font:'800 40px Rub',fill:'#ffffff',sw:10,stroke:'#1a1420',ls:3});c.restore();}

let LP=null;function launchPt(){if(LP)return LP;const k=mk(64,64).getContext('2d');const S=yuState(4.58);doll(k,300,1720,11,YU,S);LP=S.mouth3||{x:470,y:730};return LP;}
function yuState(t){
  const S={br:Math.sin(t*2.4)*.35,sway:Math.sin(t*1.9)*.5,blink:blinkAt(t,[1.15,3.25,5.9]),look:0,brow:0,smile:.4,mouth:0,tongue:0};
  // рука с бедром (левая на экране) — с 0,5 с
  const h=ez(ramp(t,.35,.75));S.armL=[8+27*h,4-87.6*h];
  // ведро в правой руке (на экране справа)
  let a1=8,a2=4,rot=0,empty=false;
  const l=ez(ramp(t,3.85,4.35)),s=ez(ramp(t,4.38,4.72)),dn=ez(ramp(t,5.6,6.3));
  a1=8+30*l+92*s-108*dn;a2=4+60*l-62*s+10*dn;rot=-20*l+128*s-100*dn;if(t>4.6)empty=true;
  S.armR=[a1,a2];S.bucketR={rot,empty};
  if(t>3.8&&t<5.6)S.look=1;
  if(t>.5&&t<2.3){S.mouth=talk(t,.6,2.2,13);S.brow=.6;S.smile=0;}
  if(t>4.3&&t<5.0){S.mouth=2;S.brow=1;S.smile=0;}
  if(t>5.2){S.smile=1;S.tongue=ez(ramp(t,5.25,5.5));S.brow=-.3;S.look=.4;}
  return S;}

function wide(c,t,k0){
  const z=1+.035*t/6.5;c.save();c.translate(540,1100);c.scale(z,z);c.translate(-540,-1100);
  c.drawImage(bgStreet(),-50,-40);
  // краска летит и клякса на шубе
  if(t>4.55){const t0=4.58;
    for(let i=0;i<SPL.length;i++){const [dx,dy,r]=SPL[i],tt=t0+i*.035,dur=.36+i*.02,u=(t-tt)/dur;if(u<=0)continue;
      const S0=launchPt(),T=[750+dx,1090+dy];
      if(u<1){const x=S0.x+(T[0]-S0.x)*u,y=S0.y+(T[1]-S0.y)*u-260*4*u*(1-u),vx=T[0]-S0.x,vy=T[1]-S0.y-260*4*(1-2*u),ang=Math.atan2(vy,vx);
        c.save();c.translate(x,y);c.rotate(ang);c.fillStyle='#d32a2d';c.strokeStyle='#5c0d12';c.lineWidth=3;c.beginPath();c.ellipse(0,0,r*.9,r*.42,0,0,TAU);c.fill();c.stroke();c.restore();}
      else splat(c,T[0],T[1],r,i*17,cl(.6+(u-1)*3,0,1),ez(ramp(t,tt+dur,tt+dur+1.6)));}}
  // Юля
  const S=yuState(t);const o=doll(c,300,1720,11,YU,S);
  c.restore();
  snow(c,t,1);
  tag(c,'ЮЛЯ','19 ЛЕТ · АКТИВИСТКА',300,500,ez(ramp(t,.25,.55))*(1-ramp(t,2.05,2.3)),.95+.05*ez(ramp(t,.25,.45)));
}
function closeUp(c,t){
  const u=t-2.4,pz=1+.12*Math.max(0,1-u/.14),sk=u<.25?Math.sin(u*90)*6*(1-u/.25):0;
  c.fillStyle=lg(c,0,0,0,1920,[[0,'#1d1830'],[.6,'#3b2b3e'],[1,'#2a2032']]);c.fillRect(0,0,1080,1920);
  for(let i=0;i<14;i++){const x=rnd(i)*1080,y=rnd(i+30)*1500,r=60+rnd(i+60)*110;c.fillStyle=rg(c,x,y,0,x,y,r,[[0,`rgba(255,${190+rnd(i)*50|0},120,.33)`],[1,'rgba(255,200,120,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
  const S=yuState(t);S.mouth=talk(t,2.45,3.75,15);S.brow=1;S.smile=0;S.look=-.25;
  c.save();c.translate(540+sk,960);c.scale(pz,pz);c.translate(-540,-960);
  doll(c,540,960+88*44,44,YU,S);// лицо в центре кадра
  c.restore();
  snow(c,t,.6);
}
CLIP.draw=(c,t)=>{
  if(STY==='sheet')return sheet(c);
  c.fillStyle='#000';c.fillRect(0,0,1080,1920);
  if(t>=2.4&&t<3.8)closeUp(c,t);else wide(c,t);
};

// ---------- лист ----------
function sheet(c){
  c.fillStyle='#f3ead8';c.fillRect(0,0,1080,1920);
  for(let i=0;i<500;i++){c.fillStyle=`rgba(120,90,60,${.04*rnd(i)})`;c.fillRect(rnd(i+3)*1080,rnd(i+7)*1920,2,2);}
  txt(c,'ЮЛЯ · стиль «3 гота» (@manevrit21)',540,70,{font:'900 44px Rub',fill:'#2a1c1b'});
  txt(c,'плоская кукла-вырезка · тонкий контур · руки и ноги на шарнирах',540,122,{font:'700 26px Rub',fill:'#6b5446'});
  // во весь рост
  c.fillStyle='rgba(42,28,27,.08)';c.beginPath();c.ellipse(290,1196,150,18,0,0,TAU);c.fill();
  doll(c,290,1190,10,YU,{smile:.5,armL:[35,-83.6],armR:[10,6],sway:0});
  txt(c,'во весь рост',290,1240,{font:'800 30px Rub',fill:'#2a1c1b'});
  // лицо: три состояния — та же кукла, камера ближе
  const F=[['молчит',{smile:.4}],['говорит',{mouth:2,brow:1}],['дразнится',{smile:1,tongue:1,brow:-.3,look:.4}]];
  F.forEach(([n,st],i)=>{const cy=330+i*330;c.save();rr(c,610,cy-150,410,300,22);c.fillStyle='#e7dcc6';c.fill();c.clip();
    doll(c,815,cy+22+88*13.5,13.5,YU,Object.assign({armL:[8,4],armR:[8,4]},st));c.restore();
    rr(c,610,cy-150,410,300,22);c.lineWidth=3;c.strokeStyle='#2a1c1b';c.stroke();
    rr(c,626,cy+100,150,38,19);c.fillStyle='#2a1c1b';c.fill();txt(c,n,701,cy+119,{font:'800 22px Rub',fill:'#f3ead8'});});
  // Юля и Макс рядом — два «типа» в полный кадр
  c.strokeStyle='#2a1c1b';c.lineWidth=3;c.beginPath();c.moveTo(60,1300);c.lineTo(1020,1300);c.stroke();
  txt(c,'двое в полный кадр — один набор',540,1345,{font:'800 30px Rub',fill:'#2a1c1b'});
  c.fillStyle='rgba(42,28,27,.08)';c.beginPath();c.ellipse(390,1858,95,12,0,0,TAU);c.ellipse(690,1858,105,12,0,0,TAU);c.fill();
  doll(c,390,1855,4.6,YU,{smile:.6,look:1,armL:[10,6],armR:[30,62],bucketR:{rot:-10}});
  doll(c,690,1855,4.75,MX,{smile:.2,look:-1,brow:.2,armL:[14,10],armR:[8,4]});
  txt(c,'Юля',390,1895,{font:'800 26px Rub',fill:'#2a1c1b'});txt(c,'Макс',690,1895,{font:'800 26px Rub',fill:'#2a1c1b'});
}
